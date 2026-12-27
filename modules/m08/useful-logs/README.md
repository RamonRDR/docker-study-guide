# Useful Logs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send logs to standard output, filter them and limit their size

## Prerequisites

[Exit Codes and States](../exit-codes-and-states/README.md), with the terminal in the main folder of the repository.

## Concepts

`docker logs` shows only what the main process writes to its standard output and standard error. A program that writes to a file inside the container is silent for Docker, and the file is deleted with the container. So a program in a container writes its log to the standard output, and leaves the storage to the engine.

A useful line answers three questions: when, how serious and about what. The engine already records the time. The program adds a level, such as `INFO` or `WARNING`, and the identifier of the order or request.

The part of the engine that stores the lines is called a logging driver. In December 2026, the documentation describes two for local use:

| Driver | Size without options |
|---|---|
| [`json-file`](https://docs.docker.com/engine/logging/drivers/json-file/), the default | No limit: a busy container can fill the disk |
| [`local`](https://docs.docker.com/engine/logging/drivers/local/) | 5 files of 20 MB, compressed after they are full |

With both, `max-size` limits each file and `max-file` limits how many exist. When the last one is full, the oldest is deleted.

## Examples

The folder `practice/m08/useful-logs/orders` has a program that records one order per second. Build it, start it, wait about ten seconds and filter its log:

```bash
docker build --tag log-orders:1 practice/m08/useful-logs/orders
docker run --detach --name log-orders --cap-drop ALL log-orders:1
docker logs --since 3s log-orders
docker logs --timestamps --tail 2 log-orders
docker stop log-orders
```

`--since` chooses by time, which is what you need when you know the hour of the failure. It also accepts a complete time, and `--until` sets the end. Now see the limit work, with very small files, only for the demonstration:

```bash
docker run --detach --name log-small --log-opt max-size=1k --log-opt max-file=2 --user 10001 --cap-drop ALL practice-python:3.12 python -c "[print('order', n) for n in range(1, 201)]"
docker logs log-small
docker rm log-orders log-small
```

## Expected results

The filters, with your own numbers and times:

```text
INFO order 3 stored
INFO order 4 stored
WARNING order 5 waits: BOLT-M8 is out of stock
2026-12-27T04:48:21.861653055Z INFO order 4 stored
2026-12-27T04:48:22.861793467Z WARNING order 5 waits: BOLT-M8 is out of stock
```

`log-small` printed 200 lines, and only the end is left. The first and the last line of what remains, on the machine of this lesson:

```text
order 183
order 200
```

## Common errors

Setting `max-file` without `max-size` in `json-file`: a file without a limit never fills, so nothing is deleted. Changing the options and restarting the same container: they are fixed when it is created. Reading the whole log of a busy service: start with `--since` or `--tail`. Searching for the log of a container that was removed: it was deleted too.

## Safety

Do not write passwords, tokens or personal data in a log: many people and tools read it. Limiting the size also deletes evidence, so an important service needs a copy of its log in another place, a subject of [Beyond One Machine](../beyond-one-machine/README.md).

## Guided activity

A colleague started the same program with Compose. Start it, wait about six seconds and ask for the log:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --build --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml ps
docker compose --file practice/m08/useful-logs/start/compose.yaml logs
```

The service is running and the log is empty. Read `compose.yaml` and `orders.py`, find where the lines are, and read them with `docker compose exec`. What would happen to them after `docker compose down`? Then run the checker:

```bash
python practice/check.py m08/useful-logs
```

```text
Checking practice/m08/useful-logs/start/compose.yaml
problem: orders: remove the variable LOG_FILE
problem: orders: logging.driver is not json-file
problem: orders: logging.options.max-size is not 1m
problem: orders: logging.options.max-file is not 3
Result: 4 problem(s).
```

Repair the file. The key `logging` of a service has a `driver` and a block `options`, and the values of the options are texts in quotes. How much disk can the log use now? Run the checker with `--run`, start the project again and find only the warnings. Compare with the [answer](../answers/README.md#useful-logs).

## Summary

Write the log to the standard output, with a level and an identifier. Filter with `--since`, `--until` and `--tail`. Give each service a maximum size, because the default driver has none.

## Navigation

[Guide](../../../README.md) · [Previous: Exit Codes and States](../exit-codes-and-states/README.md) · [Next: Memory and CPU Limits](../resource-limits/README.md)
