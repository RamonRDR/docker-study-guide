# What localhost Means

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain why localhost inside a container is not the host and fix a service that listens only there

## Prerequisites

[Publishing Ports](../publishing-ports/README.md), with port 9100 free and the terminal in the main folder of the repository.

## Concepts

`localhost` and `127.0.0.1` always mean "this same machine", and for a program in a container the machine is the container. Each container has its own `127.0.0.1`. The one of your machine is another, and so is the one of every other container.

This has two consequences:

- A program that **calls** `localhost` looks for the service in its own container.
- A program that **listens** on `127.0.0.1` accepts only calls from its own container. A published port arrives by the other address, the one that the container has in the Docker network, and nobody answers there.

The usual solution is to listen on `0.0.0.0`, which means "all the addresses of this container". It does not open the service to the network: that decision stays in `--publish`.

## Examples

The folder `practice/m04/localhost-in-containers/start` has a small price service. Build it, publish its port and wait for the health check:

```bash
docker build --tag local-prices:1 practice/m04/localhost-in-containers/start
docker run --detach --name local-one --cap-drop ALL --publish 127.0.0.1:9100:9100 local-prices:1
docker exec local-one python -c "import time; time.sleep(4)"
docker ps --filter name=local-one --format "{{.Status}} {{.Ports}}"
docker logs local-one
```

Call it from inside, from the machine and from another container. In PowerShell, use `Invoke-RestMethod` instead of `curl`:

```bash
docker exec local-one python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
curl http://127.0.0.1:9100/price
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
```

## Expected results

The container is healthy, its port is published, and the log explains what comes next:

```text
Up 4 seconds (healthy) 127.0.0.1:9100->9100/tcp
prices listening on 127.0.0.1:9100
```

Only the first call has an answer. The other two fail for different reasons:

```text
BOLT-M8 0.35
curl: (56) Recv failure: Connection reset by peer
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

The call from the machine reached the container, but by an address where the service does not listen. The call from the other container never left it: there, `127.0.0.1` is itself. The text of the first error can be different on Docker Desktop.

## Common errors

Trusting `healthy`: the check runs inside, where `127.0.0.1` works. Changing the published port again and again when the log says `127.0.0.1`. Using `localhost` as the address of a database that runs in another container: use its name, the subject of the next lessons.

## Safety

The two addresses protect different things. Inside, `0.0.0.0` is normal, but the other containers of the same network can then call the service. On the machine, keep `127.0.0.1` in `--publish`. If you run the same program without a container, `0.0.0.0` does open it to your network, so leave `127.0.0.1` as the default of the code.

## Guided activity

Repair `practice/m04/localhost-in-containers/start/Dockerfile`, without touching `prices.py`:

```bash
python practice/check.py m04/localhost-in-containers
```

```text
Checking practice/m04/localhost-in-containers/start/Dockerfile
problem: missing instruction: ENV LISTEN_HOST=0.0.0.0
problem: remove this instruction: ENV LISTEN_HOST=127.0.0.1
Result: 2 problem(s).
```

Run the checker with `--run` too. It starts the container without a network, so it cannot prove the call from the machine. Prove it yourself with a new container. Then predict: which of the three calls of the example work now, and can another machine call the service? Compare with the [answer](../answers/README.md#what-localhost-means).

## Summary

`127.0.0.1` belongs to each container. A service that others must reach listens on `0.0.0.0` inside, and the address in `--publish` limits who reaches it from outside. A health check does not see this problem.

## Navigation

[Guide](../../../README.md) · [Previous: Publishing Ports](../publishing-ports/README.md) · [Next: User-Defined Networks](../user-defined-networks/README.md)
