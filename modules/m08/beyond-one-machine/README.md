# Beyond One Machine

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide when Compose is enough and list what a production environment still needs

## Prerequisites

[Debugging a Broken Stack](../debugging-a-broken-stack/README.md), with the terminal in the main folder of the repository.

## Concepts

Compose manages the containers of one engine, usually on one machine. That is enough for development, for tests and for many small systems in production. Docker's own page about [Compose in production](https://docs.docker.com/compose/how-tos/production/) starts with a single server.

One machine is enough when all three answers are yes:

- Does one machine support the busiest hour, with a margin?
- Can the users accept a short interruption at each update?
- If the machine is lost, can the team create another and restore the backup in an acceptable time?

When one answer is no, you need an orchestrator: a tool that distributes containers among several machines, replaces the ones that fail and updates them little by little. Kubernetes is the best known, and cloud providers sell simpler services. They cost more machines, more knowledge and more things that can fail.

Production needs more than this guide's project has, with or without an orchestrator:

| Need | Why |
|---|---|
| HTTPS and authentication | Stockyard answers anyone who reaches its port, without encryption |
| Images from a registry, by digest | The server should run what was tested, not build it again |
| A secret manager | A file on the disk has no record of who read it |
| Backups on another machine, with a tested restore | A volume is lost with its machine |
| Metrics, central logs and alerts | Someone must know about the failure before the users do |
| Updates of the system and the images | Corrections must arrive on a known date |

## Examples

Measure the interruption of an update. The project has the API and a client that calls it five times per second, and prints a line only when the result changes. `--force-recreate` replaces the container, as a new version would:

```bash
cd practice/m08/beyond-one-machine/example
docker compose up --build --detach
docker compose up --detach --force-recreate api
docker compose logs client
```

## Expected results

Your times will be different:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
```

Compose stops the old container and then starts the new one. In between, nobody answers. This API starts very fast; a larger one can take many seconds.

## Common errors

Choosing Kubernetes because large companies use it: answer the three questions first. Calling two copies on one machine "high availability": they share the same disk and the same power cable. Building the image on the server: the build can fail there, or give a different result. Treating `restart: unless-stopped` as monitoring: it starts the service again and tells nobody.

## Safety

Do not take the project of this guide to the internet by changing `127.0.0.1` to `0.0.0.0`: it has no authentication and no HTTPS. In production, only a prepared entry point receives public traffic, and nobody reaches the engine or the database from outside.

## Guided activity

`--scale` creates a second copy of the API, and the client finds both by the same name. Predict whether the client notices each event: the stop of one copy, and an update of both. Wait about five seconds after each command that starts something:

```bash
docker compose up --detach --no-recreate --scale api=2
docker stop beyond-api-2
docker compose logs client
docker compose up --detach --no-recreate --scale api=2
docker compose up --detach --force-recreate --scale api=2 api
docker compose logs client
```

Then decide for each case if Compose on one machine is enough, and name the first thing from the table that is missing:

1. An inventory for one shop, used from 9:00 to 18:00. The backup is on the same disk.
2. An API for payments in several countries, at every hour. A stop of one minute costs money.
3. An internal report that runs every night. Last week it failed for five days, and nobody noticed.

Compare with the [answer](../answers/README.md#beyond-one-machine), which also cleans up.

## Summary

Compose on one machine is a good choice when the load fits, short interruptions are acceptable and the restore is tested. An orchestrator solves the loss of a machine and updates without interruption, at a price. HTTPS, secrets, backups, metrics and updates are needed in both cases.

## Navigation

[Guide](../../../README.md) · [Previous: Debugging a Broken Stack](../debugging-a-broken-stack/README.md)
