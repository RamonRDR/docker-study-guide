# Security & Operation Review: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

This is one good answer. Yours can have another order, if the facts support it.

**The findings**

1. **Database on the Wi-Fi.** Any customer reaches port 5432, and the password is written in the file. Whoever has both controls all the data. Close the port, change the password and take it out of the file.
2. **API on the Wi-Fi.** It has no authentication, so any customer can change the stock without a password. Publish it on `127.0.0.1`: the till is on the same computer.
3. **The backup is in the volume of the database.** One wrong removal or one full disk takes both. It also writes only one file, so a bad night replaces the last good copy, and nobody has tested it. Use another volume, seven files and a restore every night.
4. **No memory limit.** It already stopped the database in October. Give each container a limit.
5. **Log without a limit.** It already stopped the shop in November. Limit it to 30 MB for each container.
6. **The backup runs as root in the folder of the database.** The comment shows why: root hid a problem of ownership. With its own volume, the reason disappears.
7. **Images of 14 months ago, without a digest.** Known flaws stay open, and the next download brings a change that nobody chose.
8. **`restart: always` in the migration, and no health check.** The task runs again without end, and hides the wait for the database. Use conditions.
9. **Writable files, capabilities and new privileges.** They only help somebody who is already inside. They cost a few lines, so close them in the same change.

**The plan**

"**Tonight, after 20:00.** We make a backup by hand and copy it to another computer. Then we close the two ports, change the password and start the repaired file. If something fails before 22:00, we go back to the old file with the ports closed. I answer for this.

**Every night at 21:00.** The computer makes a backup and tests it. If the test fails, the person who opens the shop receives a message. Every Friday, the coordinator takes the newest file to a computer in another building.

**First Monday of each month.** I update the digests, run the tests, and install the change after closing. The way back is the commit before it. A new major version of the database is a separate project, and we do not start it in the busy months.

**After two weeks.** I compare the memory in use with the limits, and correct the numbers."

**Accepted risks.** A broken disk can cost up to a week, because the copy leaves the building only on Fridays. This is more than the one day that the shop accepts, so the coordinator has to decide it, in writing. There is no HTTPS and no authentication, which is acceptable only while nobody outside the computer calls the API.

**The Compose file**

```yaml
# practice/m09/security-and-operation-review/answer/compose.yaml
name: stock-coop

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  # At most 30 MB of log for each container.
  logging:
    driver: json-file
    options:
      max-size: "10m"
      max-file: "3"

services:
  db:
    <<: *hardening
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    volumes:
      - data:/var/lib/postgresql/data
    tmpfs:
      - /tmp
      - /run/postgresql:uid=70,gid=70
    networks:
      - back
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard", "--dbname", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
    # The largest share: a database killed for memory stops the whole shop.
    mem_limit: 512m
    stop_grace_period: 30s
    restart: unless-stopped

  migrate:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    networks:
      - back
    depends_on:
      db:
        condition: service_healthy
    mem_limit: 128m

  api:
    <<: *hardening
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      # The program of the till runs on this machine. The Wi-Fi of the shop stays out.
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    tmpfs:
      - /tmp
    networks:
      - front
      - back
    depends_on:
      migrate:
        condition: service_completed_successfully
    mem_limit: 256m
    restart: unless-stopped

  # The scheduler of the machine starts these two every night with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "backup.sh"]
    scale: 0
    secrets:
      - db_password
    volumes:
      - backups:/backups
    networks:
      - back
    mem_limit: 128m

  verify:
    <<: *hardening
    build: ./keeper
    image: stock-coop-keeper:1
    command: ["sh", "verify.sh"]
    scale: 0
    # It needs only the file: no password, no database, no network.
    network_mode: none
    volumes:
      - backups:/backups:ro
    tmpfs:
      - /tmp
    mem_limit: 256m

networks:
  front:
  back:
    internal: true

volumes:
  data:
  backups:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

The script of the backup, which you received:

```bash
# practice/m09/security-and-operation-review/answer/keeper/backup.sh
# Save the database in a new file and keep the last seven.
set -eu
PGPASSWORD="$(cat /run/secrets/db_password)"
export PGPASSWORD
file="/backups/stock-$(date -u +%Y%m%d-%H%M%S).dump"
pg_dump --host db --username stockyard --format custom --file "$file.part" stockyard
# Only a complete file receives the final name.
mv "$file.part" "$file"
ls -1 /backups/*.dump | sort -r | tail -n +8 | xargs -r rm --
echo "backups kept: $(ls -1 /backups/*.dump | wc -l)"
```

## Expected result

```text
$ python practice/check.py m09/security-and-operation-review --answer --run
Checking practice/m09/security-and-operation-review/answer/compose.yaml
Result: no problem found.
```

The two tasks of the night, without the lines of Compose:

```text
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
backups kept: 1
$ docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
restored items: 2
```

To clean up:

```bash
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml down --volumes
docker image rm stock-coop-api:1 stock-coop-keeper:1
rm stockyard-postgresql/secrets/db_password.txt
```

## Decisions

**Why the memory comes before the old images.** A flaw in an image is a possible problem. The lack of memory is a fact with a date. After the two ports are closed, the known flaws are also harder to reach.

**The sum of the limits.** `db` and `api` together can use 768 MB. During the night, one task adds at most 256 MB. That leaves about half of the 2 GB for the system, the till and the report. A limit in the database does not protect it from the report, which runs outside Docker: the margin does.

**`verify` restores without a network.** If it could reach the real database, a wrong script could write there. Alone, it proves that the file is enough. It counts the items, and does not compare the quantities: a stronger test would also look at the date of the last change.

**Rejected: a loop with `sleep` for the schedule.** After each restart, it starts to count again, and nobody notices when it stops. The scheduler of the system has a fixed time and a result that somebody can check.

**Rejected: Kubernetes and a second server.** One shop, closed at night, accepts a short stop. The money is better spent on a copy in another place.

## Extensions

1. "Not by opening the port. Today, anybody who reaches the API can change the stock. To see it from home, we need a login, an encrypted connection and somebody who keeps both up to date. A cheaper first step: the computer sends a summary by email every night, and nobody from outside comes in."
2. For example: another computer with Docker, 1 hour if it exists; the repository and the images, 20 minutes; a new password file and an empty database, 10 minutes; the restore of the newest copy that is outside, 10 minutes; a check of some products on the shelf, 30 minutes. What is missing is the first and the fourth: nobody has chosen the computer, and the copy outside is from Friday. Measure these times in a rehearsal, because here they are only estimates.
3. A copy that leaves the building every night. It removes the largest accepted risk and costs little. Central logs and monitoring help to notice a failure, but they do not bring the stock back. A second computer helps only if the data reaches it.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
