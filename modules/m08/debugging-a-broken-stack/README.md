# Debugging a Broken Stack

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reproduce a failure across services, isolate one cause and confirm the fix

## Prerequisites

[Disk Usage and Pruning](../disk-usage/README.md), with port 8080 free and the terminal in the main folder of the repository.

## Concepts

[Diagnosing a Connection](../../m04/network-diagnosis/README.md) followed one connection. In a project with several services, a failure often appears far from its cause: the API does not answer because the migration failed, and the migration failed because of one wrong name. Work in this order:

1. **Reproduce.** Choose one command that shows the failure, and always repeat the same one.
2. **List the states.** `docker compose ps --all` shows every service, also those that ended.
3. **Go to the first cause.** Follow `depends_on` from the service that fails back to the first one that is not as it should be.
4. **Read its evidence.** Exit code, `OOMKilled`, log, health and ports.
5. **Change one thing.** Write what you expect from the change, make it, and repeat the command of step 1.

If the failure changes, you made progress: one cause is gone, and the next one is visible. If it stays the same, undo the change.

## Examples

The folder of this lesson has Stockyard 0.2.0 with changes made in a hurry. Do not read its Compose file yet. Create the local password file, as in M06, and start the project:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
cd ../practice/m08/debugging-a-broken-stack/start
docker compose up --build --detach
```

The command to reproduce is a call to the API. In PowerShell on Windows, write `curl.exe`. After it, list the states and read the first suspect:

```bash
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
docker compose logs --tail 1 migrate
```

## Expected results

`up` already ends with an error, and the call finds nobody:

```text
service "migrate" didn't complete successfully: exit 1
curl: (7) Failed to connect to 127.0.0.1 port 8080 after 0 ms: Couldn't connect to server
api: Created
db: Up 8 seconds (healthy)
migrate: Exited (1) 5 seconds ago
migrate-1  | psycopg.OperationalError: ... FATAL:  database "stock" does not exist
```

Read it backwards. The API is `Created`, so it never ran, and its log is empty: it is not the cause. It waits for `migrate`, which ended with 1. `db`, before it, is healthy. The first cause is in `migrate`, and its log names a database, `stock`, that does not exist.

## Common errors

Starting with the service that the user sees: it is often only the last victim. Reading all the logs together: start with one service. Changing three things and seeing it work: you do not know which one mattered, or what you broke. Deleting the volume to "start clean": it destroys data and evidence, and this failure would come back.

## Safety

While you diagnose, do not remove protections and do not publish the port of the database: ask from inside, with `docker compose exec`. In a system with real users, write down each change and its time, so that you can undo it.

## Guided activity

Now open `compose.yaml`, compare the two services that use the database, and correct only the cause that you found. Then repeat:

```bash
docker compose up --detach
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

The project has two more causes, one behind the other. For each one, write the symptom, the evidence that proves it and the smallest change, and test before you go on. The container of the API is called `broken-stack-api-1`, if you need `docker inspect`. If a service needs more memory, give it 128 MB. Leave the checker for the end, because its list gives the answers:

```bash
cd ../../../..
python practice/check.py m08/debugging-a-broken-stack
```

With the file as it was at the start, it shows:

```text
Checking practice/m08/debugging-a-broken-stack/start/compose.yaml
problem: api: container port 8080 is not published
problem: migrate: environment.DB_NAME is not stockyard
problem: api: mem_limit is not 134217728
Result: 3 problem(s).
```

Compare with the [answer](../answers/README.md#debugging-a-broken-stack), which also cleans up.

## Summary

Reproduce with one command, list the states, go back to the first service that is wrong and read its evidence. Repair one cause at a time and repeat the same command. A different failure is progress.

## Navigation

[Guide](../../../README.md) · [Previous: Disk Usage and Pruning](../disk-usage/README.md) · [Next: Beyond One Machine](../beyond-one-machine/README.md)
