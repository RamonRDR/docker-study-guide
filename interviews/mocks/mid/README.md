# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Mid-level

**How to use.** Reserve 45 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-mid` · Difficulty: medium

## Stage 1: Opening (4 minutes)

Tell me about a change that you made to an image or to a Compose file and that made the life of the team better. How did you know that it was better?

## Stage 2: Concepts (9 minutes)

Answer each question in about three minutes. One: a build needs a token to download a package, and the running API needs a database password. Where do you put each one, and where do you never put them? Two: you update the API while the database keeps running. What survives when Compose replaces a container, and what is lost? Three: what does a digest guarantee, and what does it not guarantee?

## Stage 3: Reviewing a Compose file (10 minutes)

A colleague opens a pull request with this file for a parcel tracker. They say: "both containers start, but the API cannot find the database". Find that cause first. Then review the rest, and order what you found.

```yaml
services:
  tracker:
    build: .
    ports:
      - "8200:8200"
    environment:
      DB_HOST: localhost
      DB_PASSWORD: not-a-real-password
    depends_on:
      - db
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: not-a-real-password
    ports:
      - "5432:5432"
```

## Stage 4: A container keeps restarting (12 minutes)

Yesterday the team released a version of `courier` whose image no longer runs as root. Today it restarts all the time. It writes a list of parcels in `/data`, in a named volume that has been in use for months. Read the outputs. Say what you discard, what the cause is, how you repair it without losing the list, and what you change so that it does not happen again.

```text
$ docker compose ps --all --format "{{.Service}}: {{.Status}}"
courier: Restarting (1) 4 seconds ago

$ docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" parcels-courier-1
false 214

$ docker compose logs --tail 1 courier
courier-1  | PermissionError: [Errno 13] Permission denied: '/data/outbox.log'

$ docker compose run --rm courier id
uid=10001 gid=10001 groups=10001

$ docker compose run --rm courier ls -ln /data
total 52
-rw-r--r-- 1 0 0 51204 Dec 26 18:02 outbox.log
```

## Stage 5: A slow build (6 minutes)

Each small change in the code of an API takes six minutes to build, and the image has 1.2 GB. You have one afternoon. What do you look at, in which order, and how do you show the result?

## Stage 6: A situation at work (4 minutes)

A release is planned for today. A colleague with more experience than you says: "just add `--privileged` for now, and we remove it next week". What do you say and do?

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
