#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

echo "=== Docker Compose ==="
docker compose ps

echo
echo "=== Contenedores activos ==="
docker container ls --filter "name=easykanban_"

echo
echo "=== Salud API ==="
curl -fsS http://localhost:8001/health | python3 -m json.tool

echo
echo "=== Salud WebApp ==="
curl -fsS http://localhost/health/ | python3 -m json.tool
