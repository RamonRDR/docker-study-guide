# User-Defined Networks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Connect two containers through a network created for them

## Prerequisites

[What localhost Means](../localhost-in-containers/README.md), with the image `practice-python:3.12` available and the terminal in the main folder of the repository.

## Concepts

Two containers that work together need a common network. The engine already has one, called `bridge`, and every container started without `--network` enters it. It is a poor meeting place, for two reasons:

| Question | Default `bridge` | A network that you create |
|---|---|---|
| Who is in it? | Every container without `--network`, from any project | Only the ones that you put there |
| How do they find each other? | By IP address, which can change | By the name of the container |

Inside a common network, a container reaches every port on which another one listens. Nothing has to be published: `--publish` is for calls that come from outside, such as the ones of your browser.

A container can be in several networks, and it can enter or leave one while it runs. The [page about bridge networks](https://docs.docker.com/engine/network/drivers/bridge/) lists the other differences.

## Examples

Create a network and start Stockyard in it, without publishing a port:

```bash
docker network create desk-net
docker build --tag desk-api:1 stockyard
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
docker network inspect --format "{{range .Containers}}{{println .Name}}{{end}}" desk-net
```

Now make the same call from two temporary containers. The first is in `desk-net`; the second is in the default network:

```bash
docker run --rm --network desk-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

## Expected results

`docker network inspect` shows `desk-api` as the only member. Then the first call has an answer, and the second ends with an error. Its last line:

```text
desk-api
{"status": "ok"}
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
```

The address `desk-api:8080` uses the name of the container and its internal port. For the second container, that name does not exist. Keep the network and the API for the activity.

## Common errors

Writing the option after the image name: `--network` would become part of the command of the container. Calling the published port of the machine from another container of the same network: use the internal port. Copying the IP address from `docker inspect` to a configuration file: the next container can receive another one.

## Safety

Create one network for each project, so that a container of another project does not see your services. Inside the network there are no closed doors: every member can try every port of the others. Put there only what needs to talk.

## Guided activity

A helper container is already working, and it was started without `--network`. It must reach the API, but you cannot stop it:

```bash
docker run --detach --name desk-helper --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

The call fails. Repair it with one `docker network connect NETWORK CONTAINER` and repeat the call. Then answer, and test each answer:

1. In how many networks is `desk-helper` now? `docker ps` can show it with `{{.Networks}}`.
2. Does the call still work if `desk-helper` leaves `bridge`?
3. What happens if you run `docker network rm desk-net` now?

Compare with the [answer](../answers/README.md#user-defined-networks), which also cleans up.

## Summary

Create a network for the containers that work together, and start them with `--network`. They reach each other by name and internal port, without publishing. `docker network connect` and `disconnect` change a container that is already running.

## Navigation

[Guide](../../../README.md) · [Previous: What localhost Means](../localhost-in-containers/README.md) · [Next: Service Names and DNS](../service-names-and-dns/README.md)
