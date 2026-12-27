# Elegir una imagen base

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar imágenes base por origen, tamaño, soporte y compatibilidad

## Prerrequisitos

[Etiquetas y digests](../tags-and-digests/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

La imagen base es la de la línea `FROM`. Todo lo que contiene pasa a formar parte de tu imagen, también sus problemas. Compara las candidatas con cuatro preguntas:

- **Origen:** ¿quién la publica? En Docker Hub, prefiere [Docker Official Images y Verified Publishers](https://docs.docker.com/docker-hub/image-library/trusted-content/), que tienen una insignia.
- **Soporte:** ¿esta versión todavía recibe correcciones? Python 3.12 recibe correcciones de seguridad hasta octubre de 2028, según el [calendario oficial](https://devguide.python.org/versions/) leído en diciembre de 2026.
- **Compatibilidad:** ¿tus bibliotecas funcionan en ella? Las bibliotecas compiladas dependen de la biblioteca C del sistema: glibc en Debian, musl en Alpine.
- **Tamaño:** ¿cuánto descargas, guardas y mantienes actualizado?

Estas son tres variantes de la imagen oficial de Python. Los tamaños son de la descarga comprimida para `linux/amd64`, el 25 de diciembre de 2026:

| Etiqueta | Descarga | Qué esperar |
|---|---|---|
| `3.12` | 413 MB | Debian con compiladores y muchas herramientas |
| `3.12-slim` | 43 MB | Debian solo con lo que Python necesita |
| `3.12-alpine` | 18 MB | Alpine con musl; algunas bibliotecas deben compilarse o no funcionan |

Esta guía usa `slim`: oficial, con soporte, lo bastante pequeña y compatible con la mayoría de los paquetes ya preparados.

## Ejemplos

Pregunta a la imagen que ya tienes sobre su sistema, su biblioteca C y tres herramientas comunes:

```bash
docker image inspect --format "{{.Os}}/{{.Architecture}}" practice-python:3.12
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import platform; print(platform.python_version(), platform.libc_ver())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import shutil; print(shutil.which('gcc'), shutil.which('git'), shutil.which('bash'))"
```

## Resultados esperados

```text
linux/amd64
3.12.16 ('glibc', '2.41')
None None /usr/bin/bash
```

La imagen usa glibc y no tiene compilador ni Git. Eso es bueno para ejecutar un programa. Tu arquitectura puede ser distinta, como `linux/arm64`.

## Errores comunes

Elegir solo por tamaño: una imagen pequeña que obliga a compilar bibliotecas puede costar más tiempo del que ahorra. Usar `latest`, que un día cambia a otra versión de Python. Instalar herramientas "por si hacen falta": cada una es algo más que descargar y mantener actualizado.

## Seguridad

Menos programas en la imagen significan menos fallos conocidos que seguir, pero pequeña no significa segura. Una imagen sin soporte es un riesgo con cualquier tamaño.

## Actividad guiada

`label.py` imprime una etiqueta de estante y usa solo la biblioteca estándar. Lee `practice/m01/choosing-base-images/start/Dockerfile`, responde las cuatro preguntas sobre su imagen base y ejecuta el verificador:

```bash
python practice/check.py m01/choosing-base-images
```

```text
Checking practice/m01/choosing-base-images/start/Dockerfile
problem: FROM without tag and digest: python:latest
problem: remove this instruction: RUN apt-get update && apt-get install --yes gcc
Result: 2 problem(s).
```

Corrige el archivo con la imagen base de esta guía y ejecuta el verificador con `--run`. Construye la imagen y espera Python 3.12 y glibc. Compara con la [respuesta](../answers/README.es.md#elegir-una-imagen-base).

## Resumen

Elige una imagen base por origen, soporte, compatibilidad y tamaño, en el contexto de tu programa. Empieza con una imagen oficial `slim`, fíjala y cámbiala solo por un motivo que puedas explicar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Etiquetas y digests](../tags-and-digests/README.es.md) · [Siguiente: Registries y límites de descarga](../registries-and-pulls/README.es.md)
