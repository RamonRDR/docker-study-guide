# Compose Service Keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Keys of a service in the Compose file. The examples show only the lines of the subject; a real service also needs the safety settings, such as `read_only` and `cap_drop`.

## `image`

Says which image the service runs. Together with `build`, it is the name given to the image that Compose builds.

**Syntax**

```text
image: NAME[:TAG][@DIGEST]
```

**Example**

```yaml
services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Note:** Use the full name in a shared file. A short name that you created with `docker tag` exists only on your machine.

**Lesson:** [Your First Compose File](../../modules/m05/first-compose-file/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#image)

## `build`

Says from which folder Compose builds the image of the service.

**Syntax**

```text
build: CONTEXT
```

**Example**

```yaml
services:
  api:
    build: .
    image: stockyard-api:0.1.0
```

**Note:** The path starts at the folder of the first Compose file. `up` builds only if the image is missing; after a change in the code, add `--build`.

**Lesson:** [Several Services](../../modules/m05/services-and-networks/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/build/)

## `command`

Replaces the `CMD` of the image for this service. One image can then serve for the API and for a task.

**Syntax**

```text
command: ["PROGRAM", "ARG"]
```

**Example**

```yaml
services:
  migrate:
    image: stockyard-api:0.2.0
    command: ["python", "-m", "app.migrate"]
```

**Note:** It does not replace the `ENTRYPOINT`; the command becomes its arguments. In the list form, no shell runs, so `&&` and `*` have no special meaning.

**Lesson:** [Migrations and Seed Data](../../modules/m06/migrations-and-seed-data/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#command)

## `ports`

Publishes ports of the service on the machine.

**Syntax**

```text
ports:
  - "127.0.0.1:MACHINE_PORT:CONTAINER_PORT"
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

**Note:** Without `127.0.0.1`, the port is open on every address of the machine. Other services of the project do not need this key: they call the port of the container by the name of the service.

**Lesson:** [Running Stockyard](../../modules/m00/running-stockyard/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/workload-spec/#ports)

## `environment`

Gives environment variables to the container. It wins over `env_file` and over the `ENV` of the image.

**Syntax**

```text
environment:
  NAME: VALUE
```

**Example**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    environment:
      LOW_STOCK: "10"
      LABEL_COLOR: ${LABEL_COLOR:-white}
```

**Note:** A name in `.env` does not enter the container by itself; write it here. Put numbers between quotes, because without them `1.10` arrives as `1.1`.

**Lesson:** [Variables and .env Files](../../modules/m05/variables-and-env-files/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#environment)

## `env_file`

Gives the container all the variables of a file, one `NAME=VALUE` per line.

**Syntax**

```text
env_file: FILE
```

**Example**

```yaml
services:
  show:
    image: stockyard-api:0.1.0
    env_file: settings.env
```

**Note:** It fills the container, not the `${NAME}` of the Compose file; that is the job of `.env`. Compose stops if the file does not exist.

**Lesson:** [Variables and .env Files](../../modules/m05/variables-and-env-files/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#env_file)

## `volumes`

Mounts volumes or folders in the service. A named volume must also be declared at the end of the file.

**Syntax**

```text
volumes:
  - VOLUME:PATH
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    volumes:
      - data:/data
volumes:
  data:
```

**Note:** `data:/data` is a volume, and `./data:/data` is a folder of the machine. Without the declaration at the end, Compose says "refers to undefined volume".

**Lesson:** [Several Services](../../modules/m05/services-and-networks/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#volumes)

## `networks`

Lists the networks that the service joins. Without it, the service joins the network `default` of the project.

**Syntax**

```text
networks:
  - NETWORK
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    networks:
      - front
      - back
networks:
  front:
  back:
    internal: true
```

**Note:** A service with this key leaves `default`, so the names of the services that stayed there stop working. Two services need at least one network in common.

**Lesson:** [Several Services](../../modules/m05/services-and-networks/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#networks)

## `depends_on`

Sets the start order. With `condition`, the service waits until the dependency is healthy or has ended well.

**Syntax**

```text
depends_on:
  SERVICE:
    condition: service_started|service_healthy|service_completed_successfully
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1"]
```

**Note:** The short list form waits only for the start, not until the dependency is ready. It acts when Compose starts the service; if the dependency fails later, the program must handle it.

**Lesson:** [Startup Order and Readiness](../../modules/m05/startup-order/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/workload-spec/#depends_on)

## `secrets`

Gives a service a private file at `/run/secrets/NAME`. The file is declared at the end of the Compose file.

**Syntax**

```text
secrets:
  - NAME
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.2.0
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
secrets:
  db_password:
    file: ./secrets/db_password.txt
```

**Note:** Compose mounts the file and does not encrypt it. The program must read the path, and the file must stay out of Git and of the build context.

**Lesson:** [Database Credentials](../../modules/m06/database-credentials/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/container-spec/#secrets)

## `profiles`

Marks a service as optional. It starts only when you ask for the profile or name the service.

**Syntax**

```text
profiles:
  - PROFILE
```

**Example**

```yaml
services:
  sample:
    image: stock-modes:1
    profiles:
      - demo
```

**Note:** Start it with `docker compose --profile demo up`, with the option before `up`. Use the same option in `down`, or its container stays.

**Lesson:** [Overrides and Profiles](../../modules/m05/overrides-and-profiles/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/profiles/)

## `develop`

Says what `docker compose watch` does when a file changes: copy it into the container, copy and restart, or build again.

**Syntax**

```text
develop:
  watch:
    - action: sync|sync+restart|rebuild
      path: SOURCE
      target: CONTAINER_PATH
```

**Example**

```yaml
services:
  board:
    build: .
    image: shelf-board:1
    develop:
      watch:
        - action: sync+restart
          path: ./board.py
          target: /srv/board.py
        - action: rebuild
          path: ./Dockerfile
```

**Note:** `sync` needs a service with `build`, a writable filesystem and files that belong to the user of the container. Use it only for development.

**Lesson:** [Rebuilding During Development](../../modules/m05/rebuild-and-watch/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/develop/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Compose Commands](../compose-commands/README.md) · [Next: Health and Restart](../health-and-restart/README.md)
