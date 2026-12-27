#!/bin/bash
# Cadeia serial de pulls (1 camada por vez no daemon; retry persistente).
# Ordem: espelhos GCR pras imagens library, direto pro temporal e pro postiz.
LOG=~/workspace/github-tools/postiz/run/pulls.log
mkdir -p "$(dirname "$LOG")"

pull() { # imagem [tag_destino]
  local img="$1" tag="${2:-}"
  for i in $(seq 1 500); do
    if docker pull "$img" >>"$LOG" 2>&1; then
      echo "$(date +%H:%M:%S) PULL_OK $img (tentativa $i)" >>"$LOG"
      [ -n "$tag" ] && docker tag "$img" "$tag" && echo "$(date +%H:%M:%S) TAG_OK $img -> $tag" >>"$LOG"
      return 0
    fi
    sleep 5
  done
  echo "$(date +%H:%M:%S) PULL_FALHOU_DEFINITIVO $img" >>"$LOG"
  return 1
}

echo "$(date +%H:%M:%S) CADEIA_INICIO" >>"$LOG"
pull mirror.gcr.io/library/postgres:17-alpine postgres:17-alpine
pull mirror.gcr.io/library/redis:7.2 redis:7.2
pull mirror.gcr.io/library/postgres:16 postgres:16
pull temporalio/auto-setup:1.28.1
pull ghcr.io/gitroomhq/postiz-app:latest
echo "$(date +%H:%M:%S) CADEIA_FIM" >>"$LOG"
docker images --format '{{.Repository}}:{{.Tag}} {{.Size}}' >>"$LOG" 2>&1
