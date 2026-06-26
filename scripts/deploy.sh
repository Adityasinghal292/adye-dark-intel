#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f backend/.env ] || cp backend/.env.example backend/.env
docker compose pull || true
docker compose build
docker compose up -d
echo "Waiting for backend..."
for i in {1..30}; do
  curl -fsS http://localhost/health >/dev/null 2>&1 && { echo "Up."; exit 0; }
  sleep 2
done
echo "Backend health check failed." >&2
docker compose logs --tail=80 backend
exit 1
