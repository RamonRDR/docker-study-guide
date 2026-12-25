# Cliente, engine y registry

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir qué hacen el cliente, la engine y el registry cuando se ejecuta un comando

## Prerrequisitos

[Instalar Docker con seguridad](../installing-docker/README.es.md), con la parte Server de `docker version` visible.

## Conceptos

Tres partes trabajan juntas cuando escribes un comando:

- El **cliente** es el programa `docker`. Lee lo que escribiste, envía una petición y muestra la respuesta. No ejecuta contenedores.
- La **engine** es el servicio que recibe la petición. Guarda imágenes, contenedores, redes y volúmenes, e inicia los procesos.
- El **registry** es un servidor que guarda imágenes para descargar. Docker Hub es el predeterminado.

Con `docker run`, la engine primero busca la imagen entre las que ya tiene. Solo si falta la imagen va al registry.

## Ejemplos

Descarga la imagen que usa este módulo. La etiqueta `3.12-slim` dice la versión a las personas. El digest, después de la `@`, identifica el contenido exacto, así que todos reciben la misma imagen aunque la etiqueta cambie.

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker tag python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 practice-python:3.12
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

`docker tag` da a la imagen un nombre local corto. No se copia ni se envía nada. `--pull never` prohíbe a la engine buscar en el registry, y `--rm` elimina el contenedor cuando termina.

Sin otras opciones, esta imagen se ejecutaría como root. `--user 10001` usa un usuario normal, y `--cap-drop ALL` quita los permisos especiales que el programa no necesita. Todo contenedor de práctica de esta guía hace lo mismo, en el comando o en la imagen y el archivo Compose.

## Resultados esperados

El final de la descarga y la respuesta del contenedor:

```text
Digest: sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Status: Downloaded newer image for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

Si repites el `docker pull`, el estado cambia a "Image is up to date": la engine preguntó al registry y no volvió a descargar.

## Errores comunes

"Cannot connect to the Docker daemon": el cliente funciona, pero ninguna engine respondió. Daemon es otro nombre para un servicio en segundo plano. "No such image" con `--pull never`: el nombre está mal o la imagen no se descargó. Un error con "lookup" o "timeout" durante un pull: la engine no alcanzó el registry.

## Seguridad

Cualquier persona puede publicar imágenes en un registry público. Prefiere imágenes oficiales y usa un digest cuando el contenido no debe cambiar. Esta guía no necesita una cuenta, así que no escribas una contraseña en un comando.

## Actividad guiada

La opción `--host` dice al cliente dónde está la engine. La dirección de abajo no tiene engine, así que puedes ver el cliente solo sin detener nada. Antes de ejecutar cada comando, escribe qué partes van a participar: cliente, engine, registry.

```bash
docker --host tcp://127.0.0.1:1 --version
docker --host tcp://127.0.0.1:1 ps
docker image ls practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:9 python --version
```

¿Qué comandos fallan, y qué parte da cada error? Compara con la [respuesta](../answers/README.es.md#cliente-engine-y-registry).

## Resumen

El cliente pide, la engine hace el trabajo, y el registry solo proporciona las imágenes que faltan. Cuando algo falla, averigua primero cuál de las tres partes dio el error.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Instalar Docker con seguridad](../installing-docker/README.es.md) · [Siguiente: Tu primer contenedor](../first-container/README.es.md)
