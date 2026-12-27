#!/bin/bash
# Desliga o stack Postiz (containers crun + socats). Dados persistem em data/.
BASE=~/workspace/github-tools/postiz
CRUN=/usr/local/bin/crun-1.24
RUN=$BASE/run
pkill -f "socat.*postiz.sock" 2>/dev/null
pkill -f "TCP-LISTEN:4007" 2>/dev/null
for c in postiz temporal temporal-postgres postiz-redis postiz-postgres netholder; do
  $CRUN --root "$RUN/crunroot" kill "$c" KILL 2>/dev/null
  $CRUN --root "$RUN/crunroot" delete -f "$c" 2>/dev/null
done
echo "STACK_DESLIGADO"
free -m | head -2
