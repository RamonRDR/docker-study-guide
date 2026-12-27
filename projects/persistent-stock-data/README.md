# Persistent Stock Data

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep, back up and restore the stock data while containers are replaced

## Level

Junior. Allow 2 to 3 hours.

## Prerequisites

[Volume Backup and Restore](../../modules/m03/backup-and-restore/README.md). You also use [Named Volumes](../../modules/m03/named-volumes/README.md), [Environment Variables](../../modules/m03/environment-variables/README.md), [Read-Only Containers and tmpfs](../../modules/m03/tmpfs-and-read-only/README.md) and [Your First Compose File](../../modules/m05/first-compose-file/README.md). The terminal is in the main folder of the guide, and port 8080 is free.

## Scenario

A fictional hardware store counts its screws with Stockyard 0.1.0. Twice this month the stock was empty in the morning, always after somebody updated the container. The store also asked for a backup, and a colleague wrote two tasks for it, `backup` and `restore`. They have never been tested.

The store does not want to stop selling to make a copy. In M03 you stopped the program and joined the files with tar. Here, `backup.py` uses the backup function of SQLite, which makes a correct copy while the API works:

```python
# practice/m09/persistent-stock-data/start/keeper/backup.py
"""Copy the stock to /backups while the API works, and check the copy."""
import os
import sqlite3
from contextlib import closing

SOURCE = "/data/stockyard.db"
TARGET = "/backups/stock.db"

# mode=ro does not create an empty database when the volume is the wrong one.
with closing(sqlite3.connect("file:%s?mode=ro" % SOURCE, uri=True)) as source, \
        closing(sqlite3.connect(TARGET + ".part")) as target:
    source.backup(target)
    state = target.execute("PRAGMA integrity_check").fetchone()[0]
    total = target.execute("SELECT COUNT(*) FROM items").fetchone()[0]
if state != "ok":
    raise SystemExit("the copy is damaged: " + state)
# The previous backup is replaced only by a complete one.
os.replace(TARGET + ".part", TARGET)
print("saved %d items" % total)
```

The programs in `keeper` are correct. The defects are in `compose.yaml`.

## Requirements

1. The API stores its data in `/data/stockyard.db`, in the volume `data`. The stock survives the replacement of the container.
2. `backup` reads `data` and cannot change it. It writes the copy in another volume, `backups`, mounted at `/backups`.
3. `restore` reads `backups` and cannot change it. It writes in a third volume, `trial`, mounted at `/data`. It never touches the volume of the API.
4. A new task, `inspect`, uses the image of the API to print the stock of the volume `trial`.
5. In each service, write first the volume that it reads and then the one that it writes.
6. The three tasks have `scale: 0`, no network and the same protections as the API.
7. You show the complete story: store two items, make a backup, damage the stock, replace the container, restore and read both volumes.

## Getting started

`scale: 0` is new: the service is in the file, but `up` creates no container for it. `docker compose run --rm backup` starts it once.

Go to the folder, start the project as it is, store one item and repeat what the store does. In Bash:

```bash
cd practice/m09/persistent-stock-data/start
docker compose up --build --detach --wait
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
docker compose run --rm backup
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

In PowerShell, only the `curl` with data changes:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
```

The stock disappears, and the backup fails with an error. Both have the same cause. Which file does the API write, and where does that path live? Draw the services and the volumes, with one arrow for each reading and each writing, before you edit. Then remove the project with `docker compose down --volumes` and correct the file.

## Check your work

From the main folder of the guide:

```bash
python practice/check.py m09/persistent-stock-data
python practice/check.py m09/persistent-stock-data --run
```

At the start, there are 13 problems. A message such as `backup: volumes.0.read_only is not True` speaks of the first volume in the list of `backup`, because the count starts at 0. With `--run`, the checker tells the story of requirement 7 in a project of its own and compares the numbers of the two volumes.

The checker cannot see how often the store makes a copy, whether the copy leaves the machine, or whether anybody knows how to use it. Write three lines about this for the store. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Cause of the loss | "The volume did not work" | The path of the database was outside the volume | You show where the file was before and after |
| Access of each task | Every task can write everywhere | Each one writes only its own result | You explain which mistake each `ro` prevents |
| Proof of the restore | The command ended well | You read the restored items | You compare them with the damaged original, which did not change |
| Text for the store | It says that the data is safe | It says when to copy and how to restore | It says what is lost between two copies, and what the volume does not survive |

## Extensions

1. Run `restore` a second time. What does it say, and how do you repeat the test without risk to `data`?
2. Take the copy out of the engine, to a file of your machine, without a bind mount.
3. The stock in `trial` is right and the one in `data` is damaged. Write the steps that put the good one in the place of the bad one. What must stop first?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
