# Reviewing a Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find defects of order, pinning, user and command in a Dockerfile and justify each fix

## Prerequisites

[Health Checks](../healthcheck/README.md).

## Concepts

A Dockerfile that builds is not finished. Review it in the order of its life, with one question for each point:

| Point | Question | Sign of a defect |
|---|---|---|
| Base | Will it be the same image next month? | No digest, or `latest` |
| Files | Does only what is needed enter? | `COPY . .` without a careful `.dockerignore` |
| Order | Does a code change repeat slow work? | Code copied before the slow step |
| User | Who runs the program? | No `USER`, or root at the end |
| Command | Does the program receive the stop signal? | `CMD` as plain text |
| Health | Can the check fail? | A check that does not ask the service |

A good review comment has three parts: the line, the consequence and the fix. "Bad practice" is not a consequence. "`docker stop` waits 10 seconds and kills the program" is.

## Examples

Some defects show themselves only when the container runs. This service was built from the file that you will review:

```bash
docker build --tag supplier-service:1 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-1 --cap-drop ALL supplier-service:1
docker exec review-1 id
docker inspect --format "{{.Path}} {{json .Args}}" review-1
docker stop review-1
docker inspect --format "{{.State.ExitCode}}" review-1
docker rm review-1
```

## Expected results

The build works and gives one warning, `JSONArgsRecommended`, about the `CMD`. The container also works, and even becomes healthy. But:

```text
uid=0(root) gid=0(root) groups=0(root)
/bin/sh ["-c","python service.py"]
137
```

The program runs as root, a shell is in the command, and the stop took 10 seconds and ended by force. The builder warned about one of the defects; the others need a person who reads.

## Common errors

Approving because "it builds and answers": the example did both. Asking for changes of taste together with real defects: the author does not know what matters. Fixing "permission denied" with root: find which file needs which owner instead; M03 shows how.

## Safety

Read `RUN` lines that download something with extra care: from where, with which check, and executed by whom? A line that sends a file from the internet straight to a shell gives a stranger control of the build.

## Guided activity

Review `practice/m02/reviewing-a-dockerfile/start/Dockerfile`. First, without the checker, write one comment for each defect, with the line, the consequence and the fix. There are four subjects: the order, the pinning, the user and the command. Then see if you found them all:

```bash
python practice/check.py m02/reviewing-a-dockerfile
```

```text
Checking practice/m02/reviewing-a-dockerfile/start/Dockerfile
problem: FROM without tag and digest: python:3.12-slim
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: remove this instruction: USER root
problem: wrong order: RUN python load.py must come before COPY service.py ./
Result: 5 problem(s).
```

Repair the file until the checker accepts it with `--run`. Then explain why `USER 10001:10001` cannot simply go to the top, before `RUN python load.py`. Compare with the [answer](../answers/README.md#reviewing-a-dockerfile).

## Summary

Review the base, the files, the order, the user, the command and the health check. Explain each comment by its consequence, and test the container: some defects do not appear in the build.

## Navigation

[Guide](../../../README.md) · [Previous: Health Checks](../healthcheck/README.md)
