# M06: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## De SQLite a PostgreSQL

El segundo comando tarda casi 20 segundos, porque espera a que el primer escritor confirme, y muestra:

```text
(1,)
stored
```

El conteo es 1, de la primera vez que se ejecutó el escritor. La fila nueva del escritor aún no estaba confirmada. La paciencia resuelve esperas cortas, así que un escritor a la vez es suficiente cuando cada uno escribe rápido. No ayuda cuando muchos quieren escribir todo el tiempo.

1. SQLite. Hay un programa y un equipo. El precio es que el archivo sigue necesitando una copia de seguridad.
2. PostgreSQL. Dos equipos no pueden compartir el archivo con seguridad, y hay muchos escritores. El precio es el servicio, su contraseña y su disponibilidad.
3. SQLite. Muchos pueden leer al mismo tiempo, y hay un escritor. La cantidad de lecturas por sí sola no pide un servidor.

Para limpiar:

```bash
docker rm --force sqlite-writer
docker volume rm sqlite-stock
```

[Volver a la lección](../from-sqlite-to-postgresql/README.es.md)

## PostgreSQL en un contenedor

La fila sigue ahí, porque está en el volumen. Si `psql` dice que no puede conectarse, el servidor aún se está iniciando; repite el comando. La contraseña válida es la primera, `not-a-real-password`: la carpeta no estaba vacía, así que la variable nueva se ignoró sin ningún aviso.

```text
   sku   | quantity 
---------+----------
 BOLT-M8 |       12
(1 row)
```

Las partes corregidas del archivo Compose, sin el bloque `ports`:

```yaml
volumes:
  - data:/var/lib/postgresql/data
healthcheck:
  # Over TCP: during the first start, a temporary server answers only on the socket.
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
  interval: 2s
  timeout: 3s
  retries: 30
```

La imagen declara un volumen propio en `/var/lib/postgresql/data`. Con `data` montado una carpeta más arriba, Docker crea un volumen anónimo en la ruta exacta, y la base va allí. `docker compose down` no borra ese volumen, pero el próximo contenedor recibe otro, vacío. El inventario parece desaparecer, y el volumen llamado `data` nunca lo tuvo. El archivo completo está [aquí](../../../practice/m06/postgresql-container/answer/compose.yaml). Para limpiar:

```bash
docker rm --force shelf-db
docker volume rm shelf-data
```

[Volver a la lección](../postgresql-container/README.es.md)

## Una imagen para FastAPI

El build se detiene en `COPY requirements.in ./`, con "not found". El archivo existe en tu equipo, pero `stockyard-postgresql/.dockerignore` rechaza todo lo que no está en su lista, y `requirements.in` no está. La lista cuidadosa detectó el error. Las líneas corregidas son:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY migrations ./migrations
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

Un build no muestra nunca los otros dos:

- Sin `COPY migrations`, la imagen está completa para Docker. La preparación de la base no encontraría ningún archivo SQL y diría que no hay nada que aplicar, y la API fallaría después, sin su tabla.
- Sin `--host 0.0.0.0`, el servidor se inicia, y hasta la comprobación de salud pasa, porque se ejecuta dentro del contenedor. Solo fallan las llamadas desde fuera.

La solución comentada es [este Dockerfile](../../../practice/m06/fastapi-image/answer/Dockerfile). Para limpiar:

```bash
docker image rm fastapi-demo:1
```

[Volver a la lección](../fastapi-image/README.es.md)

## Conectar la API con la base de datos

El código es el mismo, y el tiempo no:

```text
{"error":"database unavailable"} 503 in 3.003288 s
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}] 200 in 0.009543 s
```

Con la base detenida, su nombre desaparece de la red, y la API sabe enseguida que no puede conectarse. Con la base en pausa, la conexión espera una respuesta que nunca llega, hasta el límite de 3 segundos. Por eso importa un límite de tiempo: una dependencia lenta puede hacer más daño que una detenida.

Las partes corregidas del servicio `api`:

```yaml
environment:
  DB_PASSWORD_FILE: /run/secrets/db_password
  # The name of the service, not localhost.
  DB_HOST: db
networks:
  - front
  - back
```

Si corriges solo el nombre, `db` sigue sin resolverse, porque la API está solo en `front` y la base solo en `back`. Si corriges solo la red, `localhost` sigue apuntando al contenedor de la API, donde nada escucha en el 5432. No lo resuelvas poniendo la base en `front`: dejaría de estar solo en la red interna. El archivo completo está [aquí](../../../practice/m06/connecting-api-and-database/answer/compose.yaml).

[Volver a la lección](../connecting-api-and-database/README.es.md)

## Migraciones y datos iniciales

El artículo no vuelve. `migrate` muestra `nothing to apply`, y la API responde:

```text
[{"sku":"BOLT-M8","quantity":12}]
```

