# Publishing Ports

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish a port only on the local machine and distinguish it from EXPOSE

## Prerequisites

[Volume Backup and Restore](../../m03/backup-and-restore/README.md), with Docker running, ports 8085 to 8087 free and the terminal in the main folder of the repository.

## Concepts

A container has its own network, with its own ports. A program that listens on port 8080 there does not take port 8080 of your machine, and a call to your machine does not reach it. To publish a port is to ask the engine to deliver the connections of one port of the machine to one port of the container.

The address at the start of `--publish` decides who can call:

| What you write | Who reaches the container through the machine |
|---|---|
| `--publish 127.0.0.1:8085:8080` | Only programs on this machine |
| `--publish 8085:8080` | Also other machines that reach any address of this one |
| `EXPOSE 8080` in the Dockerfile | Nobody: it publishes nothing |

`EXPOSE` is a note in the image for people and tools: "the program uses this port". It does not open the port, and a port can be published without it.

## Examples

The Dockerfile of Stockyard has `EXPOSE 8080`. Start the same image twice, without and with a published port:

```bash
docker build --tag publish-api:1 stockyard
docker run --detach --name publish-none --cap-drop ALL publish-api:1
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
docker ps --filter name=publish- --format "{{.Names}}: {{.Ports}}"
docker port publish-local
```

Call the published port. If the call fails right after the start, wait a second and repeat it, because the program is still starting. In Bash:

```bash
curl http://127.0.0.1:8085/health
```

In PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8085/health
```

## Expected results

The lists and the answer in Bash:

```text
publish-local: 127.0.0.1:8085->8080/tcp
publish-none: 8080/tcp
8080/tcp -> 127.0.0.1:8085
{"status": "ok"}
```

`8080/tcp` alone comes from `EXPOSE`. Only the line with an address and an arrow is a published port, and `docker port` lists only those.

## Common errors

Swapping the numbers: the port of the machine comes first and the port of the container comes last. Adding `EXPOSE` to "open" a port. Trying to publish a port of a container that already exists: it is fixed when the container is created, so create another one.

## Safety

Write `127.0.0.1` always, except when other machines really must call. The option `--publish-all` also uses every address of the machine. On Linux, the rules of `ufw` do not stop a published port, as the [page about firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/) explains. Engine versions before 28.0.0 also had a flaw: machines of the same local network could reach ports published on `127.0.0.1`. The [page about ports](https://docs.docker.com/engine/network/port-publishing/) has the current rule.

## Guided activity

The image `practice-python:3.12` has no `EXPOSE`. With `publish-local` still running, predict for each command: does the container start, and does a call to its port of the machine get an answer?

```bash
docker run --detach --name publish-silent --publish 127.0.0.1:8086:8000 --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker run --detach --name publish-wrong --cap-drop ALL --publish 127.0.0.1:8087:9000 publish-api:1
docker run --detach --name publish-twin --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

Run them, look with `docker ps --all --filter name=publish-` and call ports 8086 and 8087. What does each result prove? Compare with the [answer](../answers/README.md#publishing-ports), which also cleans up.

## Summary

`--publish ADDRESS:MACHINE:CONTAINER` joins a port of the machine to a port of the container. `127.0.0.1` keeps it on this machine. `EXPOSE` only documents, and the engine does not check if a program listens on the port that you publish.

## Navigation

[Guide](../../../README.md) · [Next: What localhost Means](../localhost-in-containers/README.md)
