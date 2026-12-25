# Lo que queda atrás

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Listar los contenedores, imágenes y volúmenes que deja una práctica y eliminar solo esos

## Prerrequisitos

[Ejecutar Stockyard](../running-stockyard/README.es.md), con el proyecto detenido y la terminal en la carpeta `stockyard`.

## Conceptos

Detener no es eliminar. Después de una práctica, pueden quedar cuatro tipos de cosas:

| Qué | Cómo listarlo | Qué se pierde al eliminarlo |
|---|---|---|
| Contenedores | `docker ps --all` | Sus logs y los archivos escritos dentro de ellos |
| Imágenes | `docker image ls` | Nada, si puedes construirlas o descargarlas otra vez |
| Volúmenes | `docker volume ls` | **Los datos**, sin vuelta atrás |
| Redes | `docker network ls` | Nada; Compose las crea otra vez |

El hábito seguro tiene tres pasos: listar, reconocer lo que es tuyo y eliminarlo por su nombre.

## Ejemplos

`docker compose down` elimina el contenedor y la red del proyecto, y conserva el volumen:

```bash
docker compose down
docker volume ls --filter name=stockyard
```

Inícialo de nuevo, y el artículo de la lección anterior sigue allí. En PowerShell, usa `Invoke-RestMethod` en lugar de `curl`:

```bash
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

Cuando ya no necesites los datos, dilo con `--volumes`. Después, elimina la imagen por su nombre:

```bash
docker compose down --volumes
docker image rm stockyard-api:0.1.0
docker volume ls --filter name=stockyard
```

## Resultados esperados

Después del primer `down`, el volumen sigue en la lista:

```text
DRIVER    VOLUME NAME
local     stockyard_data
```

La API responde con el artículo que guardaste antes:

```text
[{"sku": "BOLT-M8", "quantity": 12}]
```

Después de `down --volumes`, la última lista muestra solo el encabezado. Los datos desaparecieron.

## Errores comunes

"volume is in use": un contenedor todavía lo usa, aunque esté detenido; elimina antes ese contenedor. Escribir `--volumes` por costumbre: borra los datos del proyecto. Pensar que `docker image rm` libera el espacio de una imagen base que otra imagen todavía usa: las capas compartidas se quedan.

## Seguridad

No ejecutes `docker system prune` para limpiar una práctica. Elimina todos los contenedores detenidos, todas las redes sin uso, las imágenes sin nombre y la caché de build sin uso, de todos los proyectos del equipo. Con `--all`, también elimina todas las imágenes sin contenedor y, con `--volumes`, también los volúmenes anónimos.

## Actividad guiada

Estos comandos dejan atrás un contenedor y un volumen:

```bash
docker volume create practice-notes
docker run --name practice-left --mount type=volume,src=practice-notes,dst=/notes practice-python:3.12 python -c "open('/notes/a.txt', 'w').write('hi')"
```

Antes de ejecutar el siguiente comando, escribe qué esperas:

```bash
docker volume rm practice-notes
```

Después, lista lo que quedó y elimina el contenedor y el volumen en el orden correcto, por su nombre. ¿Cómo demuestras que no quedó nada de esta práctica? Compara con la [respuesta](../answers/README.es.md#lo-que-queda-atrás).

## Resumen

`stop` conserva todo, `down` conserva los datos, y `down --volumes` borra los datos. Lista primero, elimina por nombre y vuelve a listar para comprobar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ejecutar Stockyard](../running-stockyard/README.es.md)
