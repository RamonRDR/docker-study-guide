# M02: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Your First Dockerfile

The four instructions, after the `FROM` line:

```dockerfile
WORKDIR /srv
COPY low_stock.py .
USER 10001:10001
CMD ["python", "low_stock.py"]
```

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
docker run --rm --cap-drop ALL low-stock:1
docker image rm first-dockerfile:1 low-stock:1
```

The container prints the two items below 20:

```text
order BOLT-M8
order WASHER-M8
```

With `COPY` first, the file would go to the working folder of the base image, which is `/`. Then `WORKDIR` would move to `/srv`, and Python would not find `low_stock.py` there. An instruction affects only the ones that come after it. The complete file is [here](../../../practice/m02/first-dockerfile/answer/Dockerfile).

[Back to the lesson](../first-dockerfile/README.md)

## Build Context and .dockerignore

The repaired [file](../../../practice/m02/build-context/answer/.dockerignore):

```text
# Refuse everything, then let in only what the image needs.
*
!stock.py
```

```bash
docker build --tag context-clean:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-clean:1
docker image rm context-leak:1 context-clean:1
```

The container prints only `stock.py`. The Dockerfile is not in the image either: the build can read it, but `COPY` cannot take it.

If the lines change places, `*` is the last one that matches `stock.py`, so the program stays out, and the container fails because Python does not find it. If a new private file appears tomorrow, it stays out without any change, because the list says only what may enter. With a list of refusals, somebody would have to remember to add it.

[Back to the lesson](../build-context/README.md)

## Using the Build Cache

`install.py` reads only `dependencies.txt`. The repaired order:

```dockerfile
WORKDIR /srv
COPY install.py dependencies.txt ./
RUN python install.py
COPY app.py ./
USER 10001:10001
CMD ["python", "app.py"]
```

```bash
docker build --progress plain --tag cache-fixed:1 practice/m02/layer-cache/start
```

| Change | `COPY install.py …` | `RUN python install.py` | `COPY app.py ./` |
|---|---|---|---|
| Comment in `app.py` | `CACHED` | `CACHED` | Runs |
| Line in `dependencies.txt` | Runs | Runs, 5 seconds | Runs |

In the second change, `app.py` is the same, but its step comes after one that ran again. That is correct: the installation repeats exactly when the list changes. The complete file is [here](../../../practice/m02/layer-cache/answer/Dockerfile). To finish, undo your changes in `app.py` and `dependencies.txt`, and remove the images:

```bash
docker image rm cache-start:1 cache-fixed:1
```

[Back to the lesson](../layer-cache/README.md)

## Installing Python Dependencies

The repaired part, in the [complete file](../../../practice/m02/python-dependencies/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY report.py ./
```

```bash
docker build --tag pip-lock:1 practice/m02/python-dependencies/start
docker run --rm --cap-drop ALL pip-lock:1
```

```text
| sku     |   quantity |
|---------|------------|
| BOLT-M8 |         12 |
| NUT-M8  |         45 |
```

With the changed hash, the build fails and no image is created. pip shows what it expected and what it received, shortened here:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
    Expected sha256 00b0622e567335c8…
         Got        f0b0622e567335c8…
