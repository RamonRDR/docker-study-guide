# Containerized API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Package a small API in a pinned, non-root image that stops cleanly

## Level

Junior. Allow 1 to 2 hours.

## Prerequisites

[Reviewing a Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.md). You also use [Build Context and .dockerignore](../../modules/m02/build-context/README.md), [Signals and PID 1](../../modules/m02/signals-and-pid-one/README.md), [Health Checks](../../modules/m02/healthcheck/README.md) and [Environment Variables](../../modules/m03/environment-variables/README.md). Docker is running, and the terminal is in the main folder of the guide.

## Scenario

A fictional neighborhood has a shed with tools that the members borrow. A volunteer wrote Toolshed, a small API that says which tools are free and records a loan. It works on the volunteer's machine. Now it must run on the old computer of the shed, where nobody wants to install Python.

The first Dockerfile builds, the container says `Up`, and no request from outside gets an answer:

```dockerfile
# practice/m09/containerized-api/start/Dockerfile
# The first attempt. It builds, and nobody outside the container gets an answer.
FROM python:3.12-slim
COPY . .
CMD python -m toolshed
```

The program is finished, and you do not change it. You deliver the image.

## Requirements

1. The base is `python:3.12-slim` with the digest that this guide uses.
2. The program lives in `/srv/toolshed`, and `/srv` is the working folder. Nothing else from the project enters the image.
3. `toolshed/members.csv` has the phones of the members, and the API does not read it. It never enters the image, even though it is in the same folder as the code.
4. User and group 10001 run the program, and they cannot change its files.
5. The program accepts requests from outside the container on port 8070, and the Dockerfile documents this port.
6. The image checks itself with the module `toolshed.probe`: every 5 seconds, with a limit of 3 seconds, a start period of 10 seconds and 3 retries. Write the options in this order.
7. `docker stop` ends the program in less than a second, with exit code 0.

## Getting started

Work in `practice/m09/containerized-api/start`. Read `toolshed/__main__.py` first and answer three questions: which address does it listen on by default, which variable changes that, and what does it do with SIGTERM?

Then see the failure with your own eyes. Keep the results, because you will compare them at the end:

```bash
docker build --tag toolshed:1 practice/m09/containerized-api/start
docker run --detach --name toolshed-1 --cap-drop ALL --publish 127.0.0.1:8070:8070 toolshed:1
curl http://127.0.0.1:8070/tools
docker logs toolshed-1
docker exec toolshed-1 ls -A toolshed
docker stop toolshed-1
docker inspect --format "{{.State.ExitCode}}" toolshed-1
docker rm toolshed-1
```

Write the `.dockerignore` before the Dockerfile. In which order do the lines go, if the folder enters and one of its files does not? Then write the Dockerfile, build it as `toolshed:2` and repeat the commands with the new names.

## Check your work

```bash
python practice/check.py m09/containerized-api
python practice/check.py m09/containerized-api --run
```

At the start, the first command finds 14 problems. It compares complete instructions and complete lines of `.dockerignore`, so an equivalent form, such as another order of the options of the health check, is also refused. With `--run`, it builds the image, waits until it is healthy, looks at the user and stops it.

The checker runs the container without a network, so it cannot see whether your machine receives an answer. It also does not list the files of the image. Prove these two points yourself. Passing does not prove that the image is secure. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Content of the image | Private or useless files enter | Only the program enters | You listed the files and showed that the phones are not there |
| User | Root, or the user owns the code | User 10001, with files of root | You tried to change a file and show the error |
| Access and health | It answers only inside | It answers on the machine, and the check asks the service | You explain why healthy did not mean reachable |
| Clean stop | It takes 10 seconds and ends with 137 | Exit code 0 in less than a second | You explain which process received the signal, before and after |

## Extensions

1. Run your image with `--read-only`. Does Toolshed need any writable folder? What about after a loan?
2. The shed wants port 9000 on its computer. Which part of the command changes, and which part of the image does not?
3. Lend the only ladder, and create the container again. What does the API say about the ladder? What would the program need before the shed can trust it?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
