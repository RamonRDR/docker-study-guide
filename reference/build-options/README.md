# Build Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Options of `docker build`, and the file that controls what the build receives.

## `docker build --tag`

Gives the new image a name and a tag.

**Syntax**

```text
docker build --tag NAME[:TAG] CONTEXT
```

**Example**

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
```

**Note:** A second build with the same tag moves the name to the new image, and the old one can stay without a name. Without the option, you have only an ID.

**Lesson:** [Your First Dockerfile](../../modules/m02/first-dockerfile/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --file`

Chooses a Dockerfile with another name or in another folder. The context stays the folder at the end.

**Syntax**

```text
docker build --file DOCKERFILE CONTEXT
```

**Example**

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/answer/Dockerfile stockyard-postgresql
```

**Note:** The path of `--file` starts at your current folder, not at the context. The paths of `COPY` start at the context, not at the folder of the Dockerfile.

**Lesson:** [An Image for FastAPI](../../modules/m06/fastapi-image/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --build-arg`

Gives a value to an `ARG` of the Dockerfile for this build.

**Syntax**

```text
docker build --build-arg NAME=VALUE CONTEXT
```

**Example**

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
```

**Note:** The Dockerfile must declare the `ARG` in the stage that uses it. The value can stay in the history, so do not pass a token this way.

**Lesson:** [Build Time and Run Time](../../modules/m03/build-args-and-runtime/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --secret`

Makes a secret available to the `RUN` instructions that ask for it, without storing it in the image.

**Syntax**

```text
docker build --secret id=ID,src=FILE CONTEXT
```

**Example**

```bash
docker build --secret id=feed_token,src=feed_token.txt --tag supplier-prices:1 .
```

**Note:** Keep the file out of Git and out of the context, with `.gitignore` and `.dockerignore`. A `COPY . .` would put it in the image anyway.

**Lesson:** [Secrets During the Build](../../modules/m07/build-secrets/README.md) · [Documentation](https://docs.docker.com/build/building/secrets/)

## `docker build --no-cache`

Runs every step again, without reusing earlier results. Use it now and then to receive newer system packages.

**Syntax**

```text
docker build --no-cache CONTEXT
```

**Example**

```bash
docker build --no-cache --tag cache-start:1 practice/m02/layer-cache/start
```

**Note:** It makes every build slow. If you need it every day, the order of the instructions is probably wrong. It does not look for a newer base image; `--pull` does.

**Lesson:** [Using the Build Cache](../../modules/m02/layer-cache/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --pull`

Asks the registry for the current base image, even if there is a local copy.

**Syntax**

```text
docker build --pull CONTEXT
```

**Example**

```bash
docker build --pull --tag cache-start:1 practice/m02/layer-cache/start
```

**Note:** With a digest in `FROM`, the base does not change: update the digest. The build fails if the registry does not answer.

**Lesson:** [Using the Build Cache](../../modules/m02/layer-cache/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `docker build --progress plain`

Prints every step and its output as plain text. Use it to see which steps came from the cache and what a command printed.

**Syntax**

```text
docker build --progress auto|plain|quiet|tty CONTEXT
```

**Example**

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

**Note:** A step marked `CACHED` did not run, so its old output does not appear again.

**Lesson:** [Using the Build Cache](../../modules/m02/layer-cache/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/buildx/build/)

## `.dockerignore`

Lists the files of the context that the build must not receive. It is in the main folder of the context.

**Syntax**

```text
PATTERN
**/PATTERN
!EXCEPTION
```

**Example**

```text
.git
.env
**/prices.csv
```

**Note:** A name without `**/` matches only at the top of the context, unlike in `.gitignore`. The last line that matches a file decides.

**Lesson:** [Build Context and .dockerignore](../../modules/m02/build-context/README.md) · [Documentation](https://docs.docker.com/build/concepts/context/#dockerignore-files)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Dockerfile Instructions](../dockerfile-instructions/README.md) · [Next: Volume and Mount Options](../volume-and-mount-options/README.md)
