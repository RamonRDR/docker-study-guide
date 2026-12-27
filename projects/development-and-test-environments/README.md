# Development & Test Environments

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate development and test environments that do not share data

## Level

Mid-level. Allow 2 to 4 hours.

## Prerequisites

[Overrides and Profiles](../../modules/m05/overrides-and-profiles/README.md) and [Testing Against a Real Database](../../modules/m06/testing-with-containers/README.md). You also use [Read-Only Containers and tmpfs](../../modules/m03/tmpfs-and-read-only/README.md) and [Rebuilding During Development](../../modules/m05/rebuild-and-watch/README.md). The terminal is in the main folder of the guide, and port 8080 is free.

## Scenario

A fictional team works on Stockyard 0.2.0. On Friday, somebody ran the tests and the examples that a colleague had prepared for a customer were full of test items. The team knows that `--project-name` separates the environments, and one person forgot it. They ask for an environment that is separate even when somebody forgets.

Today `compose.yaml` has everything, `compose.dev.yaml` is almost empty, and `compose.test.yaml` only adds a service. Its tests call the API from outside, as a client does, and stop if the database is not new:

```python
# practice/m09/development-and-test-environments/start/checks/check_api.py
"""Check the API from outside, as a client does. It needs a database that nobody has used."""
import json
import sys
import urllib.error
import urllib.request

URL = "http://api:8080/items"
SEED = [{"sku": "BOLT-M8", "quantity": 12}, {"sku": "NUT-M8", "quantity": 30}]


def call(item=None):
    body = None if item is None else json.dumps(item).encode("utf-8")
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except urllib.error.HTTPError as error:
        return error.code, None


if call() != (200, SEED):
    sys.exit("stopped: this database is not new, so it may be somebody's work")
new = {"sku": "HOOK-3", "quantity": 4}
checks = {
    "a new item is stored": call(new)[0] == 201 and new in call()[1],
    "a negative quantity is refused": call({"sku": "HOOK-3", "quantity": -1})[0] == 422,
    "the refused item changed nothing": new in call()[1],
}
for name, passed in checks.items():
    print("%s: %s" % ("ok" if passed else "FAILED", name))
sys.exit(not all(checks.values()))
```

## Requirements

1. `compose.yaml` has only what the two environments share. Alone, it publishes no port, declares no volume and has no name.
2. `compose.dev.yaml` calls the project `stock-dev`. It adds the port 8080 of the API on `127.0.0.1`, the network `front` for the API, and the volume `data` for the database.
3. In development, a change in `stockyard-postgresql/app` creates a new image with `docker compose watch`. The container stays read-only.
4. `compose.test.yaml` calls the project `stock-test`. It publishes nothing, and all its services are only on `back`.
5. In the tests, the files of the database live in memory: a `tmpfs` with the options `uid=70,gid=70,mode=0700,size=256m`, in this order.
6. The service `tests` waits for a healthy API and starts only with `docker compose run`.
7. The two environments can run at the same time, and stopping the tests changes nothing in development.

## Getting started

The Compose files are in `practice/m09/development-and-test-environments/start`. Before you edit, make a table with three columns: both, only development, only tests. Put in it each port, network, volume and name of `compose.yaml`. The table is almost the solution.

Create the password file, and look at what Compose understands for each environment. `config` starts nothing:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/development-and-test-environments/start
docker compose --file compose.yaml --file compose.dev.yaml config
docker compose --file compose.yaml --file compose.test.yaml config
```

Compare the first line and the end of the two results. Which volume would the tests use today? A name can be in any of the files, and the last file wins.

## Check your work

From the main folder of the guide:

```bash
python practice/check.py m09/development-and-test-environments
python practice/check.py m09/development-and-test-environments --run
```

The checker reads both environments. A line that starts with `[test]` is about `compose.yaml` with `compose.test.yaml`, and the others are about development. At the start, there are 7. With `--run`, it calls the API of development through its port, and then starts the test environment and runs the tests.

It uses its own project names, so it does not prove requirement 7, and it does not try `watch`. Do both by hand: store an item in development, run the tests, stop them and ask for the item. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Separation | It depends on an option that a person types | The files give each environment its name | You show the two running, and the item that survived |
| Base file | It has things that one environment must remove | It has only what both use | A forgotten second file opens nothing |
| Data of the tests | It stays in a volume | It ends with the container | You explain why the tests refuse a used database |
| Development | The code changes inside a container with fewer protections | `watch` creates a new image | You compare the time of `rebuild` with the protections that `sync` would cost |

## Extensions

1. Run `tests` twice without stopping the environment. The second time fails. Is it a defect of the tests?
2. What happens if you give all three files to Compose at the same time? Use `config` to find out, and say who should notice.
3. The files are long to type. How do you make the two commands short without putting the danger back?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
