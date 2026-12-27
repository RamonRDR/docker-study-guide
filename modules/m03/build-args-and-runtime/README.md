# Build Time and Run Time

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish ARG from ENV and show that neither protects a secret

## Prerequisites

[Environment Variables](../environment-variables/README.md), and the terminal in the main folder of the repository.

## Concepts

An image has two moments. At build time, Docker executes the Dockerfile. At run time, a container starts from the finished image. Each moment has its own kind of variable:

| Question | `ARG` | `ENV` |
|---|---|---|
| Who can read it? | The build instructions after it | Those instructions and the program in the container |
| How do I change it? | `docker build --build-arg` | `docker run --env` |
| Does it stay visible? | Yes, in the history of the image | Yes, in the history and in the configuration |

An `ARG` belongs to the stage where it is declared. One written before `FROM` can choose the base image, but the instructions of the stage do not see it unless they declare it again. The [page about build variables](https://docs.docker.com/build/building/variables/) has the complete rules.

## Examples

The folder `practice/m03/build-args-and-runtime/start` has a program that prints its version and its mode, and a Dockerfile with this part:

```dockerfile
ARG APP_VERSION=dev
ENV APP_MODE=normal
ENV DEMO_TOKEN=not-a-real-token
```

Build it with version 1.4.0, run it twice and read what the image keeps:

```bash
docker build --build-arg APP_VERSION=1.4.0 --tag args-demo:1 practice/m03/build-args-and-runtime/start
docker run --rm --cap-drop ALL args-demo:1
docker run --rm --cap-drop ALL --env APP_MODE=training args-demo:1
docker history --format "{{.CreatedBy}}" args-demo:1
docker image rm args-demo:1
```

## Expected results

The mode changes at run time. The version is lost, even with the correct `--build-arg`:

```text
version: unknown
mode: normal
version: unknown
mode: training
```

The history shows both values. Only the lines of this Dockerfile that matter here:

```text
ENV DEMO_TOKEN=not-a-real-token
ENV APP_MODE=normal
ARG APP_VERSION=1.4.0
```

With the versions used here, the build also warned: "SecretsUsedInArgOrEnv: Do not use ARG or ENV instructions for sensitive data". The warning looks at the name, and the build does not stop.

## Common errors

Expecting the program to see an `ARG`: copy it to an `ENV`. Using `--env` to change something that was decided during the build, such as the installed files: it needs a new build. Writing `ENV` before the `ARG` that it uses: the value is empty at that point.

## Safety

Neither `ARG` nor `ENV` protects a secret. Whoever receives the image can read both with `docker history`, and `ENV` also with `docker inspect`. Removing the line later does not help the images already shared: a real secret must be replaced. M07 teaches build secrets.

## Guided activity

Explain why the version was `unknown`. Then repair `practice/m03/build-args-and-runtime/start/Dockerfile`, so that the version chosen in the build reaches the program and no token stays in the image:

```bash
python practice/check.py m03/build-args-and-runtime
```

```text
Checking practice/m03/build-args-and-runtime/start/Dockerfile
problem: missing instruction: ENV APP_VERSION=$APP_VERSION
problem: remove this instruction: ENV DEMO_TOKEN=not-a-real-token
Result: 2 problem(s).
```

Run the checker again with `--run`. Would `ARG DEMO_TOKEN` instead of `ENV` solve the second problem? Compare with the [answer](../answers/README.md#build-time-and-run-time).

## Summary

`ARG` configures the build and `ENV` configures the program. To carry a value from one to the other, use `ENV NAME=$NAME` after the `ARG`. Both leave their values visible in the image.

## Navigation

[Guide](../../../README.md) · [Previous: Environment Variables](../environment-variables/README.md) · [Next: Data That Disappears](../ephemeral-data/README.md)
