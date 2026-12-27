# Un entorno reproducible

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar todo el proyecto desde un clon limpio con un comando y comprobarlo

## Prerrequisitos

[Probar con una base de datos real](../testing-with-containers/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Una persona nueva en el equipo clona el repositorio. ¿Cuántos pasos separan el clon de una API que responde? Cada paso manual es una oportunidad de olvidar uno. Un entorno reproducible tiene un comando, y los archivos deciden el resto:

| Qué debe ser igual o estar listo | Quién lo garantiza |
|---|---|
| Python y PostgreSQL | Los digests de las imágenes |
| Los paquetes | El lock con hashes |
| El esquema y los primeros datos | Las migraciones |
| El orden | Las comprobaciones de salud y `depends_on` |
| La contraseña | `start.py`, que crea una en cada equipo |

La contraseña es distinta en cada equipo a propósito. Reproducible significa que todos llegan al mismo comportamiento, no que todos comparten el mismo secreto o los mismos datos.

[start.py](../../../stockyard-postgresql/start.py) es corto: crea el archivo de contraseña si no existe y llama a `docker compose up` con `--build` y `--wait`. Usa solo la biblioteca estándar, así que el equipo necesita Docker y Python, y nada más.

## Ejemplos

Lleva el proyecto de vuelta al estado de un clon limpio: sin contenedores, sin datos y sin contraseña. Después usa el comando único, y úsalo otra vez:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Sin las líneas de Compose, que muestran cada contenedor hasta quedar `Healthy` o `Exited`:

```text
password file: created
password file: already there
{"status":"ok"}
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

El segundo inicio no crea nada nuevo y no toca los datos. El primer build necesita internet para las imágenes y los paquetes, y tarda más.

## Errores comunes

Probar solo en el equipo que ya funciona: volúmenes, imágenes y archivos antiguos esconden lo que falta. "port is already allocated": Stockyard 0.1.0 u otro programa usa el 8080; detenlo o define `STOCKYARD_PORT`. Escribir una larga lista de pasos en el README, en vez de ponerlos en el comando.

## Seguridad

Un comando también ejecuta todo lo que el repositorio dice. Antes de iniciar un proyecto que no conoces, lee su script y su archivo Compose: busca bind mounts fuera de la carpeta, puertos publicados y permisos extra.

## Actividad guiada

Una persona del equipo borró la carpeta del proyecto y la clonó de nuevo en el mismo equipo. Git no trajo el archivo de contraseña, porque está ignorado. Simúlalo y predice cómo termina `start.py`:

```bash
docker compose --file stockyard-postgresql/compose.yaml down
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
docker compose --file stockyard-postgresql/compose.yaml ps --all
docker compose --file stockyard-postgresql/compose.yaml logs --tail 1 migrate
```

Descubre qué sobrevivió al borrado de la carpeta y explica por qué la API no está en ejecución. ¿Cómo lo resolverías si los datos son ficticios? ¿Y si los datos importan? Compara con la [respuesta](../answers/README.es.md#un-entorno-reproducible), que también hace la limpieza del módulo.

## Resumen

Un entorno es reproducible cuando un clon limpio y un comando dan una API que funciona. Digests, un lock, migraciones, disponibilidad y una contraseña generada hacen el trabajo. Para demostrarlo, empieza desde cero, y recuerda que los volúmenes viven fuera de la carpeta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar con una base de datos real](../testing-with-containers/README.es.md)
