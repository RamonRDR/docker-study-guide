# Registries y límites de descarga

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer la referencia de una imagen y explicar los límites de descarga y el riesgo de imágenes desconocidas

## Prerrequisitos

[Elegir una imagen base](../choosing-base-images/README.es.md).

## Conceptos

El nombre de una imagen también dice de dónde viene. Una referencia completa tiene estas partes:

| Parte | En `docker.io/library/python:3.12-slim` | Si no la escribes |
|---|---|---|
| Registry | `docker.io`, Docker Hub | `docker.io` |
| Namespace, el dueño | `library`, las imágenes oficiales | `library`, en Docker Hub |
| Repositorio | `python` | Es obligatorio |
| Etiqueta o digest | `3.12-slim` | `latest` |

¿Cómo sabe Docker si la primera parte es un registry o un dueño? Es un registry cuando tiene un punto o dos puntos, o cuando es `localhost`.

Un pull trae una imagen, y un push envía una al registry que está en su nombre. Un push necesita una cuenta y puede hacer públicos tus archivos, así que esta guía solo lo explica y nunca lo ejecuta.

Docker Hub limita los pulls. En diciembre de 2026, acepta 100 pulls cada 6 horas por dirección IPv4 sin cuenta, 200 con una cuenta personal gratuita, y no aplica este límite a los planes de pago. Todas las personas de una oficina pueden compartir una sola dirección. Preguntar solo si una imagen cambió no cuenta. Lee los [límites actuales](https://docs.docker.com/docker-hub/usage/pulls/).

## Ejemplos

Pide otra vez la imagen que ya tienes y busca la misma imagen local por su nombre completo:

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker image inspect --format "{{.Id}}" practice-python:3.12
docker image inspect --format "{{.Id}}" docker.io/library/practice-python:3.12
```

## Resultados esperados

El pull termina con estas dos líneas, y no se descarga nada:

```text
Status: Image is up to date for python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

Los otros dos comandos imprimen el mismo ID. `practice-python:3.12` es solo la forma corta del nombre completo, aunque esta imagen nunca estuvo en Docker Hub con ese nombre.

## Errores comunes

"toomanyrequests" o "429 Too Many Requests": llegaste al límite; espera o inicia sesión con una cuenta tuya. "pull access denied ... repository does not exist": el nombre está mal, o el repositorio es privado. Olvidar el registry en el nombre de una imagen de la empresa: Docker la busca en Docker Hub, donde otra persona puede ser dueña de ese nombre.

## Seguridad

Cualquier persona puede publicar una imagen con un nombre parecido al de una famosa. Ejecutarla es ejecutar el programa de alguien desconocido. Antes de un pull, comprueba el dueño letra por letra, la insignia, la fecha de la última actualización y el enlace al código fuente. Un número alto de descargas no es una prueba.

## Actividad guiada

Sin ejecutar nada, escribe el registry, el namespace, el repositorio y la etiqueta de cada referencia, y di cuál comprobarías primero:

1. `postgres:17-alpine`
2. `pyth0n/python:3.12-slim`
3. `registry.example.com/stockyard/labels:1.0`
4. `localhost:5000/labels`

Después da a la imagen local dos nombres nuevos, lo que no envía nada, y predice cuál de los dos últimos comandos falla:

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
docker tag practice-python:3.12 localhost:5000/labels
docker run --rm --pull never --user 10001 --cap-drop ALL localhost:5000/labels python --version
docker run --rm --pull never --user 10001 --cap-drop ALL stockyard/labels python --version
```

Compara con la [respuesta](../answers/README.es.md#registries-y-límites-de-descarga), que también elimina los dos nombres.

## Resumen

Una referencia dice el registry, el dueño, el repositorio y la versión, y Docker completa lo que falta. Los pulls son limitados, así que reutiliza lo que ya tienes. Una imagen desconocida es un programa desconocido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elegir una imagen base](../choosing-base-images/README.es.md)
