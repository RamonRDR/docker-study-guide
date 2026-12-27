# M05: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Your First Compose File

These lines were missing in the service:

```yaml
environment:
  STOCKYARD_DB: /data/stock.db
ports:
  - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
read_only: true
```

- Without `environment`, the API works, but it stores the data in the default file of the image, `/data/stockyard.db`.
- Without `ports`, the service is healthy and the machine cannot call it.
- Without `read_only`, nothing fails, and that is why this one is the easiest to miss.

The service would start without the old items. Compose adds the name of the project to the volume, so `data` in this file is the volume `stock-from-run_data`, and the command used one called only `data`. The backup lesson of M03 shows how to move the content of a volume. The complete file is [here](../../../practice/m05/first-compose-file/answer/compose.yaml).

[Back to the lesson](../first-compose-file/README.md)

## Daily Compose Commands

1. `start 1` and `start 2`. `up` started the same container again, so its log goes on.
2. The same two lines. The container was already running and equal to the file, so Compose answered `Running` and did nothing.
3. Nothing. `down` removed the container and, with it, the log.
4. Only `start 3`. The container is new and its log is empty, but the journal in the volume still had two lines.
5. Only `start 1`. `down --volumes` deleted the journal too.

Remove everything by name and go back to the main folder:

```bash
docker compose down --volumes
docker image rm shift-journal:1
cd ../../../..
```

[Back to the lesson](../compose-commands/README.md)

## Several Services

- **Network.** `api` was on `stock` and `report` on `office`. Without a network in common, the name `api` does not exist for `report`. Its log would say:

```text
report-1  | no answer: <urlopen error [Errno -2] Name or service not known>
```

- **Volume.** It was mounted at `/srv/data`, but the API writes in `/data`. With `read_only`, that folder cannot be written, so the API is never healthy.
- **Port.** `report` listens on nothing, so its port 9000 has no use. It would only occupy a port of the machine.

In the repaired file, both services have this list, and `office` is no longer declared at the end:

```yaml
networks:
  - stock
```

The complete file is [here](../../../practice/m05/services-and-networks/answer/compose.yaml).

[Back to the lesson](../services-and-networks/README.md)

## Startup Order and Readiness

`prepare` waits for the database to answer, and `report` waits for the table to exist:

```yaml
prepare:
  depends_on:
    db:
      condition: service_healthy

report:
  depends_on:
    prepare:
      condition: service_completed_successfully
```

- `report` does not need to name `db`, because `prepare` can only end well after `db` is healthy. Naming it would also be correct, and clearer if one day `prepare` is removed.
- With `service_started`, `report` would start together with `prepare` and could look for a table that does not exist yet.
- `--host 127.0.0.1` matters. During the first start, this image runs a temporary server that answers only inside the container, by a socket file. Without the option, the check could pass too early.

The complete file is [here](../../../practice/m05/startup-order/answer/compose.yaml). Docker's page about [startup order](https://docs.docker.com/compose/how-tos/startup-order/) has the current rules. Keep the image `practice-postgres:17` for M06.

[Back to the lesson](../startup-order/README.md)

## Variables and .env Files

1. `north`, `5`, `red` and 15 characters. The terminal wins over `.env` when Compose fills the file, and `run --env` wins over `env_file` in the container.
2. `north`, `20`, `white` and 15 characters. Without a value, Compose uses the default, and `environment` still exists with `white`. It wins over the `blue` of `env_file`.
3. The new line joins the two sides: Compose fills it from `.env`, and `environment` takes it to the container.

```yaml
environment:
  WAREHOUSE: ${WAREHOUSE}
```

Clean up. `git restore` returns `compose.yaml` to the version of the repository. In PowerShell, `rm` works too:

```bash
docker compose down
docker image rm label-settings:1
rm .env
git restore compose.yaml
cd ../../../..
```

[Back to the lesson](../variables-and-env-files/README.md)

## Overrides and Profiles

The repaired file:

```yaml
services:
  api:
    environment:
      STOCKYARD_DB: /tmp/test.db
    ports: !reset []
```

- `ports: []` adds an empty list to the list of the first file, so the port stays. `!reset` removes what came before.
- `STOCKYARD_DATABASE` was joined to the environment without an error, because Compose does not know which names a program reads. The API ignored it and used the volume.

With `/tmp/test.db`, the data is in the `tmpfs`, so each start of the tests begins empty. The volume is still mounted, but the API does not write in it. The complete file is [here](../../../practice/m05/overrides-and-profiles/answer/compose.test.yaml).

[Back to the lesson](../overrides-and-profiles/README.md)

## Rebuilding During Development

1. `watch` rebuilds the image and creates a new container. The log has only `version 2, limit 10, shelf B2`.
2. `watch` copies the file and restarts the same container. The log ends with `version 3, limit 10, shelf B2`.
3. Nothing happens. No rule has the path `compose.yaml`, so the log does not change.

After `up --detach`, the log has only this line:

```text
board-1  | version 2, limit 20, shelf B2
```

The version went back from 3 to 2. The new `LIMIT` needs a new container, and it comes from the image of step 1, which was built before version 3 existed. The synchronized file was only in the container that Compose replaced. `up --build` brings everything together. Then clean up and restore the files:

```bash
docker compose up --build --detach
docker compose logs
docker compose down
docker image rm shelf-board:1
git restore Dockerfile board.py compose.yaml
cd ../../../..
```

The new line is `version 3, limit 20, shelf B2`.

[Back to the lesson](../rebuild-and-watch/README.md)

## Validating a Compose File

Four lines caused the five problems:

- `${STOCKYARD_ADDRESS:-0.0.0.0}` in the port. The result shows `host_ip: 0.0.0.0`, every address of the machine. Write `127.0.0.1`, without a variable.
- `${STOCKYARD_READ_ONLY:-false}` in `read_only`. The service in the result has no `read_only` line. A protection should not depend on a variable that someone may forget.
- `cap_drop` in the service, with only `NET_RAW`. A key in the service replaces the one of the shared block; the lists are not added here, because this is one file and not a merge of two. Remove it, and `ALL` returns.
- `./data:/data` in the volumes. The `./` makes it a folder of the machine, `type: bind`. This causes two problems, because the volume `data` declared at the end has no use, and Compose leaves it out of the result. Write `data:/data`.

The port address and the `./` can be seen in the file by a careful reader. The lost `ALL` and the `read_only` are easier to see in the result. The complete file is [here](../../../practice/m05/validating-compose/answer/compose.yaml).

[Back to the lesson](../validating-compose/README.md)
