# Daily Compose Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use up, ps, logs, exec, stop and down and say what each one keeps or removes

## Prerequisites

[Your First Compose File](../first-compose-file/README.md), and the terminal in the main folder of the repository.

## Concepts

Six commands cover most days. They differ in what they touch:

| Command | What it does | What it keeps or removes |
|---|---|---|
| `up` | Creates what is missing and starts it | Keeps a container that is already right |
| `ps` | Lists the running containers of the project; `--all` adds the stopped ones | Changes nothing |
| `logs` | Shows what the services printed | Changes nothing |
| `exec` | Runs one more process in a running service | Keeps the container; a change made inside stays only in it |
| `stop` | Ends the processes | Keeps containers, logs, networks and volumes |
| `down` | Stops and removes | Removes containers, logs and networks; keeps volumes and images |

These commands work on services, so you write `journal` and not the long name of the container. They act only on the project of the file, and other projects on the machine stay as they are.

## Examples

The project in `practice/m05/compose-commands/example` has one service. At each start, it adds a line to a file in a volume and prints how many lines there are. Enter the folder, where Compose finds `compose.yaml` by itself:

```bash
cd practice/m05/compose-commands/example
docker compose up --build --detach
docker compose ps
docker compose exec journal id
docker compose exec journal cat /data/journal.txt
docker compose logs
```

Now stop it and ask again:

```bash
docker compose stop
docker compose ps
docker compose ps --all
docker compose exec journal id
```

## Expected results

The first `ps`, without some columns, and the answers of `exec` and `logs`:

```text
NAME                      SERVICE   STATUS
shift-journal-journal-1   journal   Up 2 seconds

uid=10001 gid=10001 groups=10001
start
journal-1  | start 1
```

After `stop`, `ps` shows only the header, and `ps --all` shows the container as `Exited (0)`. The last command fails, because there is no process to join:

```text
service "journal" is not running
```

## Common errors

Reading an empty `ps` as "the project was removed": use `ps --all` before you conclude. Running `down` to look at the logs later: `down` deletes them, so read the logs first. Leaving out `--detach` and pressing Ctrl+C: Compose stops the services, but does not remove them.

## Safety

`down --volumes` deletes the data of the project without asking. Before you use it, run `docker compose ps --all` and check that you are in the right project. `exec` enters as the user of the service; keep it that way, without `--user root`.

## Guided activity

The service is stopped, and its journal has one line. For each `logs` below, write all the lines that you expect to see. Then run the commands:

```bash
docker compose up --detach
docker compose logs
docker compose up --detach
docker compose logs
docker compose down
docker compose logs
docker compose up --detach
docker compose logs
docker compose down --volumes
docker compose up --detach
docker compose logs
```

Which command deleted the log, and which one deleted the journal? Why did the second `up` change nothing? Compare with the [answer](../answers/README.md#daily-compose-commands), which also cleans up.

## Summary

`up` brings the project to what the file says, `ps`, `logs` and `exec` let you look, `stop` keeps everything, and `down` removes the containers with their logs. Only `--volumes` deletes the data.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Compose File](../first-compose-file/README.md) · [Next: Several Services](../services-and-networks/README.md)
