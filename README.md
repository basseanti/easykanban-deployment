# EasyKanban Deployment

Repositorio de despliegue del Proyecto Final. Contiene `docker-compose.yml`, variables de entorno y scripts de prueba.

## Arquitectura

1. `easykanban_web`: Django + Gunicorn, publicado en el puerto 80.
2. `easykanban_web_db`: PostgreSQL para usuarios, contraseñas y sesiones.
3. `easykanban_api`: FastAPI, publicado en el puerto 8001.
4. `easykanban_api_db`: PostgreSQL para tableros, miembros, listas y tarjetas.

## Inicio

```bash
cp .env.example .env
docker compose up -d --build
docker compose ps
docker container ls
```

Abrir:

- WebApp: `http://localhost`
- API Swagger: `http://localhost:8001/docs`

## Pruebas

```bash
./scripts/check_containers.sh
python3 scripts/smoke_test_api.py
```

## Reinicio conservando datos

```bash
docker compose down
docker compose up -d
```

## Borrado completo de datos

```bash
docker compose down -v
```
