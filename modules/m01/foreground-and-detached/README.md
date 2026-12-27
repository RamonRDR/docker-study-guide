# Foreground and Detached

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between foreground and detached execution and follow the logs of a container

## Prerequisites

[Container Lifecycle](../container-lifecycle/README.md).

## Concepts

In the foreground, the default of `docker run`, the terminal shows the output of the container and stays busy until the process ends. With `--detach`, the engine starts the container, prints its ID and gives the terminal back.

| Choose | When |
|---|---|
| Foreground | The task is short, or you want to see its result now |
| Detached | It is a service, such as an API, that must go on while you do something else |

The mode changes only the terminal. The container is the same, and in both cases the engine keeps what the main process writes to its standard output and error. `docker logs` reads that record.

## Examples

This program prints one order per second for 30 seconds. Start it detached and read its log in three ways:

```bash
docker run --detach --name orders --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders
docker logs --tail 2 --timestamps orders
docker logs --follow --tail 1 orders
```

`--tail` limits the lines, `--timestamps` adds the time that the engine recorded, and `--follow` keeps showing new lines. Press Ctrl+C after a few lines, and check the container:

```bash
docker inspect --format "{{.State.Status}}" orders
```

## Expected results

The second reading of the log, with your own times:

```text
2026-12-25T11:47:37.178457420Z order 3
2026-12-25T11:47:38.178750163Z order 4
```

After Ctrl+C, the state is still `running`, if the 30 seconds have not passed. You only stopped reading. When the program ends, `docker logs` still works, because the record stays until the container is removed. Remove it after it ends, with `docker rm orders`.

## Common errors

Pressing Ctrl+C on a container in the foreground and expecting it to go on: there, Ctrl+C reaches the program, and Python stops with exit code 130. Thinking that the ID printed by `--detach` means success: the process can end a second later, so check `docker ps` and the logs. Looking for a log file inside the container: `docker logs` shows only the standard output and error.

## Safety

Everything that a program prints stays in the log, and anyone who can use the engine can read it. Never print passwords or personal data. Detached containers are easy to forget: list them with `docker ps` before you finish for the day.

## Guided activity

A colleague says that this container is broken: it is running, but its log is empty. Before you run it, compare the command with the one in the examples and find the difference:

```bash
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker logs --tail 3 orders-quiet
```

Write what you expect from the two `docker logs`, explain the result and repair the command. Then choose the mode, foreground or detached, for: a script that prints a stock report; the Stockyard API during a day of work; a command that prints the version of Python. Compare with the [answer](../answers/README.md#foreground-and-detached).

## Summary

Foreground ties the terminal to the container; detached gives it back. The logs are the same in both modes, and `--follow` can be interrupted without stopping the container.

## Navigation

[Guide](../../../README.md) · [Previous: Container Lifecycle](../container-lifecycle/README.md) · [Next: Looking Inside](../exec-and-inspect/README.md)