```

The old command would install without any complaint. That is the difference: the lock turns a silent change into an error that you can investigate. `pip-lock:1` still points to the good image, because a failed build does not move the tag. Remove it with:

```bash
docker image rm pip-lock:1
```

[Back to the lesson](../python-dependencies/README.md)

## CMD and ENTRYPOINT

The first container prints `[ SAMPLE ]`. The second one fails, because `NUT-M8` replaced the whole command and Docker looked for a program with that name:

```text
exec: "NUT-M8": executable file not found in $PATH
```

The program is always the same, so it goes to `ENTRYPOINT`. Only the code changes, so the sample goes to `CMD`:

```dockerfile
ENTRYPOINT ["python", "label.py"]
CMD ["SAMPLE"]
```

```bash
docker build --tag shelf-label:2 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL shelf-label:2
docker image rm which-command:1 shelf-label:1 shelf-label:2
```

```text
[ NUT-M8 ]
[ WASHER-M8 ]
[ SAMPLE ]
```

The complete file is [here](../../../practice/m02/cmd-and-entrypoint/answer/Dockerfile).

[Back to the lesson](../cmd-and-entrypoint/README.md)

## Signals and PID 1

The repaired [script](../../../practice/m02/signals-and-pid-one/answer/start.sh) changes one line:

```text
exec python worker.py
```

```bash
docker build --tag stock-worker:2 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-2 --cap-drop ALL stock-worker:2
docker exec worker-2 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-2
docker inspect --format "{{.State.ExitCode}}" worker-2
docker logs worker-2
docker rm worker-2
docker image rm stock-worker:1 stock-worker:2
```

PID 1 is Python, the stop takes less than a second, the exit code is 0, and the last message appears:

```text
['python', 'worker.py', '']
0
preparing
worker started
worker saved its work and stopped
```

The line `echo "finished"` would never appear. After `exec`, the shell no longer exists, so nobody is there to read the next line of the script.

[Back to the lesson](../signals-and-pid-one/README.md)

## Health Checks

`check.py` ends with 0 when the service answers at `/health`, and with 1 when there is no answer within 2 seconds or the answer is an error. The repaired line is in the [complete file](../../../practice/m02/healthcheck/answer/Dockerfile):

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
```

```bash
docker build --tag health-real:1 practice/m02/healthcheck/start
docker run --detach --name service-real --cap-drop ALL health-real:1
docker run --detach --name asleep-real --cap-drop ALL health-real:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-real:1 --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{(index .State.Health.Log 0).Output}}" asleep-real
```

After about 15 seconds, the last two commands show:

```text
asleep-real: Up 15 seconds (unhealthy)
service-real: Up 15 seconds (healthy)
no answer: <urlopen error [Errno 111] Connection refused>
```

The change needs three failures in a row, one every 2 seconds, after the 2 seconds in which they do not count: about 10 seconds with the time of each check. The container is still `Up`: the engine did not restart it.

Two seconds is good for a lesson, because you see the result soon. In production, every check starts a new process, so a longer interval, such as 10 to 30 seconds, is usually enough. Clean up:

```bash
docker stop service-weak service-real
docker rm --force service-weak asleep-weak service-real asleep-real
docker image rm health-weak:1 health-real:1
```

The two containers that sleep hold nothing to save, so `--force` is fine for them.

[Back to the lesson](../healthcheck/README.md)

## Reviewing a Dockerfile

1. **Pinning.** `FROM python:3.12-slim` can bring another image tomorrow, so two builds of the same commit can differ. Add the digest.
2. **Order.** `COPY service.py ./` comes before `RUN python load.py`, so each change in the code loads the data again. Copy the code after it.
3. **User.** `USER root` cancels the line above it, and a flaw in the service would give root in the container. The comment speaks of an old server, and this service only reads. Remove the line.
4. **Command.** `CMD python service.py` puts a shell as PID 1. The signal does not reach Python, and the stop takes 10 seconds and ends with 137. Use the list form.

The checker has five lines because `USER root` breaks two rules at once. The repaired file:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY load.py suppliers.csv ./
RUN python load.py
COPY service.py ./
USER 10001:10001
EXPOSE 9000
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9000', timeout=2)"]
CMD ["python", "service.py"]
```

`load.py` creates `suppliers.db` in `/srv`, a folder that `WORKDIR` created for root. With the regular user already active, the build stops with "unable to open database file". Root does the work of the build, and the regular user runs the service. Test and clean up:

```bash
docker build --tag supplier-service:2 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-2 --cap-drop ALL supplier-service:2
docker exec review-2 id
docker exec review-2 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9000').read().decode())"
docker stop review-2
docker inspect --format "{{.State.ExitCode}}" review-2
docker rm review-2
docker image rm supplier-service:1 supplier-service:2
```

Now the user is 10001, the service answers `2 suppliers`, the stop takes less than a second, and the exit code is 0. The complete file is [here](../../../practice/m02/reviewing-a-dockerfile/answer/Dockerfile).

[Back to the lesson](../reviewing-a-dockerfile/README.md)