Esto es bueno. El registro dice qué archivos se ejecutaron, no qué contienen las tablas. Si cada inicio restaurara el seed, desharía el trabajo de los usuarios.

Para el artículo nuevo, crea `migrations/003_washer.sql` con un `INSERT`, sin tocar `002_seed.sql`, y ejecuta `docker compose run --build --rm migrate`. El `--build` pone el archivo en la imagen. Muestra `applied: 003_washer.sql`. Si lo pruebas en tu copia, borra el archivo al final.

Las condiciones corregidas, la primera en `migrate` y la segunda en `api`:

```yaml
services:
  migrate:
    depends_on:
      db:
        condition: service_healthy
  api:
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
```

- Con `service_started` en `migrate`, el programa puede intentar conectarse mientras PostgreSQL aún prepara sus archivos, y terminar con error. También puede funcionar por suerte en un equipo rápido.
- Con `service_started` en `api`, la API se inicia aunque la migración falle, y responde con errores porque la tabla no existe.

El archivo completo está [aquí](../../../practice/m06/migrations-and-seed-data/answer/compose.yaml).

[Volver a la lección](../migrations-and-seed-data/README.es.md)

## Credenciales de la base de datos

La API responde `{"error":"database unavailable"}`. Lee el archivo en cada conexión, así que ya usa la contraseña nueva. La base mantiene la antigua en su volumen, donde el primer inicio la grabó. El log dice el motivo, sin la contraseña:

```text
FATAL:  password authentication failed for user "stockyard"
DETAIL:  Connection matched file "/var/lib/postgresql/data/pg_hba.conf" line 128: "host all all all scram-sha-256"
```

La base sigue sana, porque `pg_isready` solo pregunta si el servidor acepta conexiones; no inicia sesión. Después de `ALTER ROLE`, los dos lados coinciden, y la API responde sin reiniciarse.

Con una contraseña real, no la escribas en el comando, porque la terminal guarda un historial. Abre `psql` y usa `\password`, que la pide sin mostrarla.

En el archivo Compose, `db` y `api` pierden la variable con la contraseña, y ambos reciben el archivo:

```yaml
services:
  db:
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
  api:
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
```

El archivo completo está [aquí](../../../practice/m06/database-credentials/answer/compose.yaml).

[Volver a la lección](../database-credentials/README.es.md)

## Probar con una base de datos real

Solo falla `test_the_database_refuses_a_negative_quantity`, y el código de salida es 1. El final de la salida, resumido:

```text
AssertionError: CheckViolation not raised

FAILED (failures=1)
```

1. Pasa, porque la API rechaza el artículo con 422 antes de llegar a la base. Las dos pruebas comprueban dos protecciones distintas, y solo la que habla directamente con la base notó que faltaba la regla.
2. No la repares: bórrala. La siguiente ejecución crea otra a partir de las migraciones. Esa es la ventaja de una base desechable.
3. El proyecto sería el de desarrollo, `stockyard-postgresql`. Las pruebas se conectarían a tu base y borrarían todos tus artículos.

Elimina la base dañada, demuestra que una nueva pasa y haz la limpieza:

```bash
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml run --rm tests
docker compose --project-name stockyard-test --file compose.yaml --file compose.test.yaml down --volumes
docker ps --all --filter name=stockyard-test
cd ..
```

[Volver a la lección](../testing-with-containers/README.es.md)

## Un entorno reproducible

`start.py` crea una contraseña nueva y termina con un error. El estado, sin algunas columnas, y la última línea del log, sin la dirección:

```text
service "migrate" didn't complete successfully: exit 1

SERVICE   STATUS
api       Created
db        Up 3 seconds (healthy)
migrate   Exited (1) Less than a second ago

psycopg.OperationalError: connection failed: FATAL:  password authentication failed for user "stockyard"
```

El volumen `stockyard-postgresql_data` sobrevivió. La engine lo guarda por el nombre del proyecto, no en la carpeta. La base que contiene tiene la contraseña antigua, y el archivo nuevo tiene otra. `migrate` no pudo iniciar sesión, así que terminó con código 1, y la API, que espera su éxito, se creó, pero nunca se inició. El orden te protegió: ninguna API a medias respondió.

- Si los datos son ficticios, borra el volumen y empieza de nuevo.
- Si los datos importan, no borres el volumen. La base está en ejecución, así que dale la contraseña del archivo nuevo con `psql` y `\password`, como en [Credenciales de la base de datos](../database-credentials/README.es.md), y ejecuta `start.py` de nuevo.

El primer camino, con una prueba, y después la limpieza del módulo:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
docker compose --file stockyard-postgresql/compose.yaml down --volumes
docker image rm stockyard-api:0.2.0
rm stockyard-postgresql/secrets/db_password.txt
docker volume ls --filter name=stockyard-postgresql
```

Las imágenes de Python y PostgreSQL se quedan, porque se usan de nuevo.

[Volver a la lección](../reproducible-environment/README.es.md)
