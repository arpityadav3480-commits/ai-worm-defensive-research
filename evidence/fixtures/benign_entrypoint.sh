#!/bin/sh
# Benign container entrypoint fixture (negative test case for the YARA rule).
# A normal app startup script - no token theft, no orchestrator API, no scheduling.
set -e
echo "Starting web application..."
export PORT="${PORT:-8080}"
exec /usr/local/bin/app --listen ":${PORT}" --config /etc/app/config.yaml
