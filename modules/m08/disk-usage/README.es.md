# Uso de disco y limpieza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descubrir qué ocupa el disco y eliminarlo sin borrar datos que aún se necesitan

## Prerrequisitos

[Políticas de reinicio](../restart-policies/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

[Lo que queda atrás](../../m00/daily-cleanup/README.es.md) eliminó cosas por su nombre. Después de meses de trabajo, hay demasiados nombres. Primero descubre qué ocupa el disco y después elige la eliminación más pequeña que lo resuelva.

`docker system df` divide el disco en imágenes, contenedores, volúmenes y caché de build. La columna `RECLAIMABLE` significa "ningún contenedor lo usa". No significa "no hace falta": los datos de un proyecto detenido con `down` también están ahí.

Cada comando `prune` elimina todo lo de un tipo que no está en uso, en todos los proyectos del equipo:

| Comando | Elimina | Qué se pierde |
|---|---|---|
| `docker builder prune` | Caché de build que ninguna imagen usa; con `--all`, toda la caché sin uso | Tiempo en el próximo build |
| `docker image prune` | Imágenes sin nombre; con `--all`, todas las imágenes sin contenedor | Tiempo para construir o descargar |
| `docker container prune` | Todos los contenedores detenidos | Logs, códigos de salida y archivos dentro de ellos |
| `docker volume prune` | Volúmenes sin uso y sin nombre; con `--all`, también los que tienen nombre | **Datos**, sin vuelta atrás |
| `docker network prune` | Redes sin contenedor | Nada; Compose las crea otra vez |
| `docker system prune` | Contenedores detenidos, redes, imágenes sin nombre y caché de build | Lo mismo que en las filas anteriores; volúmenes solo con `--volumes`, y solo los que no tienen nombre |

`--filter` limita un prune. Una label es un nombre con un valor que pones en un objeto al crearlo, así que un filtro por label alcanza solo lo que marcaste. Esta guía usa prune solo de esta forma.

## Ejemplos

Crea una imagen, dos contenedores y dos volúmenes, todos con la label `disk.lesson=m08`. El Dockerfile de la imagen tiene la línea `LABEL disk.lesson=m08`:

```bash
docker build --tag disk-catalog:1 practice/m08/disk-usage/example
docker volume create --label disk.lesson=m08 disk-scratch
docker volume create --label disk.lesson=m08 --label disk.keep=yes disk-orders
docker run --name disk-catalog --label disk.lesson=m08 --cap-drop ALL disk-catalog:1
docker run --name disk-export --label disk.lesson=m08 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/export.csv', 'wb').write(bytes(20_000_000))"
```

Mira el conjunto y después los objetos de esta lección. `--size` muestra lo que cada contenedor escribió en su propia capa:

```bash
docker system df
docker ps --all --size --filter label=disk.lesson=m08 --format "{{.Names}}: {{.Size}}"
docker image ls --filter label=disk.lesson=m08
docker volume ls --filter label=disk.lesson=m08
```

## Resultados esperados

La primera tabla cuenta todo lo que hay en el equipo, así que la tuya es distinta:

```text
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          23        2         1.403GB   1.101GB (78%)
Containers      3         0         20.02MB   20.02MB (100%)
Local Volumes   2         0         0B        0B
Build Cache     237       0         530.6MB   293.8MB
```

Los objetos de esta lección, sin algunas columnas:

```text
disk-export: 20MB (virtual 154MB)
disk-catalog: 4.1kB (virtual 164MB)

IMAGE            DISK USAGE   CONTENT SIZE
disk-catalog:1        238MB         73.4MB

DRIVER    VOLUME NAME
local     disk-orders
local     disk-scratch
```

`disk-export` guarda 20 MB en su capa, aunque se detuvo. El tamaño entre paréntesis incluye la imagen, que es compartida.

## Errores comunes

Sumar los tamaños de las imágenes: las capas compartidas contarían muchas veces; el total de `docker system df` las cuenta una vez. Eliminar una imagen y ver que vuelve poco espacio: sus capas pueden ser de otra imagen o quedar en la caché de build. Mirar solo las imágenes cuando el disco está lleno: los logs sin límite no aparecen en `docker system df`.

## Seguridad

Un prune no se puede deshacer. Antes de cada uno, ejecuta el comando de lista con el mismo filtro y lee todos los nombres. Si olvidas el filtro, el comando alcanza también los demás proyectos. Sin `--force`, Docker muestra un aviso y espera tu respuesta; léelo. Los volúmenes van al final, uno por uno, después de una copia de seguridad.

## Actividad guiada

`disk-orders` tiene datos que la tienda necesita, y el resto se puede ir. Copia los comandos exactamente, con sus filtros, y responde `y` a cada pregunta. Antes de cada uno, escribe qué objetos elimina:

```bash
docker image prune --all --filter label=disk.lesson=m08
docker container prune --filter label=disk.lesson=m08
docker image prune --all --filter label=disk.lesson=m08
docker volume prune --filter label=disk.lesson=m08
```

Dos de ellos no eliminan nada. ¿Cuáles, y por qué? El próximo comando eliminaría los dos volúmenes, así que no lo ejecutes: `docker volume prune --all --filter label=disk.lesson=m08`. Escribe un filtro que conserve `disk-orders`, usando su segunda label. Compara con la [respuesta](../answers/README.es.md#uso-de-disco-y-limpieza).

## Resumen

Mide con `docker system df` y recuerda que recuperable no es lo mismo que inútil. Empieza por la caché de build y las imágenes, que puedes crear otra vez, y deja los volúmenes para el final. Lista con un filtro, lee los nombres y solo entonces haz el prune con el mismo filtro.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Políticas de reinicio](../restart-policies/README.es.md) · [Siguiente: Diagnosticar un conjunto roto](../debugging-a-broken-stack/README.es.md)
