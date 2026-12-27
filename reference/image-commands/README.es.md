# Comandos de imágenes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos que construyen, descargan, nombran y examinan imágenes.

## `docker build`

Construye una imagen a partir de un Dockerfile y de los archivos de una carpeta, el contexto de build.

**Sintaxis**

```text
docker build [OPTIONS] CONTEXT
```

**Ejemplo**

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
```

**Nota:** La carpeta del final es obligatoria, a menudo un punto para "aquí". Los contenedores que ya existen conservan la imagen anterior después de un nuevo build.

**Lección:** [Tu primer Dockerfile](../../modules/m02/first-dockerfile/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker pull`

Descarga una imagen de un registry, o comprueba que la copia local está al día.

**Sintaxis**

```text
docker pull NAME[:TAG|@DIGEST]
```

**Ejemplo**

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Nota:** Docker Hub limita el número de pulls, y el límite puede cambiar según la fecha y la cuenta. Con un digest, el contenido es siempre el mismo.

**Lección:** [Registries y límites de descarga](../../modules/m01/registries-and-pulls/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/pull/)

## `docker run --pull never`

Usa solo una imagen que ya está en el equipo y no consulta el registry. Convierte un nombre equivocado en un error inmediato.

**Sintaxis**

```text
docker run --pull always|missing|never IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Nota:** El valor predeterminado es `missing`: la engine descarga solo una imagen que no tiene. Por eso, `docker run` solo no actualiza una etiqueta.

**Lección:** [Cliente, engine y registry](../../modules/m00/client-and-engine/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker tag`

Da otro nombre a una imagen que ya está en el equipo. No se copia ni se envía nada.

**Sintaxis**

```text
docker tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]
```

**Ejemplo**

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
```

**Nota:** Si el nombre de destino ya existe, pasa a la nueva imagen sin aviso. Sin una etiqueta, Docker escribe `latest`.

**Lección:** [Registries y límites de descarga](../../modules/m01/registries-and-pulls/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/tag/)

## `docker image ls`

Lista las imágenes del equipo, con sus etiquetas y tamaños. Un nombre o `--filter` reduce la lista.

**Sintaxis**

```text
docker image ls [OPTIONS] [REPOSITORY[:TAG]]
```

**Ejemplo**

```bash
docker image ls --filter "reference=layers-*"
```

**Nota:** No sumes los tamaños: las capas que comparten las imágenes se contarían varias veces. `docker system df` muestra el total real.

**Lección:** [Capas de la imagen](../../modules/m01/layers/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image ls --digests`

Agrega a la lista el digest de cada imagen. Úsalo para comparar el contenido de dos equipos o para fijar una imagen.

**Sintaxis**

```text
docker image ls --digests [REPOSITORY[:TAG]]
```

**Ejemplo**

```bash
docker image ls --digests practice-python
```

**Nota:** Un digest prueba que el contenido es el mismo, no que sea seguro. Dos etiquetas iguales pueden tener digests diferentes.

**Lección:** [Etiquetas y digests](../../modules/m01/tags-and-digests/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image inspect`

Muestra la configuración guardada en una imagen, como el comando, el usuario, las variables y la arquitectura. No inicia nada.

**Sintaxis**

```text
docker image inspect [OPTIONS] IMAGE [IMAGE...]
```

**Ejemplo**

```bash
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" practice-python:3.12
```

**Nota:** Describe la imagen, no un contenedor. Las opciones de `docker run` pueden cambiar el comando y el usuario, así que lee esos valores con `docker inspect` del contenedor.

**Lección:** [CMD y ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/inspect/)

## `docker history`

Lista los pasos que construyeron una imagen, del más nuevo al más antiguo, con el tamaño de cada uno.

**Sintaxis**

```text
docker history [OPTIONS] IMAGE
```

**Ejemplo**

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

**Nota:** El texto de `ARG` y `ENV` también está ahí, así que un secreto en uno de ellos queda visible. Las líneas largas se cortan; `--no-trunc` las muestra completas.

**Lección:** [Capas de la imagen](../../modules/m01/layers/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/image/history/)

## `docker buildx imagetools inspect`

Pregunta al registry a dónde apunta ahora una etiqueta, sin descargar la imagen. Úsalo para encontrar un digest nuevo.

**Sintaxis**

```text
docker buildx imagetools inspect [OPTIONS] NAME
```

**Ejemplo**

```bash
docker buildx imagetools inspect python:3.12-slim
```

**Nota:** Necesita acceso al registry, y la respuesta puede cambiar de un día a otro. Prueba una imagen antes de cambiar su digest en un proyecto.

**Lección:** [Etiquetas y digests](../../modules/m01/tags-and-digests/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/buildx/imagetools/inspect/)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Comandos de contenedores](../container-commands/README.es.md) · [Siguiente: Instrucciones del Dockerfile](../dockerfile-instructions/README.es.md)
