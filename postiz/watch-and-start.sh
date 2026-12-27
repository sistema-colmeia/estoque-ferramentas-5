#!/bin/bash
# Espera a cadeia de pulls terminar; com as 5 imagens presentes, sobe o stack.
LOG=~/workspace/github-tools/postiz/run/pulls.log
for i in $(seq 1 720); do
  if grep -q CADEIA_FIM "$LOG" 2>/dev/null; then
    ok=1
    for img in postgres:17-alpine redis:7.2 postgres:16 temporalio/auto-setup:1.28.1 ghcr.io/gitroomhq/postiz-app:latest; do
      docker image inspect "$img" >/dev/null 2>&1 || { ok=0; echo "FALTA_IMAGEM $img"; }
    done
    if [ $ok -eq 1 ]; then
      echo "IMAGENS_COMPLETAS - subindo o stack"
      bash ~/workspace/github-tools/postiz/start-stack.sh
      echo "--- verificacao final:"
      curl -s -o /dev/null -w "UI_HTTP=%{http_code}\n" --max-time 20 http://127.0.0.1:4007/
    else
      echo "CADEIA_TERMINOU_MAS_FALTAM_IMAGENS"
    fi
    exit 0
  fi
  sleep 60
done
echo "WATCHER_TIMEOUT_12H"
