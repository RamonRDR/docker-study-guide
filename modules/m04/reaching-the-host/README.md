# Reaching the Host

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare the ways a container can reach a service on the host and their limits on each system

## Prerequisites

[Isolating Services](../isolating-services/README.md), with Python on the machine, port 8095 free and two terminals in the main folder of the repository.

## Concepts

Sometimes the direction is the opposite: the program in the container needs a service that runs directly on your machine, such as an old database that was installed without Docker. `localhost` does not work, because it is the container itself. These are the options:

| Option | Where it works | What to know |
|---|---|---|
| The name `host.docker.internal` | Docker Desktop | Exists without any option |
| The same name, with `--add-host host.docker.internal:host-gateway` | Docker Engine on Linux | You create the name in each container |
| Move the service to a container | Every system | The best one when it is possible: same network, call by name |

`host-gateway` is replaced by the address of the machine in the default network of Docker, usually `172.17.0.1`. A service that listens only on `127.0.0.1` of a Linux machine does not answer at that address. It is the same rule as in [What localhost Means](../localhost-in-containers/README.md), in the other direction.

## Examples

In the first terminal, start a service on the machine, without Docker. It shares one folder with a fictional price, and only with this machine:

```bash
python -m http.server 8095 --bind 127.0.0.1 --directory practice/m04/reaching-the-host/shared
```

In the second terminal, try three ways to reach it from a container:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://localhost:8095/price.txt', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
```

## Expected results

On Linux with Docker Engine, all three fail. The last line of each one:

```text
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

1. `localhost` is the container, where nothing listens on 8095.
2. The name does not exist, because nobody created it.
3. The name exists and arrives at the machine, but the service listens only on `127.0.0.1`.

On Docker Desktop, the second one finds the name. This guide did not run it there, and the [documentation](https://docs.docker.com/desktop/features/networking/networking-how-tos/), read in December 2026, does not say if a service that listens only on `127.0.0.1` answers. Test with `127.0.0.1` first, because it is the safest address.

## Common errors

Writing `172.17.0.1` in the code: the address can change between machines, and on Docker Desktop it is not an address of your system. Forgetting `--add-host` in only one of several containers. Seeing a timeout on Linux with everything right: a firewall of the machine can block calls that come from the containers.

## Safety

The quick answer found in forums is to make the service listen on `0.0.0.0`. On the machine, this opens it to every network to which the machine is connected, including the one of a café. Development services often have no password. Choose the narrowest address that works, share only the folder or data needed, and stop the service at the end. This guide does not use `--network host`, which removes the network isolation of the container.

## Guided activity

On Linux, make the third call work without `0.0.0.0`. First, ask Docker for the address of the machine in the default network:

```bash
docker network inspect --format "{{range .IPAM.Config}}{{.Gateway}}{{end}}" bridge
```

Stop the service with Ctrl+C and start it again with another `--bind`. Predict if it still answers at `127.0.0.1` of the machine. On Docker Desktop, repeat the second call instead, and write down what happens. Then choose an option from the table for each case:

1. The API in a container needs a new PostgreSQL for development.
2. The team has Windows, macOS and Linux, and all need a license server installed on each machine.

Compare with the [answer](../answers/README.md#reaching-the-host).

## Summary

`localhost` never leaves the container. `host.docker.internal` names the machine: ready on Docker Desktop, created with `--add-host` on Linux. The service must also listen on an address that the container reaches, and that address should be the narrowest possible.

## Navigation

[Guide](../../../README.md) · [Previous: Isolating Services](../isolating-services/README.md) · [Next: Diagnosing a Connection](../network-diagnosis/README.md)
