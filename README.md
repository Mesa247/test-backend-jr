# API de reservas (FastAPI)

**¿Vienes por el ejercicio? Empieza por `INSTRUCCIONES.md` y `TICKET.md`.**

> Escenario ficticio para un ejercicio técnico de selección: los datos, restaurantes y personas son inventados.

Servicio en Python que va reemplazando, endpoint por endpoint, a la API legacy en PHP (Laravel). El código legacy de referencia está en `legacy/` y las respuestas reales capturadas en producción están en `contract/`.

## Requisitos

- Docker y Docker Compose v2.
- Opcional, para trabajar sin Docker: Python 3.12 y MySQL 8.

## Levantar el entorno

```bash
docker compose up --build
```

Esto levanta dos servicios:

| Servicio | Qué es | Puerto en tu máquina |
|----------|--------|----------------------|
| `db`     | MySQL 8.0 con el esquema y los datos de prueba (`db/init/`) | `3307` |
| `api`    | FastAPI con recarga automática | `8000` |

La primera vez, MySQL carga los datos de prueba y puede tardar uno o dos minutos. La API espera a que la base esté sana antes de arrancar.

Comprueba que todo responde:

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

La documentación interactiva queda en http://localhost:8000/docs.

Si necesitas recargar los datos desde cero:

```bash
docker compose down -v
docker compose up --build
```

## Conectarte a la base

```bash
docker compose exec db mysql --default-character-set=utf8mb4 -umesa -pmesa mesa
```

O desde tu máquina, con cualquier cliente: host `127.0.0.1`, puerto `3307`, usuario `mesa`, contraseña `mesa`, base `mesa`.

## Autenticación

Los endpoints de reservas usan un token Bearer por restaurante, guardado en la tabla `ApiToken`. Para desarrollo puedes usar el de La Huerta (local 101):

```
Authorization: Bearer tok_lh_7Qm2pX9v
```

## Tests

Los tests corren contra la base del compose.

Dentro del contenedor:

```bash
docker compose exec api pytest
```

Desde tu máquina (con el compose levantado):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Por defecto la app se conecta a `mysql+pymysql://mesa:mesa@127.0.0.1:3307/mesa?charset=utf8mb4`. Para apuntar a otra base, define `DATABASE_URL`.

## Sin Docker (MySQL 8 local)

1. Crea la base y el usuario:

   ```sql
   CREATE DATABASE mesa CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'mesa'@'localhost' IDENTIFIED BY 'mesa';
   GRANT ALL PRIVILEGES ON mesa.* TO 'mesa'@'localhost';
   ```

2. Carga los scripts de `db/init/` en orden alfabético:

   ```bash
   for f in db/init/*; do
     case "$f" in
       *.sql)    mysql -umesa -pmesa mesa < "$f" ;;
       *.sql.gz) gunzip -c "$f" | mysql -umesa -pmesa mesa ;;
     esac
   done
   ```

3. Instala dependencias y levanta la API apuntando a tu MySQL:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   export DATABASE_URL="mysql+pymysql://mesa:mesa@127.0.0.1:3306/mesa?charset=utf8mb4"
   uvicorn app.main:app --reload
   pytest
   ```

## Estructura

```
app/
  main.py       aplicación FastAPI
  db.py         engine, sesión y dependencia get_db
  models.py     modelos SQLAlchemy de las tablas legacy
tests/          pytest
db/init/        esquema y datos de prueba de MySQL
legacy/         código PHP de referencia
contract/       capturas de respuestas de producción
```
