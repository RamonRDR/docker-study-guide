# Senior Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** c) Keep `slim`, because the ready package saves more than 25 MB cost

Alpine uses musl, so the ready package does not fit, and the library must be compiled at each build. The team would pay in time, in tools to update and in a combination that the author does not test, to save 25 MB. A binary for glibc copied from a Debian image would not find its C library there. The full `3.12` image has a compiler, but on `slim` nothing needs one. A smaller size is not a proof of security.

**Lesson:** [Choosing a Base Image](../../../modules/m01/choosing-base-images/README.md)

## Question 2

**Answer:** a) 36 seconds, for three intervals and three timeouts

Three failures in a row are needed. Each one costs 10 seconds of waiting, counted from the end of the check before, and 2 seconds until the timeout: 3 x 12 = 36 seconds. One failure alone does not change the state. During this time the service receives requests, and Docker Engine does not restart it afterwards, so these numbers are a decision about how fast you want to know and how many false alarms you accept.

**Lesson:** [Health Checks](../../../modules/m02/healthcheck/README.md)

## Question 3

**Answer:** `[]`

An `ARG` written before `FROM` is outside every stage. It can be used in `FROM`, but the instructions of the stage do not see it, so `$RELEASE` is empty there, and the build does not stop. A line `ARG RELEASE` after `FROM` brings the value 7 into the stage, and the container would print `[7]`. An empty version in a running service often has this cause.

**Lesson:** [Build Time and Run Time](../../../modules/m03/build-args-and-runtime/README.md)

## Question 4

**Answer:** d) Create a normal network, and add only `prices` to it, besides `back`

`prices` needs two sides, so it joins two networks: `back` for the database and a normal one for the way out. `db` stays only on `back`. A container does not pass traffic between its networks, so `db` gains no route. Removing `internal: true`, or putting `db` on the new network, gives the database a way out. `ports` is for calls that come in, and the engine does not publish a port for a container that is only on an internal network.

**Lesson:** [Isolating Services](../../../modules/m04/isolating-services/README.md)

## Question 5

**Answer:** b) Only `LOG_LEVEL=debug`, because the service replaces the whole key

`<<: *app` brings the keys of the block, and a key written in the service takes the place of the whole key of the block. `environment` is one key, so its two names are not joined, and `ZONE` disappears without an error. The names would be joined between two files, such as `compose.yaml` and an override. `docker compose config` shows the result. Write `ZONE` again, or give the variables an anchor of their own.

**Lesson:** [Validating a Compose File](../../../modules/m05/validating-compose/README.md), [Overrides and Profiles](../../../modules/m05/overrides-and-profiles/README.md)

## Question 6

**Answer:** True

`read_only: true` closes the filesystem of the container, and the volume is mounted over it with writing allowed. The service needs that writing to work, so the attacker has it too. What protects the data is a backup outside the reach of the service, and a restore that you have tested.

**Lesson:** [Read-Only Containers and tmpfs](../../../modules/m03/tmpfs-and-read-only/README.md), [Volume Backup and Restore](../../../modules/m03/backup-and-restore/README.md)

## Question 7

**Answer:** d) Return to version 16, export the data and restore it into a new volume

The server refused to start, so the files are still in the format of version 16, and version 16 can read them. Go back to it, export the data with the backup tool of PostgreSQL and restore it into a new volume with version 17. The old volume stays untouched until you have compared the two. The image does not convert the files, so more starts do not help. The migrations rebuild the tables, not the rows. The message is about the format, not about the owner.

**Lesson:** [PostgreSQL in a Container](../../../modules/m06/postgresql-container/README.md), [Volume Backup and Restore](../../../modules/m03/backup-and-restore/README.md)

## Question 8

**Answer:** a) The log file of that container, which this command does not count

Without `max-size`, `json-file` grows without a limit, and `docker system df` does not count these logs. That explains the difference and also the eight months. The images, the build cache and the volumes, with or without a name, do appear in the command, so they cannot be the missing 184 GB. For the future, set `max-size` and `max-file`, and create the container again, because a restart keeps the old options.

**Lesson:** [Disk Usage and Pruning](../../../modules/m08/disk-usage/README.md), [Useful Logs](../../../modules/m08/useful-logs/README.md)

## Question 9

**Answer:** b) `db` publishes 5432 on every address, with a password easy to guess

Ask who can reach it and what they gain. Port 5432 has no address before it, so anyone on the office network can try the database, and the password is easy to guess: this exposes the data now. Remove the `ports` of `db`, and then change the password. A missing digest creates risk with time. The memory limit and the health check are about operation: useful, but nobody gains access through them.

**Lesson:** [Container Security Review](../../../modules/m07/security-review/README.md), [Publishing Ports](../../../modules/m04/publishing-ports/README.md)

## Question 10

**Answer:** `True False`

`RUN` comes before `USER`, so root creates the file and owns it. By default, other users can read it and cannot change it. User 10001 runs the program, so it reads the prices and cannot rewrite them. This is the arrangement that you want for code and fixed data. `chown` is only for the folders where the program really writes.

**Lesson:** [Running Without Root](../../../modules/m07/running-without-root/README.md), [Users and File Permissions](../../../modules/m03/file-permissions/README.md)

## Question 11

**Answer:** c) The stop is fast, with 143, but the order is still cut

With `--init`, a small program is PID 1 and passes the signal on. Python is now a normal process, and without a handler SIGTERM ends it at once, with code 143. The stop became fast, but the order is still cut, only sooner. To protect it, the worker needs a handler that finishes or returns the order, and the order should be saved in a transaction, because SIGKILL and a power failure give no warning.

**Lesson:** [Signals and PID 1](../../../modules/m02/signals-and-pid-one/README.md), [Exit Codes and States](../../../modules/m08/exit-codes-and-states/README.md)

## Question 12

**Answer:** d) Keep Compose, and add metrics with alerts for the team

Capacity, updates and recovery are inside what the users accept, so one machine is enough today. The need that nobody covers is to know about a failure before the customers do. An orchestrator would bring cost and knowledge to a problem that does not exist yet. Two copies on the same machine share its disk and its power. `restart: always` can start the service again, but it tells nobody and can hide the defect.

**Lesson:** [Beyond One Machine](../../../modules/m08/beyond-one-machine/README.md), [Restart Policies](../../../modules/m08/restart-policies/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
