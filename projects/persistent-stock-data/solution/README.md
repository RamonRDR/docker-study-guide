# Persistent Stock Data: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

The API wrote in `/tmp/stockyard.db`. `/tmp` is a `tmpfs`, so each new container started empty, while the volume at `/data` never received a file. That is also why `backup` found nothing: "unable to open database file".

With only that repaired, two more defects would appear: the backup went to a `tmpfs` that ends with the task, and the restore pointed to the original.

```yaml
# practice/m09/persistent-stock-data/answer/compose.yaml
name: stock-safe

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  api:
    <<: *hardening
    build: ../../../../stockyard
    image: stock-safe-api:1
    environment:
      STOCKYARD_DB: /data/stockyard.db
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    volumes:
      - data:/data
    tmpfs:
      - /tmp

  # The next three start only with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "backup.py"]
    scale: 0
    network_mode: none
    volumes:
      # It reads the stock and writes only the copy.
      - data:/data:ro
      - backups:/backups

  restore:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "restore.py"]
    scale: 0
    network_mode: none
    volumes:
      - backups:/backups:ro
      # Never the volume of the API: a bad backup must not destroy the original.
      - trial:/data

  # The same API on the restored volume, to read it as the shop would.
  inspect:
    <<: *hardening
    image: stock-safe-api:1
    command: ["python", "-c", "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT sku, quantity FROM items ORDER BY sku').fetchall())"]
    scale: 0
    network_mode: none
    volumes:
      - trial:/data
    tmpfs:
      - /tmp

volumes:
  data:
  backups:
  trial:
```

## Expected result

```text
$ python practice/check.py m09/persistent-stock-data --answer --run
Checking practice/m09/persistent-stock-data/answer/compose.yaml
Result: no problem found.
```

The story by hand, with the stock of `BOLT-M8` changed to 0 by mistake after the backup:

```text
$ docker compose run --rm backup
saved 2 items
$ docker compose run --rm restore
restored 2 items
$ docker compose run --rm inspect
[('BOLT-M8', 12), ('NUT-M8', 30)]
$ curl http://127.0.0.1:8080/items
[{"sku": "BOLT-M8", "quantity": 0}, {"sku": "NUT-M8", "quantity": 30}]
```

The restored volume has 12, and the original still has the mistake. Compose also prints lines about the containers that it creates; they are not shown here. To clean up, run this in the folder of the project:

```bash
docker compose down --volumes
docker image rm stock-safe-api:1 stock-safe-keeper:1
```

## Decisions

**Three volumes, not one.** A copy in `data` would be lost together with the original, for example with a wrong `docker volume rm`. `trial` exists so that a test of the restore never puts the store at risk.

**`ro` on what is only read.** A bug in the backup cannot damage the stock, and a bug in the restore cannot damage the backup.

**Reading with the program that the store uses.** `restore.py` already counts the items. `inspect` goes further: the API opens the file and finds the right quantities.

**Rejected: stopping the API and copying with tar.** It is correct and simple, and good when a stop is acceptable. The store wants to sell during the copy, and SQLite has a function for that. Copying the file of a working database with `cp` would be the dangerous middle way.

**The text for the store.** "We copy the stock every night after closing. If something goes wrong, you lose at most the changes of that day. The copy is still on the same computer, so it does not survive a broken disk: take it to another machine every week."

## Extensions

1. It says `refused: this volume already has a stock`. Remove only the test volume with `docker volume rm stock-safe_trial` and run it again. Compose creates an empty one.
2. `docker cp` reads from a container that was created and never started:

```bash
docker create --name stock-copy --cap-drop ALL --mount type=volume,src=stock-safe_backups,dst=/backups,readonly stock-safe-keeper:1
docker cp stock-copy:/backups/stock.db stock.db
docker rm stock-copy
```

Delete `stock.db` at the end, and do not commit it.

3. The API must stop first, because it would write in the file during the copy. Make a backup of the damaged stock too, if somebody may need it. Then:

```bash
docker compose stop api
docker run --rm --cap-drop ALL --mount type=volume,src=stock-safe_trial,dst=/from,readonly --mount type=volume,src=stock-safe_data,dst=/data stock-safe-keeper:1 cp /from/stockyard.db /data/stockyard.db
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

Ask what was sold after the backup before you do this: those changes disappear.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
