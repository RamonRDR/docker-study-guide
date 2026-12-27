# Image Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Commands that build, download, name and examine images.

## `docker build`

Builds an image from a Dockerfile and the files of a folder, the build context.

**Syntax**

```text
docker build [OPTIONS] CONTEXT
```

**Example**

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
```

**Note:** The folder at the end is required, often a dot for "here". Containers that already exist keep the old image after a new build.

**Lesson:** [Your First Dockerfile](../../modules/m02/first-dockerfile/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker pull`

Downloads an image from a registry, or checks that the local copy is current.

**Syntax**

```text
docker pull NAME[:TAG|@DIGEST]
```

**Example**

```bash
docker pull python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Note:** Docker Hub limits the number of pulls, and the limit can change with the date and the account. With a digest, the content is always the same.

**Lesson:** [Registries and Pull Limits](../../modules/m01/registries-and-pulls/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/pull/)

## `docker run --pull never`

Uses only an image that is already on the machine and does not ask the registry. It turns a wrong name into an immediate error.

**Syntax**

```text
docker run --pull always|missing|never IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --pull never --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

**Note:** The default is `missing`: the engine downloads only an image that it does not have. So `docker run` alone does not update a tag.

**Lesson:** [Client, Engine and Registry](../../modules/m00/client-and-engine/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker tag`

Gives another name to an image that is already on the machine. Nothing is copied or sent.

**Syntax**

```text
docker tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]
```

**Example**

```bash
docker tag practice-python:3.12 stockyard/labels:1.0
```

**Note:** If the target name already exists, it moves to the new image without a warning. Without a tag, Docker writes `latest`.

**Lesson:** [Registries and Pull Limits](../../modules/m01/registries-and-pulls/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/tag/)

## `docker image ls`

Lists the images on the machine, with their tags and sizes. A name or `--filter` reduces the list.

**Syntax**

```text
docker image ls [OPTIONS] [REPOSITORY[:TAG]]
```

**Example**

```bash
docker image ls --filter "reference=layers-*"
```

**Note:** Do not add up the sizes: layers that images share would be counted many times. `docker system df` shows the real total.

**Lesson:** [Image Layers](../../modules/m01/layers/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image ls --digests`

Adds the digest of each image to the list. Use it to compare the content of two machines, or to pin an image.

**Syntax**

```text
docker image ls --digests [REPOSITORY[:TAG]]
```

**Example**

```bash
docker image ls --digests practice-python
```

**Note:** A digest proves that the content is the same, not that it is safe. Two equal tags can have different digests.

**Lesson:** [Tags and Digests](../../modules/m01/tags-and-digests/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/ls/)

## `docker image inspect`

Shows the recorded settings of an image, such as its command, user, variables and architecture. It starts nothing.

**Syntax**

```text
docker image inspect [OPTIONS] IMAGE [IMAGE...]
```

**Example**

```bash
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" practice-python:3.12
```

**Note:** It describes the image, not a container. Options of `docker run` can change the command and the user, so read those with `docker inspect` of the container.

**Lesson:** [CMD and ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/inspect/)

## `docker history`

Lists the steps that built an image, from the newest to the oldest, with the size of each one.

**Syntax**

```text
docker history [OPTIONS] IMAGE
```

**Example**

```bash
docker history --format "table {{.Size}}\t{{.CreatedBy}}" practice-python:3.12
```

**Note:** The text of `ARG` and `ENV` is there too, so a secret in one of them is visible. Long lines are cut; `--no-trunc` shows them complete.

**Lesson:** [Image Layers](../../modules/m01/layers/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/image/history/)

## `docker buildx imagetools inspect`

Asks the registry where a tag points now, without downloading the image. Use it to find a new digest.

**Syntax**

```text
docker buildx imagetools inspect [OPTIONS] NAME
```

**Example**

```bash
docker buildx imagetools inspect python:3.12-slim
```

**Note:** It needs access to the registry, and the answer can change from one day to the next. Test an image before you change its digest in a project.

**Lesson:** [Tags and Digests](../../modules/m01/tags-and-digests/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/imagetools/inspect/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Container Commands](../container-commands/README.md) · [Next: Dockerfile Instructions](../dockerfile-instructions/README.md)
