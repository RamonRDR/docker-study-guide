# M08: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Exit Codes and States

| Container | State | Code | Next check |
|---|---|---|---|
| `code-a` | `created` | 126 | The file exists, but it is not a program: correct the command |
| `code-b` | `exited` | 3 | The log, which says `2 items missing`; only this program knows what 3 means |
| `code-c` | `exited` | 137 | `OOMKilled` is `false`, so it was the `docker stop` |
| `code-d` | `created` | 125 | The message: the network does not exist |

The 125 of `code-d` is the code of the `docker run` command, so it appears in the terminal. The record of the container can have another number: with Docker 29.10, it is 128. The text in `State.Error` is the same.

In `code-c`, `sleep` was PID 1 and ignored SIGTERM, so the engine used SIGKILL after 10 seconds. In `code-stop`, `--init` was PID 1 and `sleep` was a normal process, which SIGTERM ends at once.

In the last case, check `OOMKilled` first, because the memory limit is the most common reason for a SIGKILL that nobody asked for. If it is `false`, look for a person or a tool that used `docker kill` or `docker rm --force`, or a lack of memory in the whole machine. The command for the check, on `code-c`, and the cleanup:

```bash
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" code-c
docker rm code-ok code-error code-missing code-stop code-a code-b code-c code-d
```

```text
137 false
```

[Back to the lesson](../exit-codes-and-states/README.md)

## Useful Logs

The variable `LOG_FILE` sends the lines to `/tmp/orders.log`, inside the container. This command shows them, while the container is running:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml exec orders tail -n 2 /tmp/orders.log
```

`/tmp` is a `tmpfs`, so the file disappears even with a simple stop. The log would be lost exactly when a failure ends the container. The repaired service has no `environment` block, and has this one:

```yaml
    logging:
      driver: json-file
      options:
        # At most 3 files of 1 MB: the oldest one is deleted.
        max-size: "1m"
        max-file: "3"
```

The log uses about 3 MB at most. Start the project again and wait about six seconds. In Bash, `grep` keeps the lines with a word:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | grep WARNING
```

In PowerShell:

```powershell
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | Select-String WARNING
```

```text
orders-1  | WARNING order 5 waits: BOLT-M8 is out of stock
```

The level at the start of each line is what makes this search possible. The complete file is [here](../../../practice/m08/useful-logs/answer/compose.yaml). Clean up:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml down
docker image rm log-orders:1 useful-logs-orders:1
```

[Back to the lesson](../useful-logs/README.md)

## Memory and CPU Limits

`limit-list` prints nothing and ends with 137, and `limit-stream` prints `1000000 labels` and ends with 0. The list needs more than 100 MB, and the second version keeps only one label in memory. Confirm with:

```bash
docker ps --all --filter name=limit- --format "{{.Names}}: {{.Status}}"
```

```text
limit-child: Exited (0) 5 seconds ago
limit-stream: Exited (0) 6 seconds ago
limit-list: Exited (137) 7 seconds ago
limit-memory: Exited (137) 25 seconds ago
```

Change the program. With a higher limit, the first version works today and fails again when the shop has two million labels. Raise the limit when the need is real and has a known maximum.

The third case prints `helper ended with -9`, and `docker inspect` shows:

```text
0 true
```

The kernel killed the helper, not the main process, which continued and ended well. For Python, `-9` means that signal 9 ended the helper. So the exit code alone can hide a lack of memory: read both fields. This is the result on the Linux machine of this lesson. Clean up:

```bash
docker rm limit-memory limit-list limit-stream limit-child
```

[Back to the lesson](../resource-limits/README.md)

## Restart Policies

The number in parentheses is the exit code. The logs, shortened:

```text
api: Restarting (1) 1 second ago
prepare: Restarting (0) 1 second ago

prepare-1  | database ready
prepare-1  | database ready
api-1      | ValueError: invalid literal for int() with base 10: '8080/tcp'
```

- `prepare` ends with 0. Nothing is wrong with it: the task finished, and `always` started it again, without end.
- `api` ends with 1. `STOCKYARD_PORT` has the value `8080/tcp`, which Python cannot turn into a number. This is the hidden defect, and no number of restarts repairs it.

The repaired lines, the first in `prepare` and the others in `api`:

```yaml
    restart: on-failure:3

    environment:
      STOCKYARD_PORT: "8080"
    restart: unless-stopped
    depends_on:
      prepare:
        condition: service_completed_successfully
