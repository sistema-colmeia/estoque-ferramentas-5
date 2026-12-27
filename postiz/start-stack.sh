#!/bin/bash
# Sobe o stack Postiz (self-hosted, gratis) via crun standalone.
# Rede: todos os servicos dividem a netns do container "netholder".
# UI: http://localhost:4007 (socat host -> socket unix -> socat na netns -> :5000)
set -u
BASE=~/workspace/github-tools/postiz
CRUN=/usr/local/bin/crun-1.24
RUN=$BASE/run
mkdir -p "$RUN" "$BASE/data/postgres" "$BASE/data/temporal-postgres" \
         "$BASE/data/redis" "$BASE/data/uploads" "$BASE/data/config"

[ -f "$RUN/jwt.txt" ] || { head -c 48 /dev/urandom | base64 > "$RUN/jwt.txt"; chmod 600 "$RUN/jwt.txt"; }
JWT=$(cat "$RUN/jwt.txt")

wait_port() { # pid_netns porta segundos
  for i in $(seq 1 "$3"); do
    nsenter -t "$1" -n bash -c "echo > /dev/tcp/127.0.0.1/$2" 2>/dev/null && return 0
    sleep 2
  done
  return 1
}

start_svc() { # nome
  $CRUN state "$1" >/dev/null 2>&1 && $CRUN kill "$1" KILL 2>/dev/null
  $CRUN delete -f "$1" >/dev/null 2>&1
  $CRUN --root "$RUN/crunroot" run -d --no-new-keyring \
    --bundle "$BASE/bundles/$1" "$1" >>"$RUN/stack.log" 2>&1 \
    && echo "UP $1" || echo "FALHOU $1 (ver $RUN/stack.log)"
}

# 1) netns holder (busybox, so segura a namespace de rede)
python3 "$BASE/build-bundle.py" netholder busybox new '{}' '["sleep","infinity"]' '[]' >>"$RUN/stack.log" 2>&1
$CRUN --root "$RUN/crunroot" delete -f netholder >/dev/null 2>&1
$CRUN --root "$RUN/crunroot" run -d --no-new-keyring --bundle "$BASE/bundles/netholder" netholder >>"$RUN/stack.log" 2>&1
NSPID=$($CRUN --root "$RUN/crunroot" state netholder 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin)['pid'])")
echo "NETNS_PID=$NSPID" | tee "$RUN/netns.pid.env"
[ -n "$NSPID" ] || { echo "FALHOU netholder"; exit 1; }

# 2) bundles dos servicos (todos na netns do holder)
python3 "$BASE/build-bundle.py" postiz-postgres postgres:17-alpine "$NSPID" \
  '{"POSTGRES_USER":"postiz-user","POSTGRES_PASSWORD":"postiz-password","POSTGRES_DB":"postiz-db-local"}' \
  '' "[{\"src\":\"$BASE/data/postgres\",\"dest\":\"/var/lib/postgresql/data\"}]" >>"$RUN/stack.log" 2>&1
python3 "$BASE/build-bundle.py" postiz-redis redis:7.2 "$NSPID" '{}' '' \
  "[{\"src\":\"$BASE/data/redis\",\"dest\":\"/data\"}]" >>"$RUN/stack.log" 2>&1
python3 "$BASE/build-bundle.py" temporal-postgres postgres:16 "$NSPID" \
  '{"POSTGRES_USER":"temporal","POSTGRES_PASSWORD":"temporal"}' \
  '["docker-entrypoint.sh","postgres","-c","port=5433"]' \
  "[{\"src\":\"$BASE/data/temporal-postgres\",\"dest\":\"/var/lib/postgresql/data\"}]" >>"$RUN/stack.log" 2>&1
python3 "$BASE/build-bundle.py" temporal temporalio/auto-setup:1.28.1 "$NSPID" \
  '{"DB":"postgres12","DB_PORT":"5433","POSTGRES_USER":"temporal","POSTGRES_PWD":"temporal","POSTGRES_SEEDS":"127.0.0.1","ENABLE_ES":"false","TEMPORAL_NAMESPACE":"default"}' \
  '' '[]' >>"$RUN/stack.log" 2>&1
POSTIZ_ENV=$(python3 -c "
import json
print(json.dumps({
 'MAIN_URL':'http://localhost:4007','FRONTEND_URL':'http://localhost:4007',
 'NEXT_PUBLIC_BACKEND_URL':'http://localhost:4007/api','JWT_SECRET':'$JWT',
 'DATABASE_URL':'postgresql://postiz-user:postiz-password@127.0.0.1:5432/postiz-db-local',
 'REDIS_URL':'redis://127.0.0.1:6379','BACKEND_INTERNAL_URL':'http://localhost:3000',
 'TEMPORAL_ADDRESS':'127.0.0.1:7233','IS_GENERAL':'true','DISABLE_REGISTRATION':'false',
 'STORAGE_PROVIDER':'local','UPLOAD_DIRECTORY':'/uploads','NEXT_PUBLIC_UPLOAD_DIRECTORY':'/uploads',
 'API_LIMIT':'30'}))")
python3 "$BASE/build-bundle.py" postiz ghcr.io/gitroomhq/postiz-app:latest "$NSPID" \
  "$POSTIZ_ENV" '' \
  "[{\"src\":\"$BASE/data/config\",\"dest\":\"/config\"},{\"src\":\"$BASE/data/uploads\",\"dest\":\"/uploads\"}]" >>"$RUN/stack.log" 2>&1

# 3) sobe na ordem: bancos -> temporal -> app
start_svc postiz-postgres
start_svc postiz-redis
start_svc temporal-postgres
wait_port "$NSPID" 5432 30 && echo "PG_OK" || echo "PG_TIMEOUT"
wait_port "$NSPID" 5433 30 && echo "TPG_OK" || echo "TPG_TIMEOUT"
start_svc temporal
wait_port "$NSPID" 7233 60 && echo "TEMPORAL_OK" || echo "TEMPORAL_TIMEOUT"
start_svc postiz
wait_port "$NSPID" 5000 90 && echo "POSTIZ_OK" || echo "POSTIZ_TIMEOUT"

# 4) exposicao da UI: socat na netns (unix) + socat no host (tcp 4007)
pkill -f "socat.*postiz.sock" 2>/dev/null; sleep 1
rm -f "$RUN/postiz.sock"
nsenter -t "$NSPID" -n socat UNIX-LISTEN:"$RUN/postiz.sock",fork TCP:127.0.0.1:5000 >>"$RUN/stack.log" 2>&1 &
socat TCP-LISTEN:4007,bind=127.0.0.1,reuseaddr,fork UNIX-CONNECT:"$RUN/postiz.sock" >>"$RUN/stack.log" 2>&1 &
sleep 2
curl -s -o /dev/null -w "UI_HTTP=%{http_code}\n" --max-time 15 http://127.0.0.1:4007/
free -m | head -2
echo "STACK_SCRIPT_FIM"
