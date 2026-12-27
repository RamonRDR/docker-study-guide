# Opciones de build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opciones de `docker build`, y el archivo que controla lo que recibe el build.

## `docker build --tag`

Da un nombre y una etiqueta a la nueva imagen.

**Sintaxis**

```text
docker build --tag NAME[:TAG] CONTEXT
```

**Ejemplo**

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
```

**Nota:** Un segundo build con la misma etiqueta pasa el nombre a la nueva imagen, y la anterior puede quedar sin nombre. Sin la opción, solo tienes un ID.

**Lección:** [Tu primer Dockerfile](../../modules/m02/first-dockerfile/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --file`

Elige un Dockerfile con otro nombre o en otra carpeta. El contexto sigue siendo la carpeta del final.

**Sintaxis**

```text
docker build --file DOCKERFILE CONTEXT
```

**Ejemplo**

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/answer/Dockerfile stockyard-postgresql
```

**Nota:** La ruta de `--file` parte de tu carpeta actual, no del contexto. Las rutas de `COPY` parten del contexto, no de la carpeta del Dockerfile.

**Lección:** [Una imagen para FastAPI](../../modules/m06/fastapi-image/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --build-arg`

Da un valor a un `ARG` del Dockerfile en este build.

**Sintaxis**

```text
docker build --build-arg NAME=VALUE CONTEXT
```

**Ejemplo**

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
```

**Nota:** El Dockerfile debe declarar el `ARG` en la etapa que lo usa. El valor puede quedar en el historial, así que no pases un token de esta forma.

**Lección:** [Tiempo de build y de ejecución](../../modules/m03/build-args-and-runtime/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --secret`

Pone un secreto a disposición de las instrucciones `RUN` que lo piden, sin guardarlo en la imagen.

**Sintaxis**

```text
docker build --secret id=ID,src=FILE CONTEXT
```

**Ejemplo**

```bash
docker build --secret id=feed_token,src=feed_token.txt --tag supplier-prices:1 .
```

**Nota:** Mantén el archivo fuera de Git y del contexto, con `.gitignore` y `.dockerignore`. Un `COPY . .` lo pondría en la imagen de todos modos.

**Lección:** [Secretos durante el build](../../modules/m07/build-secrets/README.es.md) · [Documentación](https://docs.docker.com/build/building/secrets/)

## `docker build --no-cache`

Ejecuta todos los pasos de nuevo, sin reutilizar resultados anteriores. Úsalo de vez en cuando para recibir paquetes del sistema más nuevos.

**Sintaxis**

```text
docker build --no-cache CONTEXT
```

**Ejemplo**

```bash
docker build --no-cache --tag cache-start:1 practice/m02/layer-cache/start
```

**Nota:** Hace lento cada build. Si la necesitas todos los días, el orden de las instrucciones probablemente está mal. No busca una imagen base más nueva; eso lo hace `--pull`.

**Lección:** [Usar la caché del build](../../modules/m02/layer-cache/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --pull`

Pide al registry la imagen base actual, aunque exista una copia local.

**Sintaxis**

```text
docker build --pull CONTEXT
```

**Ejemplo**

```bash
docker build --pull --tag cache-start:1 practice/m02/layer-cache/start
```

**Nota:** Con un digest en `FROM`, la base no cambia: actualiza el digest. El build falla si el registry no responde.

**Lección:** [Usar la caché del build](../../modules/m02/layer-cache/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --progress plain`

Muestra cada paso y su salida como texto simple. Úsalo para ver qué pasos vinieron de la caché y qué mostró un comando.

**Sintaxis**

```text
docker build --progress auto|plain|quiet|tty CONTEXT
```

**Ejemplo**

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

**Nota:** Un paso marcado como `CACHED` no se ejecutó, así que su salida anterior no aparece de nuevo.

**Lección:** [Usar la caché del build](../../modules/m02/layer-cache/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `.dockerignore`

Lista los archivos del contexto que el build no debe recibir. Está en la carpeta principal del contexto.

**Sintaxis**

```text
PATTERN
**/PATTERN
!EXCEPTION
```

**Ejemplo**

```text
.git
.env
**/prices.csv
```

**Nota:** Un nombre sin `**/` solo vale en el nivel superior del contexto, a diferencia de `.gitignore`. La última línea que coincide con un archivo decide.

**Lección:** [Contexto de build y .dockerignore](../../modules/m02/build-context/README.es.md) · [Documentación](https://docs.docker.com/build/concepts/context/#dockerignore-files)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Instrucciones del Dockerfile](../dockerfile-instructions/README.es.md) · [Siguiente: Opciones de volúmenes y mounts](../volume-and-mount-options/README.es.md)
