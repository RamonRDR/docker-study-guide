# Mid-level Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** b) None, because no instruction copies the file that changed

The cache looks at the files that each `COPY` takes, not at the whole context. `tests` is in the context, but no instruction copies it, so every step is reused. With `COPY . .`, the same change would repeat that step and all the ones after it. The digest in `FROM` also stays the same, so the base does not change.

**Lesson:** [Using the Build Cache](../../../modules/m02/layer-cache/README.md), [Build Context and .dockerignore](../../../modules/m02/build-context/README.md)

## Question 2

**Answer:** `picking list`

In the shell form, Docker runs `/bin/sh -c "echo picking list"`. The word `urgent` replaces `CMD`, but it goes to the shell, which does not pass it to `echo`. So neither `for today` nor `urgent` appears. With `ENTRYPOINT ["echo", "picking", "list"]`, the output would be `picking list urgent`.

**Lesson:** [CMD and ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.md)

## Question 3

**Answer:** c) Only user 1000 may read the file, and the process is user 10001

The mode `-rw-------` lets only the owner, number 1000, read the file. The process has number 10001, and the kernel compares numbers, also in a bind mount. A read-only mount forbids writing, not reading. User 1000 needs no account in the image. And the lost capabilities do not matter here: a regular user has none in effect, with or without `--cap-drop ALL`.

**Lesson:** [Users and File Permissions](../../../modules/m03/file-permissions/README.md), [Bind Mounts for Development](../../../modules/m03/bind-mounts/README.md)

## Question 4

**Answer:** a) The address in `shop`, to `http://orders:5000`

Port 9000 belongs to the machine. Between services, the call goes straight to the container, which listens on 5000. "Connection refused" also shows that the name was found, so the network is right. Inside `shop`, `127.0.0.1` is `shop` itself. Publishing on every address would expose the service and would not change this call.

**Lesson:** [Several Services](../../../modules/m05/services-and-networks/README.md), [Diagnosing a Connection](../../../modules/m04/network-diagnosis/README.md)

## Question 5

**Answer:** True

`depends_on` acts when Compose starts the services. After that, nobody pauses or restarts `api` because `db` failed. The program needs a time limit for the connection, a clear answer to its clients and a new attempt later.

**Lesson:** [Startup Order and Readiness](../../../modules/m05/startup-order/README.md), [Connecting API and Database](../../../modules/m06/connecting-api-and-database/README.md)

## Question 6

**Answer:** `ready none`

Each `FROM` starts from zero. The final stage receives only what `COPY --from=build` brings, which is the file with `ready`. The `ENV` of the first stage stays there, so the program does not find `PRICE_LIST` and prints `none`. A variable that the program needs must be written in the last stage.

**Lesson:** [Multi-Stage Builds](../../../modules/m07/multi-stage-builds/README.md)

## Question 7

**Answer:** d) The same container started again, so it needs `docker compose up --detach`

`docker compose restart` stops and starts the container that exists, with the settings that it received when it was created. `docker compose up --detach` compares the container with the file and creates a new one. No build is needed, because the image did not change. The limit is a setting of the container and appears there even when the program uses little memory.

**Lesson:** [Rebuilding During Development](../../../modules/m05/rebuild-and-watch/README.md), [Memory and CPU Limits](../../../modules/m08/resource-limits/README.md)

## Question 8

**Answer:** a) The variable has an effect only when the data folder is empty

The image reads `POSTGRES_DB` only when it prepares an empty data folder. The volume already has files, so the variable is ignored without a warning, and `depot` is still there with its data. The new container did receive the variable. Create the database with SQL, or keep the old name. Deleting the volume would also delete a month of data.

**Lesson:** [PostgreSQL in a Container](../../../modules/m06/postgresql-container/README.md)

## Question 9

**Answer:** c) It applies the whole file, because the failure left nothing behind

The failure undid the whole transaction: the column and the record of the file disappeared together. So the corrected file is new for `migrate` and runs from its first statement. The rule against editing a migration is about files that were already applied. The option `--build` matters, because the SQL files travel inside the image.

**Lesson:** [Migrations and Seed Data](../../../modules/m06/migrations-and-seed-data/README.md)

## Question 10

**Answer:** b) The value of `{{.Image}}` in `docker inspect` of each container

`{{.Image}}` gives the identity of the image with which each container was created, calculated from its content. The tag in `docker ps` is only a name, and it can point to other content on each server. `docker image ls` shows where the tag points now: if it moved after the container was created, the container still uses the old image. Dates and sizes do not identify content.

**Lesson:** [Tags and Digests](../../../modules/m01/tags-and-digests/README.md), [Looking Inside](../../../modules/m01/exec-and-inspect/README.md)

## Question 11

**Answer:** d) The program reached its CPU limit, so it waits for its turn

With `cpus: 0.25`, the container receives a quarter of a second of processor for each second, so a job that needs 10 seconds of processor takes about four times longer. It waits; nobody kills it. The 25% is the limit itself, not a sign that the program is idle. A lack of memory would show another limit and, in the end, code 137.

**Lesson:** [Memory and CPU Limits](../../../modules/m08/resource-limits/README.md)

## Question 12

**Answer:** False

A health check proves only what its command asks. `pg_isready` asks whether the server accepts connections, and an empty server does. The tables come from the migration, so the API waits for that service with `service_completed_successfully`, not only for `db`.

**Lesson:** [Migrations and Seed Data](../../../modules/m06/migrations-and-seed-data/README.md), [Health Checks](../../../modules/m02/healthcheck/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
