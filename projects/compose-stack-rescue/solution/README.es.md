# Compose Stack Rescue: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Las seis causas, en el orden en que aparecen:

| Síntoma | Evidencia | Cambio |
|---|---|---|
| `db` termina con 1, y dos veces más después | `docker compose logs db`: `could not create lock file "/run/postgresql/.s.PGSQL.5432.lock": Permission denied` | El `tmpfs` del socket vuelve a ser del usuario 70 |
| `db` está `unhealthy`, y su log dice `ready to accept connections` | `docker inspect` de la salud: `127.0.0.1:5433 - no response` | La comprobación pregunta al puerto 5432 |
| `migrate` termina con 1 | Su log: `No such file or directory: '/run/secrets/db-password'` | La ruta tiene el nombre del secreto, `db_password` |
| `api` queda `unhealthy` después de más de un minuto, sin error en el log | `Health check exceeded timeout (5s)`, y `NanoCpus` es 20000000, que es 0,02 de un procesador | `cpus: 0.5` |
| Todo sano, y la llamada da 502 | El log de `gateway`: `Name or service not known` | `gateway` también entra en `internal` |
| Todo sano, la llamada funciona, y `CHAIN-2` desaparece después de un reemplazo | `SHOW data_directory` da `/tmp/pgdata`, y la carpeta del volumen está vacía | `PGDATA` apunta al volumen |

```yaml
# practice/m09/compose-stack-rescue/answer/compose.yaml
name: stock-rescue

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
      PGDATA: /var/lib/postgresql/data
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70,mode=0775
    networks:
      - storage
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--port", "5432", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 10
    restart: on-failure:2

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-rescue-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    cpus: 0.5
    mem_limit: 128m
    tmpfs:
      - /tmp
    networks:
      - storage
      - internal
    depends_on:
      migrate:
        condition: service_completed_successfully

  gateway:
    <<: *hardening
    build: ./gateway
    image: stock-rescue-gateway:1
    environment:
      UPSTREAM: http://api:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8090"
    networks:
      - public
      - internal
    depends_on:
      api:
        condition: service_healthy

networks:
  public:
  internal:
    internal: true
  storage:
    internal: true

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Resultado esperado

```text
$ python practice/check.py m09/compose-stack-rescue --answer --run
Checking practice/m09/compose-stack-rescue/answer/compose.yaml
Result: no problem found.
```

La última causa tiene una trampa. El cambio de `PGDATA` crea un contenedor nuevo, y los artículos que viven en `/tmp` terminan con el viejo. Sálvalos primero, en la carpeta del proyecto. En Bash:

```bash
docker compose exec -T db pg_dump --username stockyard --clean --if-exists stockyard > today.sql
```

Cambia la línea, inicia el conjunto otra vez y devuelve los artículos:

```bash
docker compose up --detach --wait
docker compose exec -T db psql --username stockyard --quiet --set ON_ERROR_STOP=1 < today.sql
curl http://127.0.0.1:8080/items
```

```text
[{"sku":"BOLT-M8","quantity":12},{"sku":"CHAIN-2","quantity":9},{"sku":"NUT-M8","quantity":30}]
```

PowerShell no tiene `<`: usa `Get-Content today.sql | docker compose exec -T db psql --username stockyard --quiet`. Esta forma no se ejecutó para esta guía. Al final:

```bash
rm today.sql
docker compose down --volumes
docker image rm stock-rescue-api:1 stock-rescue-gateway:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisiones

**Sigue las dependencias, no el ruido.** `gateway` y `api` quedan en `Created` hasta que `db` y `migrate` hacen su parte. Sus logs vacíos son correctos. El primer servicio que no estaba como debía siempre fue el correcto para leer.

**La API lenta.** Un límite de memoria mata y deja 137. Un límite de procesador solo hace todo lento y no deja nada en el log. La API estaba lista, y una llamada a `/health` dentro del contenedor tardó 29 segundos. La prueba es esa diferencia entre "lista" en el log y el tiempo de la respuesta.

**Rechazado: un límite de tiempo mayor en la comprobación de salud.** El conjunto quedaría en verde con una API que nadie puede usar.

**Rechazado: el gateway en `storage`.** El nombre `api` se resolvería, también con una línea. Pero el único servicio que recibe solicitudes llegaría entonces directamente a la base de datos.

**Rechazado: volver enseguida a la versión del jueves.** En la vida real, muchas veces es el mejor primer paso a las 7:40, si los datos están seguros: recuperar primero e investigar después. En este ejercicio no hay una versión anterior, y la investigación es el objetivo.

**El mensaje.** "Buenos días. El inventario no se inició hoy por varios cambios hechos el viernes sin una prueba. Ya funciona. Uno de los cambios había llevado el inventario a un lugar temporal: cada actualización habría borrado lo que ustedes escribieron. Lo encontramos antes de abrir y salvamos todos los artículos anotados esta mañana. Por favor, comparen cinco productos del estante con la pantalla. Desde hoy, cada cambio pasa por una prueba automática que guarda un artículo, actualiza el sistema y busca el artículo otra vez."

## Extensiones

1. Ninguna como error: el archivo es válido. Quien lee el resultado con cuidado puede ver el puerto 5433, `cpus: 0.02`, la red que falta en `gateway`, la ruta del secreto con otro nombre y `PGDATA` fuera del volumen. El dueño del `tmpfs` también se ve, pero hay que saber qué usuario ejecuta el servidor. `config` muestra lo que escribiste, no lo que causa.
2. No. La comprobación diría que el gateway está enfermo cuando lo está la API, y una herramienta que reemplaza contenedores enfermos reemplazaría el equivocado. Una segunda dirección, como `/ready`, puede responder sobre el camino completo para el monitoreo, sin decidir la salud del contenedor.
3. Los tres comandos de "Cómo empezar" son la prueba: guardar un artículo, reemplazar todos los contenedores, pedir el artículo. Ejecútalos en CI, con una comparación en el último. Las primeras cinco causas fallan antes del final de `up --wait` o en la primera solicitud, y la sexta falla en la comparación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
