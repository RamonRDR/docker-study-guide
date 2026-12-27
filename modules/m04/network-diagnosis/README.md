# Diagnosing a Connection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Follow a failed connection through name, network, port, address and process

## Prerequisites

[Reaching the Host](../reaching-the-host/README.md), with the terminal in the main folder of the repository.

## Concepts

"It does not connect" has many causes, and changing things at random can hide the first one and add another. A connection passes through five points. Check them in this order and stop at the first that fails:

| Point | Question | Where to look |
|---|---|---|
| 1. Name | Does the caller resolve it? | `gethostbyname` inside the caller |
| 2. Network | Are both in the same network? | `docker ps --all` with `{{.Networks}}` |
| 3. Port | Is it the port on which the service listens? | `docker logs` of the service |
| 4. Address | Does it listen on `0.0.0.0` or only on `127.0.0.1`? | The same log |
| 5. Process | Is it alive, and does it answer well? | State and errors in the log |

The error message already tells you where to start:

- A name that does not resolve: points 1 and 2. A stopped process also loses its name.
- "Connection refused": the name and the network work. Points 3 and 4.
- Connected, but closed or with an error: point 5.
- Timeout: nobody even refused. Suspect an IP address of another network, or a firewall.

## Examples

Before you look for a defect, learn what a healthy connection shows. Start a client and a service that works:

```bash
docker network create trace-front
docker network create trace-back
docker build --tag trace-api:1 stockyard
docker run --detach --name trace-client --network trace-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker run --detach --name trace-good --network trace-front --cap-drop ALL trace-api:1
```

Pass through the five points, always asking from the client:

```bash
docker exec trace-client python -c "import socket; print(socket.gethostbyname('trace-good'))"
docker ps --all --filter name=trace- --format "{{.Names}}: {{.State}} {{.Networks}}"
docker logs trace-good
docker exec trace-client python -c "import socket; socket.create_connection(('trace-good', 8080), 3); print('open')"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-good:8080/health', timeout=3).read().decode())"
```

## Expected results

The name gives an address, both are in `trace-front`, the log shows the address and the port, the port opens and the process answers. Your IP address can be different, and the log can also show calls of the health check:

```text
172.18.0.3
trace-good: running trace-front
trace-client: running trace-front
stockyard listening on 0.0.0.0:8080
open
{"status": "ok"}
```

## Common errors

Testing from the machine when the caller is a container: they are in different places, so test from the caller. Changing two things at the same time: you will not know which one repaired it. Stopping after the first repair: the next point can also have a defect, and a new message is progress, not a failure.

## Safety

Do not "test" by removing protections: publishing on every address, joining all the networks or running as root can make the error disappear and leave the door open. If you change something only to test, write it down and undo it.

## Guided activity

A colleague started another copy in a hurry. The client must call `http://trace-stock:8080/health`:

```bash
docker run --detach --name trace-stock --network trace-back --env STOCKYARD_HOST=127.0.0.1 --env STOCKYARD_PORT=9300 --env STOCKYARD_DB=/stock/stockyard.db --cap-drop ALL trace-api:1
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

The command has more than one defect, and you may see some of them already. Even so, follow the evidence: at each step, write the message, the point of the table, the command that proves the cause and the smallest repair. Repair one thing, repeat the call and go on until it answers. Compare with the [answer](../answers/README.md#diagnosing-a-connection).

## Summary

Follow the connection from the caller: name, network, port, address and process. Each error message rules out the points before it. Prove one cause, repair one thing and repeat the same call.

## Navigation

[Guide](../../../README.md) · [Previous: Reaching the Host](../reaching-the-host/README.md)
