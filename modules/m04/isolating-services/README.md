# Isolating Services

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Place a database on an internal network that only the API can reach

## Prerequisites

[Service Names and DNS](../service-names-and-dns/README.md), with ports 8088 and 5433 free and the terminal in the main folder of the repository.

## Concepts

The API must be reachable, and the database must be reachable only by the API. If all the containers are in one network, any of them can try the database. The solution is to use two networks:

| Container | Front network | Back network |
|---|---|---|
| API | Yes, with a published port | Yes |
| Database | No | Yes |
| Other containers | Yes, if they need the API | No |

A container does not pass traffic from one of its networks to the other. So the API talks to both sides, but nobody crosses it to arrive at the database.

`docker network create --internal` makes the back network stricter: its members have no route to other networks or to the internet. A database that is attacked cannot send the data directly to an outside server.

## Examples

Download PostgreSQL, about 120 MB, and give it a short name:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
```

Create the networks and the two services. User 70 is `postgres` in this image, and the data stays in memory, because it is only a test:

```bash
docker network create iso-front
docker network create --internal iso-back
docker run --detach --name iso-db --network iso-back --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker build --tag iso-api:1 stockyard
docker run --detach --name iso-api --network iso-front --publish 127.0.0.1:8088:8080 --cap-drop ALL iso-api:1
docker network connect iso-back iso-api
docker exec iso-db pg_isready --host 127.0.0.1
```

Repeat the last command until it says "accepting connections". This version of Stockyard still uses SQLite; M06 connects it to PostgreSQL. Here you test only if a connection to the database opens, from the API, from another container of the front and from a new container of the back that tries to go out:

```bash
docker exec iso-api python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-back --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('198.51.100.1', 80), 3); print('open')"
```

## Expected results

Only the API opens the connection. The last line of each command:

```text
open
socket.gaierror: [Errno -2] Name or service not known
OSError: [Errno 101] Network is unreachable
```

For the front, the name `iso-db` does not exist. For the back, there is no route to the outside: `198.51.100.1` is an address reserved for documentation, and the system refuses before sending anything. Keep everything for the activity.

## Common errors

Creating the network without `--internal` and thinking that the name `back` isolates it: check with `docker network inspect`. Putting the API only in the internal network: its published port stops working. Waiting for the database to download something from the internet: in an internal network, it cannot.

## Safety

Isolation reduces who can try; it does not replace the password of the database. An API with a flaw still opens the way to it. An internal network also does not hide the services of the machine: the [reference of the command](https://docs.docker.com/reference/cli/docker/network/create/) says that its containers can reach the address of the machine in that network. Here the password is fake and is in a variable, which `docker inspect` shows. M06 uses a file.

## Guided activity

A colleague wants to open the database with a program of the machine and creates another one with a published port. When that does not work, the colleague finds a shortcut:

```bash
docker run --detach --name iso-db-two --network iso-back --publish 127.0.0.1:5433:5432 --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker port iso-db-two
docker network connect iso-front iso-db-two
docker port iso-db-two
```

Predict what each `docker port` shows and run the commands. Then list what the shortcut opened: who can now try `iso-db-two` that could not try `iso-db`? Can `iso-db-two` go out? Undo the shortcut, and propose a way to run a query without publishing a port. Compare with the [answer](../answers/README.md#isolating-services).

## Summary

Use a front network for what receives calls and an internal back network for the data. Only the API is in both. Check the isolation from the places that must fail, not only from the one that must work.

## Navigation

[Guide](../../../README.md) · [Previous: Service Names and DNS](../service-names-and-dns/README.md) · [Next: Reaching the Host](../reaching-the-host/README.md)
