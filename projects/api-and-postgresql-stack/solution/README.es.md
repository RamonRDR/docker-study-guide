# API & PostgreSQL Stack: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

```yaml
# practice/m09/api-and-postgresql-stack/answer/compose.yaml
name: branch-stock

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

# The migration and the API are the same program for the database, so they share one block.
x-database-access: &database-access
  DB_HOST: db
  DB_NAME: branch_stock
  DB_USER: branch_app
  DB_PASSWORD_FILE: /run/secrets/branch_password

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_DB: branch_stock
      POSTGRES_USER: branch_app
      POSTGRES_PASSWORD_FILE: /run/secrets/branch_password
    secrets:
      - branch_password
    volumes:
      - pgdata:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - storage
    healthcheck:
      # Over TCP: the temporary server of the first start answers only on the socket.
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "branch_app", "--dbname", "branch_stock"]
      interval: 2s
      timeout: 3s
      retries: 30
    mem_limit: 256m
    # A database needs time to write what it has in memory.
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]
    environment: *database-access
    secrets:
      - branch_password
    networks:
      - storage
    depends_on:
      db:
        condition: service_healthy

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    environment: *database-access
    secrets:
      - branch_password
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - counter
      - storage
    depends_on:
      db:
        condition: service_healthy
      migrate:
        condition: service_completed_successfully
    mem_limit: 128m
    restart: unless-stopped

networks:
  counter:
  storage:
    internal: true

volumes:
  pgdata:

secrets:
  branch_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

## Resultado esperado

```text
$ python practice/check.py m09/api-and-postgresql-stack --answer --run
Checking practice/m09/api-and-postgresql-stack/answer/compose.yaml
Result: no problem found.
```

Iniciado a mano, sin algunas columnas:

```text
api: Up 5 seconds (healthy)
db: Up 9 seconds (healthy)
migrate: Exited (0) 6 seconds ago
migrate-1  | applied: 001_items.sql, 002_seed.sql
```

En reposo, `docker stats` mostró unos 43 MB para la API y 32 MB para la base de datos, lejos de los dos límites. Para limpiar:

```bash
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml down --volumes
docker image rm branch-stock-api:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisiones

**Un bloque para el acceso a la base de datos.** El defecto peligroso es una migración en una base y una API en otra. Con `x-database-access`, los dos servicios no pueden estar en desacuerdo. Los nombres en `db` todavía deben coincidir a mano, porque la imagen de PostgreSQL lee otras variables.

**`migrate` no tiene política de reinicio.** Debe terminar. Si falla, la API no se inicia y el log tiene la razón. Una tarea que lo intenta sin fin la escondería.

**30 segundos para detenerse.** El valor por defecto es 10. PostgreSQL suele necesitar menos, pero si el tiempo termina en medio de una escritura grande, el siguiente inicio debe recuperar los datos y tarda más. Un límite mayor no cuesta nada cuando la parada es rápida.

**Rechazado: `include` o el archivo publicado con un override.** Un override muestra solo las diferencias y es una buena elección cuando son pocas. Aquí cambian los nombres, las redes, el volumen y el secreto, y quien lee necesitaría dos archivos para entender un entorno.

**Rechazado: puerto 5432 en `127.0.0.1` "para un cliente gráfico".** `docker compose exec db psql` da el mismo acceso sin un puerto abierto.

## Extensiones

1. El mensaje tiene la ruta, pero no la solución: `bind source path does not exist: …/secrets/db_password.txt`. Da a la sucursal un pequeño `start.py` propio, que crea el archivo y llama a Compose. Una línea en el README también ayuda, pero alguien se la va a saltar.
2. La imagen hace de `POSTGRES_USER` un superusuario, así que un fallo de la API podría borrar tablas, leer otras bases del servidor y crear usuarios. Con dos usuarios, `migrate` se conecta como dueño de las tablas, y la API como un usuario que solo lee y escribe en `items`. Cuesta un segundo archivo de contraseña y una migración más, con las líneas de `GRANT`. Vale la pena cuando la API recibe solicitudes de personas que no conoces.
3. Los archivos de una versión principal no los lee la siguiente: el servidor nuevo se niega a iniciar con el volumen viejo. Haz un `pg_dump` con la versión vieja, inicia la nueva con un volumen vacío, restaura, compara y guarda el volumen viejo hasta que confíes en el resultado. Lee también la [página de la imagen](https://hub.docker.com/_/postgres), porque la ruta de los datos también cambia en la versión 18.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
