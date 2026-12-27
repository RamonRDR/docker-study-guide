# Network Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands and options that connect containers to each other, to the machine and to other networks.

## `docker network create`

Creates a network. Containers in it find each other by name, which the default network does not offer.

**Syntax**

```text
docker network create [OPTIONS] NETWORK
```

**Example**

```bash
docker network create desk-net
```

**Note:** The network stays until you remove it with `docker network rm`, and that fails while a container is connected.

**Lesson:** [User-Defined Networks](../../modules/m04/user-defined-networks/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network create --internal`

Creates a network without a route to other networks or to the internet. It suits a database.

**Syntax**

```text
docker network create --internal NETWORK
```

**Example**

```bash
docker network create --internal iso-back
```

**Note:** A port published by a container that is only in this network does not work. The containers can still reach the address of the machine in that network.

**Lesson:** [Isolating Services](../../modules/m04/isolating-services/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network connect`

Adds an existing container to one more network, without a restart.

**Syntax**

```text
docker network connect [OPTIONS] NETWORK CONTAINER
```

**Example**

```bash
docker network connect iso-back iso-api
```

**Note:** The network comes first and the container second. The container also stays in its earlier networks; `docker network disconnect` takes it out of one.

**Lesson:** [Isolating Services](../../modules/m04/isolating-services/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/network/connect/)

## `docker run --network`

Starts the container in a network that you created, instead of the default one.

**Syntax**

```text
docker run --network NETWORK IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
```

**Note:** The network must already exist. Two containers talk by name only if they share a network, and they use the port of the container, not a published one.

**Lesson:** [User-Defined Networks](../../modules/m04/user-defined-networks/README.md) · [Documentation](https://docs.docker.com/engine/network/)

## `docker run --network-alias`

Gives the container a second name in the network that says what it does. The callers do not notice when you replace the container.

**Syntax**

```text
docker run --network NETWORK --network-alias ALIAS IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
```

**Note:** Two containers can have the same alias, and then calls go to either of them. Remove the old one when you finish the replacement.

**Lesson:** [Service Names and DNS](../../modules/m04/service-names-and-dns/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --publish`

Delivers the connections of one port of the machine to one port of the container.

**Syntax**

```text
docker run --publish 127.0.0.1:MACHINE_PORT:CONTAINER_PORT IMAGE
```

**Example**

```bash
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

**Note:** Without `127.0.0.1`, other machines can reach the port, and on Linux it can bypass rules of `ufw`. The port is fixed when the container is created.

**Lesson:** [Publishing Ports](../../modules/m04/publishing-ports/README.md) · [Documentation](https://docs.docker.com/engine/network/port-publishing/)

## `docker run --add-host`

Adds a name and its address to one container. With `host-gateway`, the name points to the machine.

**Syntax**

```text
docker run --add-host NAME:ADDRESS IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('host.docker.internal'))"
```

**Note:** The name alone is not enough: a service that listens only on `127.0.0.1` of a Linux machine does not answer. Docker Desktop has this name without the option.

**Lesson:** [Reaching the Host](../../modules/m04/reaching-the-host/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Volume and Mount Options](../volume-and-mount-options/README.md) · [Next: Compose Commands](../compose-commands/README.md)
