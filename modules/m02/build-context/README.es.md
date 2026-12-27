# Contexto de build y .dockerignore

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Controlar qué archivos llegan al build y demostrar que un archivo privado queda fuera

## Prerrequisitos

[Tu primer Dockerfile](../first-dockerfile/README.es.md).

## Conceptos

La carpeta al final de `docker build` es el contexto del build: el conjunto de archivos que el build puede usar. `COPY` no encuentra nada fuera de él. Por eso un Dockerfile no puede copiar un archivo de la carpeta superior.

`COPY . .` copia el contexto entero. Es corto, pero también lleva el historial de Git, ajustes locales y archivos privados que nadie quería compartir.

El archivo `.dockerignore`, en la carpeta principal del contexto, lista lo que queda fuera. Dos cosas sorprenden a quien conoce `.gitignore`:

- Un nombre sin carpeta solo vale en la parte superior del contexto. Para que valga en cualquier nivel, escribe `**/` antes.
- El orden importa: decide la última línea que coincide con un archivo, y una línea que empieza con `!` deja entrar un archivo de nuevo.

## Ejemplos

La carpeta de la práctica tiene un archivo con precios de proveedores, que es privado, y un `.dockerignore` que intenta dejarlo fuera:

```text
# Keep the supplier prices out of the image.
prices.csv
```

El programa `stock.py` lista los archivos que llegaron a la imagen:

```bash
docker build --tag context-leak:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-leak:1
```

## Resultados esperados

```text
.dockerignore
Dockerfile
private/prices.csv
stock.py
```

El archivo privado está en la imagen. Está en la carpeta `private`, y la línea `prices.csv` solo coincide con un archivo en la parte superior del contexto. El build no avisó, porque para Docker no hay nada mal.

## Errores comunes

Confiar en `.dockerignore` sin mirar la imagen: lista los archivos, como hace este programa. Poner el archivo junto a un Dockerfile que no está en la parte superior del contexto: Docker lee el que está en la parte superior del contexto. Ver "not found" para un archivo que existe en tu equipo: está fuera del contexto, o `.dockerignore` lo rechazó.

## Seguridad

`.gitignore` no protege una imagen: un archivo que Git ignora, como `.env`, igual entra con `COPY . .`. Si un archivo privado llegó a una imagen que ya compartiste, eliminarlo en una versión nueva no basta. Considera conocido su contenido y cambia las contraseñas que tenía.

## Actividad guiada

Corrige `practice/m02/build-context/start/.dockerignore`. En lugar de nombrar lo que se rechaza, que es fácil de olvidar, rechaza todo y deja entrar solo lo que la imagen necesita. El verificador dice lo que espera:

```bash
python practice/check.py m02/build-context
```

```text
Checking practice/m02/build-context/start/.dockerignore
problem: missing instruction: *
problem: missing instruction: !stock.py
Result: 2 problem(s).
```

No cambies el Dockerfile. Construye la carpeta de nuevo como `context-clean:1` y demuestra que el archivo privado quedó fuera. Después, predice: ¿qué pasa si las dos líneas cambian de lugar? ¿Y si mañana aparece un nuevo archivo privado en la carpeta? Compara con la [respuesta](../answers/README.es.md#contexto-de-build-y-dockerignore).

## Resumen

El contexto es todo lo que un build puede usar, y `.dockerignore` lo limita. Una lista de lo que puede entrar es más segura que una lista de lo que no puede. La prueba está en los archivos de la imagen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primer Dockerfile](../first-dockerfile/README.es.md) · [Siguiente: Usar la caché del build](../layer-cache/README.es.md)
