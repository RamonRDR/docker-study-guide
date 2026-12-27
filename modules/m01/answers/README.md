# M01: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Image and Container

The commands print `1`, `2`, `1` and `3`.

- The first container creates the file and counts one.
- `docker start` uses the same container, so the file is still in its layer and the count is two.
- `count-b` is a new container. It has an empty layer, so it starts at one.
- Back in `count-a`, the count goes on to three. What `count-b` did has no effect there.

A third container would print `1`, because the image never received the file. Clean up with:

```bash
docker rm count-a count-b
```

[Back to the lesson](../image-and-container/README.md)

## Container Lifecycle

1. `docker create`: `created`. Nothing runs yet.
2. The first `docker start`: `running`.
3. The second `docker start`: still `running`, without an error. The container is already in the state that you asked for, and no second process starts.
4. `docker wait`: `exited`. It prints `0`, because the program ended well.
5. `docker stop`: still `exited`, without an error. The exit code stays 0, because there was nothing to stop.
6. `docker start --attach`: `running` for 8 seconds, prints `done`, then `exited`.
7. `docker logs`: does not change the state. It shows `done` twice, because the same container ran twice and keeps one log.
8. `docker rm`: no state. The container, its layer and its log are gone.
9. The last `docker start`: the only error, "No such container: cycle".

[Back to the lesson](../container-lifecycle/README.md)

## Foreground and Detached

The first `docker logs` shows nothing, and the second one shows the last three orders. The program always worked. When the output does not go to a terminal, Python keeps the text in memory and writes it in large blocks, so the engine received nothing until the end.

The missing part is `-u`, which makes Python write at once. The variable `PYTHONUNBUFFERED=1` does the same, and the Dockerfile of Stockyard sets it. Remove the container and use the repaired command:

```bash
docker rm orders-quiet
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker rm orders-quiet
```

The report and the version are short tasks whose result you want to see: foreground, with `--rm`. The API is a service: detached, with a name, and `docker logs` when you need it.

[Back to the lesson](../foreground-and-detached/README.md)

## Looking Inside

Questions 1 and 3 are about the record of the engine, so `inspect` answers them. Questions 2 and 4 are about what exists and happens inside, so they need `exec`:

```bash
docker inspect --format "{{.State.StartedAt}}" shelf-web
docker exec shelf-web python --version
docker inspect --format "{{.Config.WorkingDir}}" shelf-web
docker exec shelf-web python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/').status)"
docker diff shelf-web
```

The answers are your start time, `Python 3.12.16`, `/srv` and `200`, and `docker diff` prints nothing. After the command that writes a file, it prints:

```text
C /tmp
A /tmp/fix.txt
```

That container is now different from every other container of the same image. Remove it; the stop takes about 10 seconds:

```bash
docker stop shelf-web
docker rm shelf-web
```

[Back to the lesson](../exec-and-inspect/README.md)

## Image Layers

The image does not show the file, but it has its size. `ls` lists only `prepare.py`, `show.py` and `stock.txt`, and the history has the 50 MB in the step before the `rm`:

```text
8.19kB    RUN /bin/sh -c rm supplier.bin # buildkit
50.1MB    RUN /bin/sh -c python prepare.py # buildkit
```

The repaired step creates and deletes the file before the layer is saved:

```dockerfile
RUN python prepare.py && rm supplier.bin
```

`&&` runs the second command only if the first one worked. Build, compare and remove both images:

```bash
docker build --tag layers-light:1 practice/m01/layers/start
docker image ls --filter "reference=layers-*"
docker image rm layers-heavy:1 layers-light:1
```

With Docker 29, without some columns:

```text
IMAGE            DISK USAGE   CONTENT SIZE
layers-heavy:1        278MB         93.3MB
layers-light:1        178MB         43.3MB
```

The content size is what travels in a download, compressed: 50 MB less. The disk usage also counts the files unpacked for use, so the difference there is the double. The complete file is [here](../../../practice/m01/layers/answer/Dockerfile).

[Back to the lesson](../layers/README.md)

## Tags and Digests

`tag-new` prints `True`, because the tag already pointed to the second image. `tag-old` prints `False`: a container keeps the image with which it was created, even if the tag moves later. The last command shows the same name with two identities. Your second value is different, and it is shortened here:

```text
tag-demo:stable sha256:df5f432ededef71d…
tag-demo:stable sha256:574b7ad4c2768d67…
```

So "it uses `tag-demo:stable`" is not enough to know what runs. The reference that always gives the first image has its digest: `python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76`. Clean up:

```bash
docker rm tag-old tag-change tag-new
docker image rm tag-demo:stable
```

[Back to the lesson](../tags-and-digests/README.md)

## Choosing a Base Image

About `python:latest`:

- **Origin:** good, it is an official image.
- **Support:** unknown from the file. Nobody can say which Python it is without looking at the registry on that day.
- **Compatibility:** good today, with glibc, but a new Python version can break a library without any change in your code.
- **Size:** bad. It is the full variant, hundreds of MB for a program that needs none of its tools.

The compiler has no use either: the program has nothing to compile, and the full variant already includes one. The repaired file starts with:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

The `RUN` line is gone, and the rest stays. The complete file is [here](../../../practice/m01/choosing-base-images/answer/Dockerfile). The container prints:

```text
BOLT-M8, shelf 4
Python 3.12
C library: glibc
```

[Back to the lesson](../choosing-base-images/README.md)

## Registries and Pull Limits

1. `docker.io`, `library`, `postgres`, `17-alpine`. It is an official image.
2. `docker.io`, `pyth0n`, `python`, `3.12-slim`. Check this one first: the owner is written with a zero and is not `library`. The rest of the name looks right, and that is the trick.
3. `registry.example.com`, `stockyard`, `labels`, `1.0`. The dot shows that the first part is a registry.
4. `localhost:5000`, no namespace, `labels`, `latest`. Here `5000` is the port of the registry, not a tag. `library` is filled in only for Docker Hub.

The last command fails with "No such image: stockyard/labels:latest". Neither command wrote a tag, so Docker used `latest`. The second `docker tag` also had no tag and created `latest`; the first one created only `1.0`. Remove the two names; the image stays, because `practice-python:3.12` still points to it:

```bash
docker image rm stockyard/labels:1.0 localhost:5000/labels
```

[Back to the lesson](../registries-and-pulls/README.md)
