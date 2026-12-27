# Security & Operation Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review a stack by risk and defend a plan for updates, backup and limits

## Level

Senior. Allow 3 to 4 hours, and at least one of them for the writing.

## Prerequisites

[Container Security Review](../../modules/m07/security-review/README.md) and [Beyond One Machine](../../modules/m08/beyond-one-machine/README.md). You also use [Updating Pinned Images](../../modules/m07/updating-images/README.md), [Memory and CPU Limits](../../modules/m08/resource-limits/README.md), [Useful Logs](../../modules/m08/useful-logs/README.md) and [Database Credentials](../../modules/m06/database-credentials/README.md). The terminal is in the main folder of the guide.

## Scenario

A fictional food cooperative has used Stockyard 0.2.0 for two years, on one computer in the shop. It works, and nobody wants to touch it. A new coordinator asks you for a review before the busy months. Read this file, and do not start it:

```yaml
# practice/m09/security-and-operation-review/start/compose.yaml
# Read this file. Do not start it.
name: stock-coop

services:
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD: not-a-real-password-coop-7
    ports:
      - "5432:5432"
    volumes:
      - data:/var/lib/postgresql/data
    restart: always

  migrate:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    depends_on:
      - db
    # The database was not always ready.
    restart: always

  api:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      - "${STOCKYARD_PORT:-8080}:8080"
    depends_on:
      - db
    restart: always

  backup:
    image: postgres:17-alpine
    # Root, because the folder refused the file.
    user: "0:0"
    command: ["sh", "-c", "while sleep 86400; do pg_dump postgresql://stockyard:not-a-real-password-coop-7@db/stockyard > /backup/last.sql; done"]
    volumes:
      - data:/backup
    depends_on:
      - db
    restart: always

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

This is what you found out by talking to people:

1. The program of the till runs on the same computer and is the only one that calls the API.
2. The customers use the Wi-Fi of the shop, which is the same network as the computer.
3. Port 5432 was opened two years ago, for one afternoon, so that somebody could use a desktop client.
4. The backup runs every night. Nobody has ever restored it.
5. In November, the log of the API filled the disk, and the shop stopped for two hours.
6. The computer has 2 GB of memory. In October, a report on the same machine used all of it, and the database was killed.
7. The images were downloaded 14 months ago.
8. The shop is closed from 20:00 to 7:00. Losing one day of changes is annoying. Losing more means counting everything again, which takes two days.

## Requirements

The review, in a text of your own:

1. List the findings in order of risk. Each one says who can reach it or what triggers it, what the cooperative loses and the repair. Use the facts.
2. Write a plan of at most 250 words for the next three months: updates, backup with a tested restore, and limits. Each item has a date or a frequency, and a person who answers for it.
3. Say which risks you accept, and which fact would change your mind.

The repaired `compose.yaml`:

4. The network of the shop reaches nothing. Only the API has a port, on `127.0.0.1`. The API is on `front` and `back`, and the other services that need the database are only on `back`, which is internal.
5. No password is in the file. The database runs as user `70:70`, from the image with the digest that this guide uses.
6. Every container has the usual protections, and a log of at most 3 files of 10 MB.
7. Memory: 512 MB for `db`, 256 MB for `api` and `verify`, 128 MB for `migrate` and `backup`.
8. Order by conditions: `migrate` waits for a healthy database and runs once, without a restart policy; `api` waits for it to finish. `db` and `api` use `unless-stopped`.
9. `backup` and a new task, `verify`, use the folder `keeper`, with `scale: 0`. `backup` runs `backup.sh` and writes in the volume `backups`. `verify` runs `verify.sh`, reads that volume without being able to change it, needs a `tmpfs` at `/tmp` and has no network and no password.

## Getting started

Write the findings before you edit the file. For each line of `compose.yaml`, ask two questions: who can use this, and what happens on the worst day? Join lines with facts: a port alone is a detail, and a port together with the Wi-Fi of the customers is a finding.

Follow the backup with your finger: which volume does it write in, with which user, and what is lost together with it? Then read the two scripts that you receive. This one tests a backup:

```bash
# practice/m09/security-and-operation-review/start/keeper/verify.sh
# Restore the newest file in a temporary server, without a network, and count the items.
set -eu
file="$(ls -1 /backups/*.dump | sort | tail -n 1)"
initdb --pgdata /tmp/check --username stockyard --auth trust > /dev/null
pg_ctl --pgdata /tmp/check --options "-c listen_addresses='' -k /tmp" --log /tmp/log --wait start > /dev/null
createdb --host /tmp --username stockyard stockyard
pg_restore --host /tmp --username stockyard --dbname stockyard --exit-on-error "$file"
total="$(psql --host /tmp --username stockyard --tuples-only --no-align --command "SELECT count(*) FROM items")"
pg_ctl --pgdata /tmp/check --wait stop > /dev/null
echo "restored items: $total"
```

When your file is ready, create the password file and try it:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml up --build --detach --wait
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
```

## Check your work

```bash
python practice/check.py m09/security-and-operation-review
python practice/check.py m09/security-and-operation-review --run
```

The checker reads only the Compose file. At the start, it finds 49 problems, in no order of risk: that order is your work. With `--run`, it makes a backup, deletes all the items, restores the backup in the temporary server of `verify` and counts them.

It cannot judge the review or the plan, and it does not know that the backup stays on the same computer. Passing does not prove that the stack is secure. Use the rubric for the texts, and if you can, give the plan to somebody who does not program. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Order | The order of the lines, or everything is urgent | Exposure and data come before barriers inside the container | Each position has a fact, and you name the chain between findings |
| Backup | "There is a backup" | Another volume, and a tested restore | It says how much is lost, how long the return takes and where the second copy is |
| Limits | Numbers without a reason | They come from the 2 GB and from the two incidents | You explain why the database gets the largest share |
| Updates | "Update everything" | A frequency, a test and a way back | It separates a minor from a major version of the database |
| Honesty | It says that the system is now safe | Accepted risks are written down | It says who decides, and what fact reopens the decision |

## Extensions

1. The coordinator wants to see the stock on a phone, from home. Answer in one paragraph.
2. The disk of the computer breaks on a Wednesday at 15:00. Write the steps back to a working shop, with the time of each one. What is missing today?
3. The coordinator has money for only one more improvement. Which one do you choose, and why not the others?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
