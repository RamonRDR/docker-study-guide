# Dockerfile Instructions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Instructions of a Dockerfile, in the order in which they usually appear. `HEALTHCHECK` is in Health and Restart.

## `FROM`

Chooses the image from which the build starts. Every stage of a Dockerfile begins with it.

**Syntax**

```text
FROM IMAGE[:TAG][@DIGEST]
```

**Example**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

**Note:** With only a tag, two builds can start from different content. With a digest, corrections arrive only when you change it.

**Lesson:** [Your First Dockerfile](../../modules/m02/first-dockerfile/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#from)

## `FROM ... AS`

Gives a name to a build stage, so that a later stage can copy files from it. Build tools stay out of the final image.

**Syntax**

```text
FROM IMAGE AS STAGE
```

**Example**

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
```

**Note:** The final image comes from the last stage. `USER`, `ENV` and `WORKDIR` of one stage do not pass to another that starts from a different image.

**Lesson:** [Multi-Stage Builds](../../modules/m07/multi-stage-builds/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#from)

## `WORKDIR`

Sets the folder for the next instructions and for the container, and creates it if needed.

**Syntax**

```text
WORKDIR PATH
```

**Example**

```dockerfile
WORKDIR /srv
```

**Note:** `RUN cd /srv` does not replace it, because the change of folder ends with that instruction. The new folder belongs to root, so a regular user cannot write there.

**Lesson:** [Your First Dockerfile](../../modules/m02/first-dockerfile/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#workdir)

## `COPY`

Copies files from the build context into the image.

**Syntax**

```text
COPY SOURCE... TARGET
```

**Example**

```dockerfile
COPY app ./app
```

**Note:** It finds nothing outside the context. `COPY . .` also takes private files that `.dockerignore` does not refuse.

**Lesson:** [Build Context and .dockerignore](../../modules/m02/build-context/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#copy)

## `COPY --from`

Copies files from another stage instead of the build context. It brings only the result into the final image.

**Syntax**

```text
COPY --from=STAGE SOURCE... TARGET
```

**Example**

```dockerfile
COPY --from=build /srv/locale ./locale
```

**Note:** The source is a path inside the other stage, not on your machine. If no stage has that name, Docker looks for an image with it, so a misspelling can become a download error.

**Lesson:** [Multi-Stage Builds](../../modules/m07/multi-stage-builds/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#copy---from)

## `COPY --chown`

Copies files and sets their owner. Use it only for files that the program must change.

**Syntax**

```text
COPY --chown=USER:GROUP SOURCE... TARGET
```

**Example**

```dockerfile
COPY --chown=10001:10001 board.py .
```

**Note:** Without it, the files belong to root, even after `USER`. For code this is good: the program can read it and cannot change it.

**Lesson:** [Rebuilding During Development](../../modules/m05/rebuild-and-watch/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#copy---chown)

## `RUN`

Runs a command during the build and saves the changed files in a layer.

**Syntax**

```text
RUN COMMAND
RUN ["PROGRAM", "ARG"]
```

**Example**

```dockerfile
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

**Note:** The cache looks at the text of the command, not at what it downloads. Create and delete temporary files in the same `RUN`, or they stay in a layer.

**Lesson:** [Using the Build Cache](../../modules/m02/layer-cache/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#run)

## `RUN --mount=type=secret`

Gives a secret to one `RUN` as a temporary file. The file does not enter any layer.

**Syntax**

```text
RUN --mount=type=secret,id=ID[,required=true] COMMAND
```

**Example**

```dockerfile
RUN --mount=type=secret,id=feed_token,required=true python fetch_prices.py /run/secrets/feed_token
```

**Note:** The build also needs `docker build --secret` with the same `id`. The secret is still exposed if the command prints it or writes it to a file of the image.

**Lesson:** [Secrets During the Build](../../modules/m07/build-secrets/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#run---mounttypesecret)

## `USER`

Chooses the user for the next instructions and for the container. Without it, most images run the program as root.

**Syntax**

```text
USER USER[:GROUP]
```

**Example**

```dockerfile
USER 10001:10001
```

**Note:** Put it after the instructions that need root, such as creating a folder. With only a user number, the group can still be the one of root.

**Lesson:** [Running Without Root](../../modules/m07/running-without-root/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#user)

## `ENV`

Sets an environment variable for the next instructions and a default value for every container of the image.

**Syntax**

```text
ENV NAME=VALUE [NAME=VALUE...]
```

**Example**

```dockerfile
ENV STOCKYARD_HOST=0.0.0.0 STOCKYARD_PORT=8080
```

**Note:** The value stays in the image, and anyone who has the image can read it. Never write a password here.

**Lesson:** [Environment Variables](../../modules/m03/environment-variables/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#env)

## `ARG`

Declares a value that exists only during the build and that `--build-arg` can change.

**Syntax**

```text
ARG NAME[=DEFAULT]
```

**Example**

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
```

**Note:** The program does not see an `ARG`; copy it to an `ENV`, as in the example. It does not protect a secret, because the value can appear in the history of the image.

**Lesson:** [Build Time and Run Time](../../modules/m03/build-args-and-runtime/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#arg)

## `EXPOSE`

Records which port the program uses, as information for people and tools.

**Syntax**

```text
EXPOSE PORT[/PROTOCOL]
```

**Example**

```dockerfile
EXPOSE 8080
```

**Note:** It publishes nothing. To reach the port from the machine, use `--publish` or `ports`.

**Lesson:** [Publishing Ports](../../modules/m04/publishing-ports/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#expose)

## `CMD`

Records the default command of the container, or the default arguments of the `ENTRYPOINT`.

**Syntax**

```text
CMD ["PROGRAM", "ARG"]
```

**Example**

```dockerfile
CMD ["python", "-m", "app.server"]
```

**Note:** Only the last `CMD` counts, and what follows the image name in `docker run` replaces it. Use double quotes: with single quotes, Docker treats the line as shell text.

**Lesson:** [CMD and ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#cmd)

## `ENTRYPOINT`

Records the program that the container always runs. The `CMD` or the arguments of `docker run` come after it.

**Syntax**

```text
ENTRYPOINT ["PROGRAM", "ARG"]
```

**Example**

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

**Note:** In the shell form, without the list, it ignores the `CMD` and the arguments. To replace it in one container, use `--entrypoint` before the image name.

**Lesson:** [CMD and ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#entrypoint)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Image Commands](../image-commands/README.md) · [Next: Build Options](../build-options/README.md)
