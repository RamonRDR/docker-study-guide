# Instrucciones del Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Instrucciones de un Dockerfile, en el orden en que suelen aparecer. `HEALTHCHECK` está en Salud y reinicio.

## `FROM`

Elige la imagen de la que parte el build. Cada etapa de un Dockerfile empieza con ella.

**Sintaxis**

```text
FROM IMAGE[:TAG][@DIGEST]
```

**Ejemplo**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Nota:** Solo con una etiqueta, dos builds pueden partir de contenidos diferentes. Con un digest, las correcciones llegan solo cuando lo cambias.

**Lección:** [Tu primer Dockerfile](../../modules/m02/first-dockerfile/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#from)

## `FROM ... AS`

Da un nombre a una etapa del build, para que una etapa posterior copie archivos de ella. Las herramientas de build quedan fuera de la imagen final.

**Sintaxis**

```text
FROM IMAGE AS STAGE
```

**Ejemplo**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
```

**Nota:** La imagen final sale de la última etapa. `USER`, `ENV` y `WORKDIR` de una etapa no pasan a otra que parte de una imagen diferente.

**Lección:** [Builds en varias etapas](../../modules/m07/multi-stage-builds/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#from)

## `WORKDIR`

Define la carpeta de las siguientes instrucciones y del contenedor, y la crea si hace falta.

**Sintaxis**

```text
WORKDIR PATH
```

**Ejemplo**

```dockerfile
WORKDIR /srv
```

**Nota:** `RUN cd /srv` no la reemplaza, porque el cambio de carpeta termina con esa instrucción. La carpeta nueva pertenece a root, así que un usuario normal no puede escribir en ella.

**Lección:** [Tu primer Dockerfile](../../modules/m02/first-dockerfile/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#workdir)

## `COPY`

Copia archivos del contexto de build a la imagen.

**Sintaxis**

```text
COPY SOURCE... TARGET
```

**Ejemplo**

```dockerfile
COPY app ./app
```

**Nota:** No encuentra nada fuera del contexto. `COPY . .` también lleva archivos privados que `.dockerignore` no rechaza.

**Lección:** [Contexto de build y .dockerignore](../../modules/m02/build-context/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#copy)

## `COPY --from`

Copia archivos de otra etapa, en vez del contexto de build. Lleva solo el resultado a la imagen final.

**Sintaxis**

```text
COPY --from=STAGE SOURCE... TARGET
```

**Ejemplo**

```dockerfile
COPY --from=build /srv/locale ./locale
```

**Nota:** El origen es una ruta dentro de la otra etapa, no en tu equipo. Si ninguna etapa tiene ese nombre, Docker busca una imagen con él, así que un error al escribirlo puede convertirse en un error de descarga.

**Lección:** [Builds en varias etapas](../../modules/m07/multi-stage-builds/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#copy---from)

## `COPY --chown`

Copia archivos y define su dueño. Úsalo solo para archivos que el programa debe cambiar.

**Sintaxis**

```text
COPY --chown=USER:GROUP SOURCE... TARGET
```

**Ejemplo**

```dockerfile
COPY --chown=10001:10001 board.py .
```

**Nota:** Sin ella, los archivos pertenecen a root, incluso después de `USER`. Para el código esto es bueno: el programa puede leerlo y no puede cambiarlo.

**Lección:** [Reconstruir durante el desarrollo](../../modules/m05/rebuild-and-watch/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#copy---chown)

## `RUN`

Ejecuta un comando durante el build y guarda en una capa los archivos que cambiaron.

**Sintaxis**

```text
RUN COMMAND
RUN ["PROGRAM", "ARG"]
```

**Ejemplo**

```dockerfile
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

**Nota:** La caché mira el texto del comando, no lo que descarga. Crea y borra los archivos temporales en el mismo `RUN`, o se quedan en una capa.

**Lección:** [Usar la caché del build](../../modules/m02/layer-cache/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#run)

## `RUN --mount=type=secret`

Entrega un secreto a un solo `RUN` como archivo temporal. El archivo no entra en ninguna capa.

**Sintaxis**

```text
RUN --mount=type=secret,id=ID[,required=true] COMMAND
```

**Ejemplo**

```dockerfile
RUN --mount=type=secret,id=feed_token,required=true python fetch_prices.py /run/secrets/feed_token
```

**Nota:** El build también necesita `docker build --secret` con el mismo `id`. El secreto queda expuesto igualmente si el comando lo muestra o lo escribe en un archivo de la imagen.

**Lección:** [Secretos durante el build](../../modules/m07/build-secrets/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#run---mounttypesecret)

## `USER`

Elige el usuario de las siguientes instrucciones y del contenedor. Sin ella, la mayoría de las imágenes ejecuta el programa como root.

**Sintaxis**

```text
USER USER[:GROUP]
```

**Ejemplo**

```dockerfile
USER 10001:10001
```

**Nota:** Ponla después de las instrucciones que necesitan root, como crear una carpeta. Solo con el número del usuario, el grupo todavía puede ser el de root.

**Lección:** [Ejecutar sin root](../../modules/m07/running-without-root/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#user)

## `ENV`

Define una variable de entorno para las siguientes instrucciones y un valor predeterminado para todos los contenedores de la imagen.

**Sintaxis**

```text
ENV NAME=VALUE [NAME=VALUE...]
```

**Ejemplo**

```dockerfile
ENV STOCKYARD_HOST=0.0.0.0 STOCKYARD_PORT=8080
```

**Nota:** El valor queda en la imagen, y quien tenga la imagen puede leerlo. Nunca escribas aquí una contraseña.

**Lección:** [Variables de entorno](../../modules/m03/environment-variables/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#env)

## `ARG`

Declara un valor que solo existe durante el build y que `--build-arg` puede cambiar.

**Sintaxis**

```text
ARG NAME[=DEFAULT]
```

**Ejemplo**

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
```

**Nota:** El programa no ve un `ARG`; cópialo a un `ENV`, como en el ejemplo. No protege un secreto, porque el valor puede aparecer en el historial de la imagen.

**Lección:** [Tiempo de build y de ejecución](../../modules/m03/build-args-and-runtime/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#arg)

## `EXPOSE`

Registra qué puerto usa el programa, como información para personas y herramientas.

**Sintaxis**

```text
EXPOSE PORT[/PROTOCOL]
```

**Ejemplo**

```dockerfile
EXPOSE 8080
```

**Nota:** No publica nada. Para llegar al puerto desde el equipo, usa `--publish` o `ports`.

**Lección:** [Publicar puertos](../../modules/m04/publishing-ports/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#expose)

## `CMD`

Registra el comando predeterminado del contenedor, o los argumentos predeterminados del `ENTRYPOINT`.

**Sintaxis**

```text
CMD ["PROGRAM", "ARG"]
```

**Ejemplo**

```dockerfile
CMD ["python", "-m", "app.server"]
```

**Nota:** Solo cuenta el último `CMD`, y lo que sigue al nombre de la imagen en `docker run` lo reemplaza. Usa comillas dobles: con comillas simples, Docker trata la línea como texto de shell.

**Lección:** [CMD y ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#cmd)

## `ENTRYPOINT`

Registra el programa que el contenedor siempre ejecuta. El `CMD` o los argumentos de `docker run` van después de él.

**Sintaxis**

```text
ENTRYPOINT ["PROGRAM", "ARG"]
```

**Ejemplo**

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

**Nota:** En la forma shell, sin la lista, ignora el `CMD` y los argumentos. Para reemplazarlo en un contenedor, usa `--entrypoint` antes del nombre de la imagen.

**Lección:** [CMD y ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#entrypoint)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Comandos de imágenes](../image-commands/README.es.md) · [Siguiente: Opciones de build](../build-options/README.es.md)
