# Mid-level Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Mid-level

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-mid-01` · Difficulty: medium

This image was built once. The project also has a `tests` folder, and nothing refuses it in `.dockerignore`. You change only one file in `tests` and build again on the same machine. Which steps run again?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY app ./app
RUN python -m compileall -q app
USER 10001:10001
CMD ["python", "-m", "app.main"]
```

- a) All of them, because the build context has changed
- b) None, because no instruction copies the file that changed
- c) The two `RUN` steps, because a `RUN` is never reused
- d) From `COPY app ./app` on, because the code of the project changed

## Question 2

`quiz-mid-02` · Difficulty: medium

A colleague wrote `ENTRYPOINT` in the shell form. The image has the tag `picking:1`. What does `docker run --rm --cap-drop ALL picking:1 urgent` print?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT echo picking list
CMD ["for", "today"]
```

Write the exact text, with the same capital letters and spaces.

## Question 3

`quiz-mid-03` · Difficulty: medium

On a Linux machine, a container started with `--user 10001 --cap-drop ALL` has the folder `prices` as a read-only bind mount. It stops with "Permission denied" when it reads `prices.csv`. This is the output of `ls -ln prices` on the machine. What is the cause?

```text
total 4
-rw------- 1 1000 1000 412 Dec 20 09:14 prices.csv
```

- a) A read-only bind mount hides the content of private files
- b) User 1000 has no account in the image, so the file has no owner there
- c) Only user 1000 may read the file, and the process is user 10001
- d) Without capabilities, a process cannot read files of the machine

## Question 4

`quiz-mid-04` · Difficulty: medium

Your browser opens `http://127.0.0.1:9000`, and the service `orders` answers. The service `shop` calls `http://orders:9000` and receives "Connection refused". What do you change?

```yaml
services:
  shop:
    image: shop-page:1
  orders:
    image: shop-orders:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) The address in `shop`, to `http://orders:5000`
- b) The address in `shop`, to `http://127.0.0.1:9000`
- c) The port of `orders`, to `"9000:5000"`, without an address
- d) The networks: add one that `shop` and `orders` share

## Question 5

`quiz-mid-05` · Difficulty: medium

`api` has `depends_on` with `condition: service_healthy` for `db`, and the project is running. An hour later, the database fails and returns after 20 seconds. During this time, the program in `api` must deal with the failure by itself.

True or false?

## Question 6

`quiz-mid-06` · Difficulty: hard

This Dockerfile builds without errors. What does a container of the final image print?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
ENV PRICE_LIST=winter
RUN mkdir /out && echo ready > /out/state.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
COPY --from=build /out/state.txt /srv/state.txt
USER 10001:10001
CMD ["python", "-c", "import os; print(open('/srv/state.txt').read().strip(), os.environ.get('PRICE_LIST', 'none'))"]
```

Write the exact text, with the same capital letters and spaces.

## Question 7

`quiz-mid-07` · Difficulty: medium

A service is running. You add `mem_limit: 96m` to it in `compose.yaml` and run `docker compose restart`. `docker inspect` still shows no memory limit. Why?

- a) The limit appears only after the program uses more than 96 MB
- b) The limit is part of the image, so it needs `docker compose build`
- c) Compose reads the limits only with `docker compose down` before
- d) The same container started again, so it needs `docker compose up --detach`

## Question 8

`quiz-mid-08` · Difficulty: medium

A PostgreSQL service has used the same named volume for a month. You change `POSTGRES_DB` from `depot` to `returns` in the Compose file and run `docker compose up --detach`. The API now receives `database "returns" does not exist`. Why?

- a) The variable has an effect only when the data folder is empty
- b) The variable reaches the container only after `docker compose restart`
- c) PostgreSQL renamed the old database and needs a new password
- d) The new container uses another volume, named after the new database

## Question 9

`quiz-mid-09` · Difficulty: hard

Stockyard's `migrate` applies the new SQL files and records their names, all in one transaction. The new file `003_shelf.sql` adds a column in its first statement and fails in the second one, because of a typing mistake. You correct the file and run `docker compose run --build --rm migrate`. What happens?

- a) It fails, because the column of the first statement already exists
- b) It prints `nothing to apply`, because the file name was recorded
- c) It applies the whole file, because the failure left nothing behind
- d) It applies only the second statement, the one that had failed

## Question 10

`quiz-mid-10` · Difficulty: medium

Two servers, with the same version of Docker and the same kind of processor, run `depot-api:stable`. They behave in different ways. Which evidence shows whether the two running containers have the same content?

- a) The same tag in the image column of `docker ps` on both
- b) The value of `{{.Image}}` in `docker inspect` of each container
- c) The image that `docker image ls` shows for the tag today
- d) The size and the creation date that `docker ps` shows

## Question 11

`quiz-mid-11` · Difficulty: medium

A report took 10 seconds. After someone added `cpus: 0.25` to the service, it takes about 40. The container is `running`, `OOMKilled` is `false`, and `docker stats` shows about 25% of CPU. What is the best explanation?

- a) The kernel kills the program, and Docker starts it again four times
- b) The program lacks memory and uses the disk in its place
- c) The program is idle, because it uses only 25% of what it may use
- d) The program reached its CPU limit, so it waits for its turn

## Question 12

`quiz-mid-12` · Difficulty: medium

The health check of `db` runs `pg_isready`, and `docker compose ps` shows `db` as `healthy`. This also proves that the tables that the API needs exist.

True or false?

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
