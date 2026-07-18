#!/usr/bin/env python3
"""Prueba funcional básica contra la API ya levantada con Docker Compose."""
from __future__ import annotations

import json
import os
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE_URL = os.getenv("EASYKANBAN_API_URL", "http://localhost:8001")
API_KEY = os.getenv("EASYKANBAN_API_KEY", "easykanban-internal-key")
OWNER = f"smoke_owner_{int(time.time())}"


def request(method: str, path: str, body: dict | None = None):
    data = json.dumps(body).encode() if body is not None else None
    req = Request(
        f"{BASE_URL}{path}",
        data=data,
        method=method,
        headers={"Content-Type": "application/json", "X-API-Key": API_KEY},
    )
    try:
        with urlopen(req, timeout=10) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as exc:
        print(exc.read().decode(), file=sys.stderr)
        raise
    except URLError as exc:
        raise SystemExit(f"No se pudo conectar con {BASE_URL}: {exc}")


print("1. Verificando health...")
status, health = request("GET", "/health")
assert status == 200 and health["status"] == "healthy"

print("2. Creando tablero...")
status, board = request(
    "POST",
    "/boards",
    {"title": "Prueba automatizada", "description": "Smoke test", "owner_username": OWNER},
)
assert status == 201
board_id = board["id"]

print("3. Creando listas...")
_, pending = request("POST", f"/boards/{board_id}/lists", {"title": "Pendiente", "requester_username": OWNER})
_, done = request("POST", f"/boards/{board_id}/lists", {"title": "Finalizado", "requester_username": OWNER})

print("4. Creando tarjeta...")
_, card = request(
    "POST",
    f"/lists/{pending['id']}/cards",
    {"title": "Validar API", "description": "Creada por prueba", "requester_username": OWNER},
)

print("5. Moviendo tarjeta...")
_, moved = request(
    "POST",
    f"/cards/{card['id']}/move",
    {"target_list_id": done["id"], "requester_username": OWNER},
)
assert moved["list_id"] == done["id"]

print("6. Consultando tablero...")
status, detail = request("GET", f"/boards/{board_id}?{urlencode({'username': OWNER})}")
assert status == 200 and len(detail["lists"]) == 2

print("7. Eliminando tablero de prueba...")
status, _ = request("DELETE", f"/boards/{board_id}?{urlencode({'requester_username': OWNER})}")
assert status == 204

print("OK: la API superó la prueba funcional básica.")
