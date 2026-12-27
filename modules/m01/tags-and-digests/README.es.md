# Etiquetas y digests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar por qué una etiqueta puede cambiar y fijar una imagen por su digest

## Prerrequisitos

[Capas de la imagen](../layers/README.es.md).

## Conceptos

Una etiqueta es un nombre que apunta a una imagen. Es útil para las personas, porque `3.12-slim` dice qué esperar. Pero es solo un puntero: quien publica la imagen puede hacer que la misma etiqueta apunte a otro contenido mañana. Es normal, y así recibe correcciones una imagen.

Un digest se calcula a partir del contenido: `sha256:` y 64 caracteres. Si cambia un byte, cambia el digest. Por eso, un digest significa siempre el mismo contenido, en cualquier equipo y cualquier día.

Fijar una imagen es escribir su digest, con la etiqueta para las personas: `python:3.12-slim@sha256:…`. Cuando están los dos, decide el digest.

`latest` es una etiqueta como cualquier otra. Docker la usa cuando no escribes ninguna, y no promete la versión más nueva.

## Ejemplos

Mira el digest de la imagen de esta guía y úsala por su digest:

```bash
docker image ls --digests practice-python
docker run --rm --pull never --user 10001 --cap-drop ALL python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 python --version
```

Para saber a dónde apunta hoy una etiqueta de un registry, sin descargar la imagen:

```bash
docker buildx imagetools inspect python:3.12-slim
```

## Resultados esperados

La lista, sin algunas columnas, y la versión:

```text
REPOSITORY        TAG    DIGEST
practice-python   3.12   sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Python 3.12.16
```

El último comando empieza con estas líneas. El 25 de diciembre de 2026, la etiqueta todavía apuntaba al digest de esta guía:

```text
Name:      docker.io/library/python:3.12-slim
MediaType: application/vnd.oci.image.index.v1+json
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

Cuando leas esto, puede ser otro, y esa es la idea de la lección. La palabra `index` significa que este digest abarca las versiones para varias arquitecturas.

## Errores comunes

Confiar en que dos equipos con la misma etiqueta tienen la misma imagen: compara los digests. Esperar que `docker run` actualice una etiqueta: si la imagen ya está en el equipo, la engine la usa sin preguntar al registry. Fijar una vez y olvidarlo: una imagen fijada no recibe correcciones.

## Seguridad

Un digest demuestra que el contenido es el mismo, no que sea seguro. Tómalo de una fuente en la que confías y actualízalo a propósito: consulta el nuevo digest, prueba y registra el cambio en Git. La [página de Docker sobre buenas prácticas](https://docs.docker.com/build/building/best-practices/) describe herramientas que proponen esa actualización.

## Actividad guiada

Mueve una etiqueta en tu propio equipo. `docker commit` guarda un contenedor como imagen; aquí se usa solo para tener rápido una segunda imagen, porque M02 muestra la forma correcta de construir una. Antes de los tres últimos comandos, predice: ¿qué imprime cada contenedor, y `tag-old` cambia de imagen?

```bash
docker tag practice-python:3.12 tag-demo:stable
docker create --name tag-old --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker run --name tag-change --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/version.txt', 'w').write('2')"
docker commit tag-change tag-demo:stable
docker run --name tag-new --user 10001 --cap-drop ALL tag-demo:stable python -c "import os; print(os.path.exists('/tmp/version.txt'))"
docker start --attach tag-old
docker inspect --format "{{.Config.Image}} {{.Image}}" tag-old tag-new
```

¿Cómo escribirías una referencia que siempre dé la primera imagen? Compara con la [respuesta](../answers/README.es.md#etiquetas-y-digests), que también hace la limpieza.

## Resumen

Una etiqueta es un nombre que puede moverse, y un digest identifica el contenido. Escribe los dos: la etiqueta para las personas y el digest para la máquina. Actualiza el digest como un cambio deliberado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Capas de la imagen](../layers/README.es.md) · [Siguiente: Elegir una imagen base](../choosing-base-images/README.es.md)
