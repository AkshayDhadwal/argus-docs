#!/bin/bash
# Start the demo services, enroll once, then run the Argus agent in the foreground.
set -e
service nginx start >/dev/null 2>&1 || true
redis-server --daemonize yes >/dev/null 2>&1 || true
if [ -d /etc/postgresql ]; then service postgresql start >/dev/null 2>&1 || true; fi
# A little traffic so charts and logs aren't empty.
( while true; do curl -s -o /dev/null http://127.0.0.1/; curl -s -o /dev/null http://127.0.0.1/missing; sleep $((RANDOM % 4 + 1)); done ) &
if [ ! -f /var/lib/obs-agent/identity/agent.crt ] && [ -n "$OBS_ENROLL_TOKEN" ]; then
  /opt/obs/obs-agent enroll --server https://obs-server:17443 --ca-file /pki/root.crt
fi
exec /opt/obs/obs-agent run --healthy-after 10s
