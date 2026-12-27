#!/bin/bash
# uso: pull-retry.sh <imagem>
img="$1"
for i in $(seq 1 30); do
  if docker pull "$img" >/dev/null 2>&1; then echo "PULL_OK $img (tentativa $i)"; exit 0; fi
  sleep 5
done
echo "PULL_FALHOU $img"; exit 1
