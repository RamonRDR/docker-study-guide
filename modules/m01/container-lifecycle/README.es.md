# Ciclo de vida del contenedor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear, iniciar, detener y eliminar un contenedor y nombrar su estado en cada paso

## Prerrequisitos

[Imagen y contenedor](../image-and-container/README.es.md).

## Conceptos

`docker run` hace dos cosas: crea un contenedor y lo inicia. Vistos uno a uno, los pasos de la vida de un contenedor son:

| Comando | Estado después | Qué existe |
|---|---|---|
| `docker create` | `created` | El nombre, los ajustes y la capa; todavía sin proceso |
| `docker start` | `running` | Lo mismo, con el proceso principal |
| `docker stop` | `exited` | El proceso terminó; los archivos, los logs y el código de salida se quedan |
| `docker rm` | Ninguno | Nada del contenedor |

Un contenedor también pasa a `exited` por sí solo cuando termina su proceso. Desde `exited`, `docker start` lo lleva otra vez a `running`, con los mismos ajustes y archivos.

`docker stop` primero pide al proceso que termine. Si sigue allí después de un tiempo, normalmente 10 segundos, la engine lo termina por la fuerza, y el código de salida es 137. Cómo responde un programa a esa petición es un tema de M02.

## Ejemplos

Sigue un contenedor por todos los estados. El programa solo duerme 60 segundos, así que ejecuta los comandos hasta `docker stop` dentro de ese tiempo:

```bash
docker create --name life --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(60)"
docker inspect --format "{{.State.Status}}" life
docker start life
docker inspect --format "{{.State.Status}}" life
docker rm life
docker stop life
docker inspect --format "{{.State.Status}} {{.State.ExitCode}}" life
docker rm life
docker inspect --format "{{.State.Status}}" life
```

## Resultados esperados

Además del ID y del nombre que repiten algunos comandos, las respuestas son, en orden:

```text
created
running
Error response from daemon: cannot remove container "life": container is running: stop the container before removing or force remove
exited 137
error: no such object: life
```

El primer `docker rm` falla porque el contenedor está en ejecución. `docker stop` tarda unos 10 segundos, porque este pequeño programa no reacciona a la petición de terminar. El último error es la prueba de que el contenedor ya no existe.

## Errores comunes

Usar `docker run` otra vez para "iniciar" un contenedor detenido: intenta crear otro y falla porque el nombre ya existe. Cambiar el comando o el puerto de un contenedor que ya existe: esos ajustes se fijan al crearlo, así que elimínalo y crea uno nuevo. Buscar el estado `stopped`: Docker lo llama `exited`.

## Seguridad

`docker rm --force` termina el proceso de inmediato y borra el contenedor en un solo paso, sin dar tiempo al programa para guardar su trabajo. Prefiere `docker stop` y después `docker rm`.

## Actividad guiada

`docker wait` retiene la terminal hasta que el contenedor termina e imprime su código de salida. Para cada comando, escribe el estado que queda y di si esperas un error. Después ejecútalos uno tras otro, sin pausa:

```bash
docker create --name cycle --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(8); print('done')"
docker start cycle
docker start cycle
docker wait cycle
docker stop cycle
docker start --attach cycle
docker logs cycle
docker rm cycle
docker start cycle
```

¿Cuántas veces muestra `docker logs` la palabra `done`, y por qué? Compara con la [respuesta](../answers/README.es.md#ciclo-de-vida-del-contenedor).

## Resumen

Crear, iniciar, detener y eliminar llevan a `created`, `running`, `exited` y nada. Un contenedor detenido puede iniciarse otra vez con los mismos ajustes; uno eliminado, no.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Imagen y contenedor](../image-and-container/README.es.md) · [Siguiente: Primer y segundo plano](../foreground-and-detached/README.es.md)
