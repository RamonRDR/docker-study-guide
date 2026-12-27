# Development & Test Environments: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Lo que comparten los dos entornos:

```yaml
# practice/m09/development-and-test-environments/answer/compose.yaml
# What every environment has. Alone, it opens no port and keeps no data.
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
    secrets:
      - db_password
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 1s
      timeout: 3s
      retries: 30

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-environments:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    tmpfs:
      - /tmp
    networks:
      - back
    # The check comes from the image. During the start, ask every second and not every five.
    healthcheck:
      start_period: 10s
      start_interval: 1s
    depends_on:
      migrate:
        condition: service_completed_successfully

networks:
  back:
    internal: true

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

Lo que solo tiene desarrollo:

```yaml
# practice/m09/development-and-test-environments/answer/compose.dev.yaml
# Development: a port on this machine, data that stays, and a new image after each change.
name: stock-dev

services:
  db:
    volumes:
      - data:/var/lib/postgresql/data

  api:
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - front
    develop:
      watch:
        - action: rebuild
          path: ../../../../stockyard-postgresql/app

networks:
  front:

volumes:
  data:
```

Lo que solo tienen las pruebas:

```yaml
# practice/m09/development-and-test-environments/answer/compose.test.yaml
# Tests: no port, and a database in memory that ends with its container.
name: stock-test

services:
  db:
    tmpfs:
      - /var/lib/postgresql/data:uid=70,gid=70,mode=0700,size=256m

  # It starts only with "docker compose run".
  tests:
    build: ./checks
    image: stock-environments-tests:1
    scale: 0
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    networks:
      - back
    depends_on:
      api:
        condition: service_healthy
```

## Resultado esperado

```text
$ python practice/check.py m09/development-and-test-environments --answer --run
Checking practice/m09/development-and-test-environments/answer/compose.yaml
Result: no problem found.
```

La prueba del requisito 7, en la carpeta del proyecto. Desarrollo está en ejecución, y alguien guardó ahí `MINE-1`:

```text
$ docker compose --file compose.yaml --file compose.test.yaml up --build --detach --wait
$ docker compose --file compose.yaml --file compose.test.yaml run --rm tests
ok: a new item is stored
ok: a negative quantity is refused
ok: the refused item changed nothing
$ docker volume ls --filter name=stock-
DRIVER    VOLUME NAME
local     stock-dev_data
$ docker compose --file compose.yaml --file compose.test.yaml down
$ curl http://127.0.0.1:8080/items
[{"sku":"BOLT-M8","quantity":12},{"sku":"MINE-1","quantity":1},{"sku":"NUT-M8","quantity":30}]
```

Las líneas de Compose sobre contenedores no aparecen. No hay un volumen de las pruebas, ni antes ni después. Para limpiar, todavía en la carpeta:

```bash
docker compose --file compose.yaml --file compose.dev.yaml down --volumes
docker image rm stock-environments:1 stock-environments-tests:1
cd ../../../..
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisiones

**El nombre está en el archivo.** `--project-name` funciona, pero solo cuando una persona lo recuerda. Con `name` en el segundo archivo, los archivos que describen las pruebas también eligen su proyecto.

**Agregar, nunca quitar.** Con el puerto en la base, las pruebas necesitarían `!reset`, y un entorno nuevo podría olvidarlo. Una base cerrada hace inofensivo el error: sin el segundo archivo, nadie llega a la API.

**La base de datos en memoria es un segundo cerrojo.** Incluso con el nombre equivocado, las pruebas no tendrían un volumen que dañar. Compose también rechaza un volumen y un `tmpfs` en la misma ruta, así que nadie puede devolver `data` a la base sin notarlo. También es más rápida, pero usa memoria, y por eso tiene un límite.

**Rechazado: `sync+restart`.** Es más rápido que `rebuild`, pero escribe dentro del contenedor. `read_only` tendría que irse, y desarrollo dejaría de parecerse a las pruebas.

**Un detalle: `start_interval`.** La imagen comprueba la salud cada cinco segundos. Durante los primeros diez segundos, este archivo comprueba cada segundo, así que cada entorno está listo unos segundos antes. Necesita Docker Engine 25 o más nuevo.

## Extensiones

1. No. Dice `stopped: this database is not new, so it may be somebody's work`, y el código de salida es 1. La primera ejecución dejó `HOOK-3` ahí. Ese rechazo es la protección que faltó el viernes. Ejecuta `down` y `up` otra vez: sin volumen, la base de datos es nueva.
2. En el orden base, desarrollo, pruebas, Compose se detiene con un error: el volumen y el `tmpfs` tienen la misma ruta. Es suerte, no un plan. Quien revisa los comandos debería notarlo, y un script con solo dos opciones lo evita.
3. Un script pequeño, con una palabra para cada entorno, es el camino más claro. La variable `COMPOSE_FILE` también funciona, pero se queda en la terminal: horas después, un `down --volumes` puede alcanzar el entorno en el que no estabas pensando. Si la usas, mira antes `docker compose ls`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
