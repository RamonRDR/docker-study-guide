# M07: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## What Containers Isolate

- `hostname`: different. Each container has its own name, the start of its ID.
- `/proc/uptime`: almost the same. It is the time since the kernel started, not since the container started, and only the moment between the two commands changes it.
- `/proc/meminfo`: the same. It shows the memory of the whole machine, or of the virtual machine in Docker Desktop. M08 sets a limit.

The three requests:

1. No. The group does not separate reading from controlling, so it would give root on a server that others use. Send the logs to a place that the person can read.
2. No. Through the socket, the tool can create containers, and a flaw in it becomes a flaw in the machine. Look for a tool that receives the data in another way, or treat it as a program with root and decide with the people responsible for the server.
3. Not on a machine that matters. The program talks to the shared kernel all the time, and it can also use all the memory and CPU. A separate virtual machine, without your files, is a stronger barrier.

[Back to the lesson](../what-containers-isolate/README.md)

## Running Without Root

The repaired part, in the [complete file](../../../practice/m07/running-without-root/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY watcher.py ./
USER 10001:10001
CMD ["python", "watcher.py"]
```

| Container | User and group | Can change the code? | Why |
|---|---|---|---|
| `watch-2` | 10001 and 10001 | No | It uses the `USER` of the image |
| `watch-3` | 0 and 0 | Yes | The option wins, and root owns the file |
| `watch-4` | 20002 and 0 | No | The number needs no account; without a group, the group is 0 |
| `watch-5` | It does not start | | The name has no account in this image |

The last one gives an error of the engine, "unable to find user keeper: no matching entries in passwd file", and leaves a container in the state `created`. `watch-3` is the important one: even without capabilities, root can change every file that belongs to root. Check and clean up:

```bash
docker logs watch-3
docker top watch-3
docker logs watch-4
docker top watch-2
docker rm --force watch-2 watch-3 watch-4 watch-5
docker image rm root-watcher:1 root-watcher:2
```

[Back to the lesson](../running-without-root/README.md)

## Multi-Stage Builds

Below, `python:3.12-slim@…` takes the place of the full reference with the digest, which is the same in both stages. The [complete file](../../../practice/m07/multi-stage-builds/answer/Dockerfile) has it:

```text
FROM python:3.12-slim@… AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY locale ./locale
RUN pybabel compile --directory locale

FROM python:3.12-slim@…
WORKDIR /srv
COPY --from=build /srv/locale ./locale
COPY label.py ./
USER 10001:10001
CMD ["python", "label.py"]
```

```bash
docker build --tag staged-labels:2 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:2
docker run --rm --cap-drop ALL staged-labels:2 python -c "import babel"
docker image ls --filter "reference=staged-labels"
docker image rm staged-labels:1 staged-labels:2
```

The labels are the same, and `import babel` ends with `ModuleNotFoundError`. With Docker 29 and without some columns, the sizes are close to these:

```text
IMAGE             DISK USAGE   CONTENT SIZE
staged-labels:1        239MB         57.7MB
staged-labels:2        178MB         43.4MB
```

The download loses about 14 MB, the compressed size of Babel. The disk usage loses more, about 61 MB, because it counts the compressed and the unpacked files. What stays is almost all the base image.

With `COPY locale ./locale` in the last stage, the build works, but the image receives only the text file of your machine. `label.py` does not find the converted file and stops with `FileNotFoundError`. To build only the first stage, for example to look inside it, use `--target build`.

[Back to the lesson](../multi-stage-builds/README.md)

## Dropping Privileges

The tests give:

```text
10001 writes
PermissionError: [Errno 13] Permission denied: '/data/test'
port 8080 opens
```

- **Root, to write in `/data`: false.** The image gives `/data` to user 10001, who can write. Root without capabilities cannot, because the folder is not its own.
- **`DAC_OVERRIDE`: true, but only because of the first exception.** Somebody chose root, it failed, and they added power to hide the failure. Without root, the reason disappears.
- **`NET_BIND_SERVICE`: false.** It is about ports below 1024, and the API uses 8080. To answer on port 80 of the machine, you would publish `127.0.0.1:80:8080`, and the container would not change.

The repaired part, in the [complete file](../../../practice/m07/dropping-privileges/answer/compose.yaml):

```yaml
user: "10001:10001"
read_only: true
cap_drop:
  - ALL
security_opt:
  - no-new-privileges:true
```

`user` repeats what the image already says, so that nobody needs to open the Dockerfile to know it. Remove the image:

```bash
docker image rm exception-api:1
```

[Back to the lesson](../dropping-privileges/README.md)

## Secrets During the Build

Both statements are true, and the image still has the token. `ls` shows only `fetch_prices.py` and `prices.csv`, and the history shows the name of the file and not its content. But the layer of the `COPY` was finished before the `rm`, and the search says:

```text
found in a layer
places with the text: 1
```

The repaired part, in the [complete file](../../../practice/m07/build-secrets/answer/Dockerfile):

```dockerfile
COPY fetch_prices.py ./
RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
```

```bash
docker build --secret id=feed_token,src=practice/m07/build-secrets/start/feed_token.txt --tag feed-secret:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-secret:1
docker image save --output practice/m07/build-secrets/feed-secret.tar feed-secret:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-secret.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-secret.tar
docker image rm feed-arg:1 feed-copy:1 feed-secret:1
```

The prices are in the image, and the token is not:

```text
BOLT-M8,0.40
NUT-M8,0.10
places with the text: 0
```

The search looks for the exact text. It would not see a token that a command had encoded or compressed inside another file, so also read what the command writes.

[Back to the lesson](../build-secrets/README.md)

## Updating Pinned Images

One good order. Another one can be right if you can defend it:

1. **DEMO-004, now.** It is only "medium", but anyone on the internet reaches it. The correction is in the lock of the packages, not in the base image, so it is a separate change.
2. **DEMO-002, now.** The service uses it, and the new digest corrects it.
3. **DEMO-005, together with DEMO-002.** Alone, it would not justify a change, but it comes with the same digest.
4. **DEMO-003, with the next update.** The compiler is not in the image that you ship. It still runs in your build, so do not forget it.
5. **DEMO-001, accept and review on a date.** It is the only "critical", but there is no correction and the service never uses the package. Write that down, look again in two weeks, for example, and see if the package can leave the image.

The repaired [Dockerfile](../../../practice/m07/updating-images/answer/Dockerfile) changes two lines, one in each stage. Test it:

```bash
docker build --tag price-board:2 practice/m07/updating-images/start
docker run --rm --cap-drop ALL price-board:2
docker image rm price-board:2
```

```text
BOLT-M8 0.40
NUT-M8 0.10
python 3.12.16
```

A commit message that helps the next person says what, why and how it was tested:

```text
build: update the Python base image to 3.12.16

Corrects DEMO-002 and DEMO-005. Both stages use the new digest.
Tested: the image builds, and the board prints the same prices.
```

[Back to the lesson](../updating-images/README.md)

## Container Security Review

The chain: the port is open to the network, `/debug` answers without a token and prints every variable, and the token is a variable. Any person on the same network reads the token with one request, and then the notes. This is why the test printed `True`.

The order:

1. **Port on every address.** The whole network reaches the service. Publish it on `127.0.0.1`. One line breaks the chain, so it comes first.
2. **`/debug` prints the variables.** Whoever reaches the port gets the token. Remove the address from `service.py`.
3. **Token written in `compose.yaml`.** Whoever reads the repository or uses the engine has it. Create a new token, in a secret file outside Git. The old one is known forever.
4. **`COPY . .`.** Whoever receives the image has the Compose file, and tomorrow also `admin_token.txt`. Copy only `service.py`.
5. **No `USER`.** Only somebody who already entered through another flaw gains from it: root. Write `USER 10001:10001`.
6. **No `no-new-privileges`.** The same person could become root again through a setuid file.
7. **No `read_only`.** The same person could change the files of the service. It writes nothing, so close everything.
8. **No health check.** This is not a security risk, but an operation defect. It goes last, or in another change.

Items 5 to 7 can change places, and so can 2 and 3. What matters is that the exposed data comes before the barriers inside the container. The digest and `cap_drop` were already right, and a good review says that too. The repaired [Compose file](../../../practice/m07/security-review/answer/compose.yaml), [Dockerfile](../../../practice/m07/security-review/answer/Dockerfile) and [service](../../../practice/m07/security-review/answer/service.py) leave item 8 open on purpose. Check the result:

```bash
python practice/check.py m07/security-review --run
```

```text
Checking practice/m07/security-review/start/compose.yaml
Result: no problem found.
```

[Back to the lesson](../security-review/README.md)