```

The condition is possible only now: with `always`, the task never stays finished. `unless-stopped` is better than `always` here, because an API that you stopped on purpose should not come back when the machine starts. The complete file is [here](../../../practice/m08/restart-policies/answer/compose.yaml). The checker removes what it starts. Check that nothing of your test is left:

```bash
docker ps --all --filter name=restart-policies
docker image ls stockyard-practice:m08-restart
```

Both lists show only the header. If the image `stockyard-practice:m08-restart` is still there, remove it with `docker image rm`.

[Back to the lesson](../restart-policies/README.md)

## Disk Usage and Pruning

1. Nothing. The stopped container `disk-catalog` still uses the image, so the image is in use.
2. The two containers, with their logs and with the 20 MB of `/tmp/export.csv`. If someone needed that file, it is gone.
3. The image `disk-catalog:1`. No container uses it now. `practice-python:3.12` stays, because it does not have the label.
4. Nothing. Both volumes have names, and without `--all` only volumes without a name are removed.

The filter `label!=` excludes a label. Two filters together must both be true. The [page of the command](https://docs.docker.com/reference/cli/docker/volume/prune/) explains the combinations:

```bash
docker volume prune --all --filter label=disk.lesson=m08 --filter label!=disk.keep
docker volume ls --filter label=disk.lesson=m08
```

```text
Deleted Volumes:
disk-scratch

Total reclaimed space: 0B
DRIVER    VOLUME NAME
local     disk-orders
```

For one volume, `docker volume rm disk-scratch` is simpler and safer; the filter is worth it when there are many. This lesson ends, so remove the last one by name:

```bash
docker volume rm disk-orders
```

[Back to the lesson](../disk-usage/README.md)

## Debugging a Broken Stack

1. **The name of the database.** `migrate` has `DB_NAME: stock`. The API has no such variable, so it uses the default, `stockyard`, which is also the name in `db`. Write `DB_NAME: stockyard`. Now `migrate` ends with 0, and the API starts, but the call still fails. After a few seconds:

```text
api: Exited (137) 11 seconds ago
db: Up 24 seconds (healthy)
migrate: Exited (0) 15 seconds ago
```

2. **The memory limit.** Code 137 and an empty log ask for one more check, `docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" broken-stack-api-1`. It shows `true 3`: the kernel killed the API before it wrote a line, and the policy tried 3 more times. The file has `mem_limit: 24m`, and `docker stats` shows that the healthy API uses about 43 MB. Write `128m` in `mem_limit` and in `memswap_limit`. Now the API is healthy, and the call fails in another way:

```text
curl: (56) Recv failure: Connection reset by peer
```

3. **The published port.** The health check runs inside, so the process is fine, and the problem is between the machine and the container. `docker compose ps` shows `127.0.0.1:8080->8000/tcp`, and the log of the API says that it listens on 8080. Write 8080 as the port of the container.

The three causes gave three different symptoms, each visible only after the one before was repaired. Confirm with the same command, from the main folder:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml up --build --detach --wait
curl http://127.0.0.1:8080/health
```

It prints `{"status":"ok"}`. The complete file is [here](../../../practice/m08/debugging-a-broken-stack/answer/compose.yaml). Clean up:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml down --volumes
docker image rm stockyard-practice:m08-debug
rm stockyard-postgresql/secrets/db_password.txt
```

[Back to the lesson](../debugging-a-broken-stack/README.md)

## Beyond One Machine

The complete log, on the machine of this lesson:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
client-1  | no answer, 16.4 seconds after the last line
client-1  | answer, 0.2 seconds after the last line
client-1  | no answer, 11.3 seconds after the last line
client-1  | answer, 0.8 seconds after the last line
```

- **The stop of one copy.** One call failed, because it went to the copy that was stopping, and the next one found the other copy. Your client may not notice anything.
- **The update of both.** The interruption is about the same as with one copy. Compose replaced both at the same time, so for a moment there was none. An orchestrator replaces one and waits for it to be healthy before it touches the next.

The cases:

1. Compose is enough: one shop, with time every night for an update. What is missing first is a backup on another machine, with a tested restore.
2. It is not enough. The loss of the machine, and even each update, would stop the payments. It needs several machines and an orchestrator or a managed service, and a database that also survives the loss of a machine. HTTPS and authentication come before everything.
3. Compose is enough. The size is not the problem: alerts are missing. An orchestrator would also fail in silence for five days.

Clean up and go back to the main folder:

```bash
docker compose down
docker image rm stockyard-practice:m08-beyond beyond-client:1
cd ../../../..
```

[Back to the lesson](../beyond-one-machine/README.md)
