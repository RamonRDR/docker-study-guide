# Senior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Senior

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-senior-01` · Difficulty: medium

An API uses a compiled library whose author offers ready packages only for glibc. On `python:3.12-slim`, the build takes 40 seconds. A colleague proposes `python:3.12-alpine`, because its download is about 25 MB smaller. In the test, the build needs a compiler and takes 9 minutes. What do you recommend?

- a) Change to Alpine, because a smaller image is the more secure one
- b) Change to the full `3.12` image, because it already has a compiler
- c) Keep `slim`, because the ready package saves more than 25 MB cost
- d) Use Alpine, and copy the installed library from the `slim` image

## Question 2

`quiz-senior-02` · Difficulty: hard

This service blocks right after a check that passed: the process stays alive, but it accepts a connection and never answers. The check waits for an answer. In the worst case, about how long does Docker take to show `unhealthy`?

```dockerfile
HEALTHCHECK --interval=10s --timeout=2s --retries=3 CMD ["python", "check.py"]
```

- a) 36 seconds, for three intervals and three timeouts
- b) 12 seconds, for one interval and one timeout
- c) 6 seconds, for three timeouts one after the other
- d) It never does, because the main process is still alive

## Question 3

`quiz-senior-03` · Difficulty: hard

This image is built with `docker build --tag release-note:1 .`, without other options. What does its container print?

```dockerfile
ARG RELEASE=7
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV RELEASE_NOTE="[$RELEASE]"
USER 10001:10001
CMD ["printenv", "RELEASE_NOTE"]
```

Write the exact text, with the same capital letters and spaces.

## Question 4

`quiz-senior-04` · Difficulty: hard

`prices` writes in `db`, and now it must also download a price list from a supplier on the internet. The download fails with "Network is unreachable". Which change solves it and keeps `db` without a route to the outside?

```yaml
services:
  prices:
    image: depot-prices:1
    networks:
      - back
  db:
    image: depot-db:1
    networks:
      - back

networks:
  back:
    internal: true
```

- a) Remove `internal: true` from `back`, and publish no port of `db`
- b) Add `ports` with `127.0.0.1:443:443` to `prices`, so that the answer can return
- c) Create a normal network, and move both services from `back` to it
- d) Create a normal network, and add only `prices` to it, besides `back`

## Question 5

`quiz-senior-05` · Difficulty: hard

The team changed the log level of `worker` in this file, and the program began to use the wrong zone. Which of these variables does the container receive from the file?

```yaml
x-app: &app
  image: depot-worker:1
  read_only: true
  environment:
    LOG_LEVEL: info
    ZONE: north

services:
  worker:
    <<: *app
    environment:
      LOG_LEVEL: debug
```

- a) `LOG_LEVEL=debug` and `ZONE=north`, because the names are joined
- b) Only `LOG_LEVEL=debug`, because the service replaces the whole key
- c) `LOG_LEVEL=info` and `ZONE=north`, because the shared block wins
- d) None, because a repeated key makes Compose ignore both

## Question 6

`quiz-senior-06` · Difficulty: medium

A service has `read_only: true`, runs as user 10001 and has a named volume at `/data`, whose files belong to user 10001. An attacker who controls the process can still delete the files in `/data`.

True or false?

## Question 7

`quiz-senior-07` · Difficulty: hard

You change the image of the database from `postgres:16-alpine` to `postgres:17-alpine`, with the same volume. The container stops with "database files are incompatible with server". The data matters. What do you do?

- a) Set `restart: unless-stopped`, so that the server can finish the conversion
- b) Delete the volume, and let the migrations create the data again
- c) Change the owner of the files to user 70, the one of the new image
- d) Return to version 16, export the data and restore it into a new volume

## Question 8

`quiz-senior-08` · Difficulty: medium

The disk of a server is full. `docker system df` adds up to 6 GB, and the folder of the engine takes 190 GB. One busy container has run for eight months with the `json-file` driver and no options. What do you check first?

- a) The log file of that container, which this command does not count
- b) The build cache, which this command shows only with `--all`
- c) The volumes without a name, which this command leaves out
- d) The shared layers, which this command counts only once

## Question 9

`quiz-senior-09` · Difficulty: medium

This project runs on a server of an office network, and the data is real. All four comments of the review are true. Which one do you repair first?

```yaml
services:
  api:
    image: depot-api:1
    ports:
      - "127.0.0.1:8080:8080"
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: depot
    ports:
      - "5432:5432"
```

- a) `db` has no memory limit, so it can take the memory of the server
- b) `db` publishes 5432 on every address, with a password easy to guess
- c) `postgres:17-alpine` has no digest, so the next download can change
- d) `api` has no health check, so a blocked service looks normal

## Question 10

`quiz-senior-10` · Difficulty: medium

`os.access` answers whether the process may read (`R_OK`) or write (`W_OK`) a file. What does a container of this image print?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
RUN echo "BOLT-M8 0.40" > prices.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(os.access('prices.txt', os.R_OK), os.access('prices.txt', os.W_OK))"]
```

Write the exact text, with the same capital letters and spaces.

## Question 11

`quiz-senior-11` · Difficulty: hard

A Python worker is PID 1 and has no handler for SIGTERM. Each stop takes 10 seconds, ends with 137 and can cut an order in half. A colleague adds `--init` to `docker run`. What changes?

- a) The worker finishes the current order and then ends with 0
- b) Nothing: Python still ignores SIGTERM and ends with 137
- c) The stop is fast, with 143, but the order is still cut
- d) Docker starts the worker again, and the order continues

## Question 12

`quiz-senior-12` · Difficulty: medium

A parts catalog runs with Compose on one server. The busiest hour uses 35% of the machine, and the users accept five minutes without service on Sundays. Last month, the team restored everything on a new server in 40 minutes, and the contract allows 4 hours. Two failures this year were found by a customer. What do you propose first?

- a) Move to an orchestrator, because one server is never acceptable
- b) Run two copies of the API on the server, for high availability
- c) Set `restart: always`, so that the failures repair themselves
- d) Keep Compose, and add metrics with alerts for the team

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
