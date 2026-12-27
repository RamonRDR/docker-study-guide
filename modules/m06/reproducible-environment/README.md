# A Reproducible Environment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Start the whole project from a clean clone with one command and check it

## Prerequisites

[Testing Against a Real Database](../testing-with-containers/README.md), with the terminal in the main folder of the repository.

## Concepts

A new colleague clones the repository. How many steps separate the clone from an API that answers? Each manual step is a chance to forget one. A reproducible environment has one command, and the files decide the rest:

| What must be equal or ready | Who guarantees it |
|---|---|
| Python and PostgreSQL | The digests of the images |
| The packages | The lock with hashes |
| The schema and the first data | The migrations |
| The order | Health checks and `depends_on` |
| The password | `start.py`, which creates one on each machine |

The password is different on each machine on purpose. Reproducible means that everybody reaches the same behavior, not that everybody shares the same secret or the same data.

[start.py](../../../stockyard-postgresql/start.py) is short: it creates the password file if it is missing, and calls `docker compose up` with `--build` and `--wait`. It uses only the standard library, so the machine needs Docker and Python, and nothing else.

## Examples

Bring the project back to the state of a clean clone: no containers, no data and no password. Then use the single command, and use it again:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/items
```

## Expected results

Without the lines of Compose, which show each container until it is `Healthy` or `Exited`:

```text
password file: created
password file: already there
{"status":"ok"}
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

The second start creates nothing new and does not touch the data. The first build needs the internet for the images and the packages, and takes longer.

## Common errors

Testing only on the machine that already works: old volumes, images and files hide what is missing. "port is already allocated": Stockyard 0.1.0 or another program uses 8080; stop it, or set `STOCKYARD_PORT`. Writing a long list of steps in the README, instead of putting them in the command.

## Safety

One command also runs everything that the repository says. Before you start a project that you do not know, read its script and its Compose file: look for bind mounts outside the folder, published ports and extra permissions.

## Guided activity

A colleague deleted the folder of the project and cloned it again on the same machine. Git did not bring the password file, because it is ignored. Simulate that, and predict how `start.py` ends:

```bash
docker compose --file stockyard-postgresql/compose.yaml down
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
docker compose --file stockyard-postgresql/compose.yaml ps --all
docker compose --file stockyard-postgresql/compose.yaml logs --tail 1 migrate
```

Find what survived the deletion of the folder, and explain why the API is not running. How would you solve it if the data is fictional? And if the data matters? Compare with the [answer](../answers/README.md#a-reproducible-environment), which also cleans up the module.

## Summary

An environment is reproducible when a clean clone and one command give a working API. Digests, a lock, migrations, readiness and a generated password do the work. To prove it, start from nothing, and remember that volumes live outside the folder.

## Navigation

[Guide](../../../README.md) · [Previous: Testing Against a Real Database](../testing-with-containers/README.md)
