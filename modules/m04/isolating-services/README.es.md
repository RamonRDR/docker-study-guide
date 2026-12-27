# Aislar servicios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Colocar una base de datos en una red interna a la que solo llega la API

## Prerrequisitos

[Nombres de servicio y DNS](../service-names-and-dns/README.es.md), con los puertos 8088 y 5433 libres y la terminal en la carpeta principal del repositorio.

## Conceptos

La API debe ser accesible, y la base de datos debe ser accesible solo para la API. Si todos los contenedores están en una sola red, cualquiera de ellos puede intentar llegar a la base de datos. La solución es usar dos redes:

| Contenedor | Red frontal | Red trasera |
|---|---|---|
| API | Sí, con un puerto publicado | Sí |
| Base de datos | No | Sí |
| Otros contenedores | Sí, si necesitan la API | No |

Un contenedor no pasa el tráfico de una de sus redes a la otra. Así, la API habla con los dos lados, pero nadie la atraviesa para llegar a la base de datos.

`docker network create --internal` hace más estricta la red trasera: sus miembros no tienen ruta a otras redes ni a internet. Una base de datos atacada no puede enviar los datos directamente a un servidor externo.

## Ejemplos

Descarga PostgreSQL, unos 120 MB, y dale un nombre corto:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
```

Crea las redes y los dos servicios. El usuario 70 es `postgres` en esta imagen, y los datos quedan en memoria, porque es solo una prueba:

```bash
docker network create iso-front
docker network create --internal iso-back
docker run --detach --name iso-db --network iso-back --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker build --tag iso-api:1 stockyard
docker run --detach --name iso-api --network iso-front --publish 127.0.0.1:8088:8080 --cap-drop ALL iso-api:1
docker network connect iso-back iso-api
docker exec iso-db pg_isready --host 127.0.0.1
```

Repite el último comando hasta que diga "accepting connections". Esta versión de Stockyard todavía usa SQLite; M06 la conecta a PostgreSQL. Aquí pruebas solo si se abre una conexión con la base de datos: desde la API, desde otro contenedor de la red frontal y desde un contenedor nuevo de la red trasera que intenta salir:

```bash
docker exec iso-api python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-back --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('198.51.100.1', 80), 3); print('open')"
```

## Resultados esperados

Solo la API abre la conexión. La última línea de cada comando:

```text
open
socket.gaierror: [Errno -2] Name or service not known
OSError: [Errno 101] Network is unreachable
```

Para la red frontal, el nombre `iso-db` no existe. Para la trasera, no hay ruta hacia fuera: `198.51.100.1` es una dirección reservada para documentación, y el sistema la rechaza antes de enviar nada. Conserva todo para la actividad.

## Errores comunes

Crear la red sin `--internal` y pensar que el nombre `back` la aísla: compruébalo con `docker network inspect`. Poner la API solo en la red interna: su puerto publicado deja de funcionar. Esperar que la base de datos descargue algo de internet: en una red interna, no puede.

## Seguridad

El aislamiento reduce quién puede intentar; no reemplaza la contraseña de la base de datos. Una API con un fallo todavía abre el camino hasta ella. Una red interna tampoco oculta los servicios del equipo: la [referencia del comando](https://docs.docker.com/reference/cli/docker/network/create/) dice que sus contenedores pueden llegar a la dirección del equipo en esa red. Aquí la contraseña es falsa y está en una variable, que `docker inspect` muestra. M06 usa un archivo.

## Actividad guiada

Una compañera quiere abrir la base de datos con un programa de su equipo y crea otra con un puerto publicado. Como eso no funciona, encuentra un atajo:

```bash
docker run --detach --name iso-db-two --network iso-back --publish 127.0.0.1:5433:5432 --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker port iso-db-two
docker network connect iso-front iso-db-two
docker port iso-db-two
```

Predice qué muestra cada `docker port` y ejecuta los comandos. Después enumera lo que abrió el atajo: ¿quién puede ahora intentar llegar a `iso-db-two` y no podía con `iso-db`? ¿Puede salir `iso-db-two`? Deshaz el atajo y propón una forma de ejecutar una consulta sin publicar un puerto. Compara con la [respuesta](../answers/README.es.md#aislar-servicios).

## Resumen

Usa una red frontal para lo que recibe llamadas y una red trasera interna para los datos. Solo la API está en las dos. Comprueba el aislamiento desde los lugares que deben fallar, no solo desde el que debe funcionar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Nombres de servicio y DNS](../service-names-and-dns/README.es.md) · [Siguiente: Acceder al equipo](../reaching-the-host/README.es.md)
