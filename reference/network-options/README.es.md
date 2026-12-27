# Opciones de red

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos y opciones que conectan contenedores entre sí, con el equipo y con otras redes.

## `docker network create`

Crea una red. Los contenedores dentro de ella se encuentran por su nombre, algo que la red predeterminada no ofrece.

**Sintaxis**

```text
docker network create [OPTIONS] NETWORK
```

**Ejemplo**

```bash
docker network create desk-net
```

**Nota:** La red permanece hasta que la elimines con `docker network rm`, y eso falla mientras haya un contenedor conectado.

**Lección:** [Redes propias](../../modules/m04/user-defined-networks/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network create --internal`

Crea una red sin ruta hacia otras redes ni hacia internet. Sirve bien para una base de datos.

**Sintaxis**

```text
docker network create --internal NETWORK
```

**Ejemplo**

```bash
docker network create --internal iso-back
```

**Nota:** Un puerto publicado por un contenedor que está solo en esta red no funciona. Los contenedores todavía pueden llegar a la dirección del equipo en esa red.

**Lección:** [Aislar servicios](../../modules/m04/isolating-services/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/network/create/)

## `docker network connect`

Agrega un contenedor existente a una red más, sin reiniciarlo.

**Sintaxis**

```text
docker network connect [OPTIONS] NETWORK CONTAINER
```

**Ejemplo**

```bash
docker network connect iso-back iso-api
```

**Nota:** La red va primero y el contenedor después. El contenedor también sigue en sus redes anteriores; `docker network disconnect` lo saca de una.

**Lección:** [Aislar servicios](../../modules/m04/isolating-services/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/network/connect/)

## `docker run --network`

Inicia el contenedor en una red que creaste, en vez de la predeterminada.

**Sintaxis**

```text
docker run --network NETWORK IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
```

**Nota:** La red ya debe existir. Dos contenedores se comunican por su nombre solo si comparten una red, y usan el puerto del contenedor, no uno publicado.

**Lección:** [Redes propias](../../modules/m04/user-defined-networks/README.es.md) · [Documentación](https://docs.docker.com/engine/network/)

## `docker run --network-alias`

Da al contenedor un segundo nombre en la red, que dice lo que hace. Quienes lo llaman no notan cuando reemplazas el contenedor.

**Sintaxis**

```text
docker run --network NETWORK --network-alias ALIAS IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
```

**Nota:** Dos contenedores pueden tener el mismo alias, y entonces las llamadas van a cualquiera de ellos. Elimina el anterior cuando termines el reemplazo.

**Lección:** [Nombres de servicio y DNS](../../modules/m04/service-names-and-dns/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --publish`

Entrega las conexiones de un puerto del equipo a un puerto del contenedor.

**Sintaxis**

```text
docker run --publish 127.0.0.1:MACHINE_PORT:CONTAINER_PORT IMAGE
```

**Ejemplo**

```bash
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

**Nota:** Sin `127.0.0.1`, otros equipos pueden llegar al puerto, y en Linux puede saltarse las reglas de `ufw`. El puerto queda fijo cuando se crea el contenedor.

**Lección:** [Publicar puertos](../../modules/m04/publishing-ports/README.es.md) · [Documentación](https://docs.docker.com/engine/network/port-publishing/)

## `docker run --add-host`

Agrega un nombre y su dirección a un contenedor. Con `host-gateway`, el nombre apunta al equipo.

**Sintaxis**

```text
docker run --add-host NAME:ADDRESS IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('host.docker.internal'))"
```

**Nota:** El nombre solo no basta: un servicio que escucha únicamente en `127.0.0.1` de un equipo Linux no responde. Docker Desktop tiene ese nombre sin la opción.

**Lección:** [Acceder al equipo](../../modules/m04/reaching-the-host/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Opciones de volúmenes y mounts](../volume-and-mount-options/README.es.md) · [Siguiente: Comandos de Compose](../compose-commands/README.es.md)
