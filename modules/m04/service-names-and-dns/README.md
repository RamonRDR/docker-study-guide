# Service Names and DNS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reach a service by name and diagnose a name that does not resolve

## Prerequisites

[User-Defined Networks](../user-defined-networks/README.md), with the terminal in the main folder of the repository.

## Concepts

Programs connect to addresses, not to names. DNS is the service that turns a name into an address. In a network that you create, the engine answers these questions itself, at the address `127.0.0.11` of each container. If the name is not from a container, it passes the question to the DNS of the machine.

In each network, a running container answers by its name and by its aliases. An alias, given with `--network-alias`, is a second name that says what the service does. It lets you replace `stock-v1` with `stock-v2` while the callers continue to use `stock`. In Compose, the name of the service works in the same way.

A name fails to resolve for one of four reasons:

1. It is misspelled.
2. The caller is in the default `bridge`, which has no names.
3. The two containers are in different networks.
4. The container that has the name is not running.

## Examples

Start the first version with the alias `stock`, and a client in the same network. The client asks for the address of the alias and then calls it:

```bash
docker network create names-net
docker build --tag names-api:1 stockyard
docker run --detach --name names-v1 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker run --detach --name names-client --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

Replace the version. The client is not changed or restarted:

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker rm --force names-v1
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

## Expected results

The two answers before the change, and the two after it. Your addresses can be different:

```text
172.18.0.2
{"status": "ok"}
172.18.0.4
{"status": "ok"}
```

The address changed, and the name did not. Whoever wrote the IP address in a configuration would now be calling nobody. Keep `names-v2` and `names-client`.

## Common errors

Reading "Connection refused" as a problem of name: if the connection was refused, the name was already resolved. Reading "Temporary failure in name resolution" as something that passes with time: in a network of Docker, it often means one of the four reasons. A program that keeps the first address in memory: after a replacement, it must ask again or be restarted.

## Safety

A name is not an identity. Any container of the network can receive the alias `stock`, and if two have it, calls can go to either of them. Decide who enters the network, and do not treat a name as a password.

## Guided activity

Start one more container, `names-orders`, and then run four calls that fail:

```bash
docker run --detach --name names-orders --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(open('/srv/orders.csv').read())"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stok'))"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import socket; print(socket.gethostbyname('names-orders'))"
docker exec names-client python -c "import socket; socket.create_connection(('stock', 9999), 3)"
```

One of the four is not a problem of name. Which one, and how does the message show it? For the other three, choose the reason from the list above and find a command that proves it. Compare with the [answer](../answers/README.md#service-names-and-dns).

## Summary

In your own network, a container answers by its name and its aliases while it runs. Use an alias for the function and let the address change. When a name fails, check the spelling, the networks and the state of the container, in that order.

## Navigation

[Guide](../../../README.md) · [Previous: User-Defined Networks](../user-defined-networks/README.md) · [Next: Isolating Services](../isolating-services/README.md)
