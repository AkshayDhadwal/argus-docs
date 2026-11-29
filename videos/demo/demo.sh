#!/usr/bin/env bash
# Local Argus demo for the videos.  ./demo.sh up | host <name> | down | reset
#   up        start stores + server, create the demo workspace and owner (prints the login)
#   host NAME enroll and start a demo server (web-1 or db-1) using a fresh enrollment token
set -euo pipefail
cd "$(dirname "$0")"
DC=(docker compose)
CLI=("${DC[@]}" run --rm -T --no-deps --entrypoint /opt/obs/obs-server obs-server)
TENANT=northwind; EMAIL=maya@onebyphantom.com; PASS=demo-password-123
case ${1:-up} in
up)
  mkdir -p pki
  [ -f pki/totp.key ] || head -c 32 /dev/urandom > pki/totp.key
  "${DC[@]}" up -d postgres victoriametrics victorialogs
  if [ ! -f pki/issuing.key ]; then
    docker run --rm -v "$PWD/pki:/pki" -v "$PWD/bin/obs-server:/obs-server:ro" --entrypoint /obs-server gcr.io/distroless/static-debian12 \
      ca init --dir /pki --env dev --hosts obs-server,localhost,127.0.0.1
  fi
  "${DC[@]}" up -d --wait postgres
  "${CLI[@]}" tenant create $TENANT "Northwind Ops" 2>/dev/null || true
  "${DC[@]}" run --rm -T --no-deps -e OBS_PASSWORD=$PASS --entrypoint /opt/obs/obs-server obs-server user create --tenant $TENANT --email $EMAIL --role owner >/dev/null
  "${DC[@]}" up -d obs-server
  for i in $(seq 30); do curl -sf http://127.0.0.1:18080/readyz >/dev/null && break; sleep 1; done
  echo "demo up: http://localhost:18080  login $EMAIL / $PASS" ;;
host)
  H=${2:?web-1 or db-1}
  TOKEN=$("${CLI[@]}" token create --tenant $TENANT --ttl 10m 2>/dev/null)
  OBS_ENROLL_TOKEN=$TOKEN "${DC[@]}" --profile hosts up -d --build "$H" ;;
down) "${DC[@]}" --profile hosts down ;;
reset) "${DC[@]}" --profile hosts down -v; rm -rf pki ;;
esac
