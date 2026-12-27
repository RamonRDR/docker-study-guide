# Smaller Images: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

```dockerfile
# practice/m09/smaller-images/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py

# The next stage takes its files from here, so the build always runs this check.
FROM build AS check
COPY check_site.py ./
RUN python check_site.py

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY --from=check /srv/site ./site
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

**The table of evidence**, with Docker 29:

| What left | What it was for | Weight in the history | Proof |
|---|---|---|---|
| Large drawings in `work` | The print shop | 23.1 MB | `ls /srv` shows only `manual.py` and `site` |
| Markdown and Pygments | Creating the HTML | 11 MB | `import markdown` gives `ModuleNotFoundError` |
| Two scripts, the list of packages and the pages | The build | Less than 0.1 MB | The same `ls` |
| Deletion with `rm` | Hiding the first line | 8 kB more, not less | The line is no longer in the history |

## Expected result

```text
$ python practice/check.py m09/smaller-images --answer --run
Checking practice/m09/smaller-images/answer/Dockerfile
Result: no problem found.
```

The sizes on the machine where this project was written:

```text
IMAGE               DISK USAGE   CONTENT SIZE
workshop-manual:1        215MB         46.5MB
workshop-manual:2        178MB         43.4MB
```

With the broken link, the build stops:

```text
index.html: seals.html does not exist
ERROR: failed to build: failed to solve: process "/bin/sh -c python check_site.py" did not complete successfully: exit code: 1
```

**The paragraph for the workshop.** "The manual now carries only its pages and the program that shows them. The first download is 3 MB smaller, from 46 to 43, and it takes 37 MB less space on the computer. Most of what remains is the base that every program of this kind needs, and it is downloaded only once. The next versions of the manual will be small downloads."

To clean up:

```bash
docker image rm workshop-manual:1 workshop-manual:2
```

## Decisions

**The check is on the road to the final image.** The builder runs only the stages that the last one needs. With `COPY --from=build`, the stage `check` would stay in the file and never run, and the broken link would pass without a message. Copying from `check` costs nothing, because it has the same files.

**The compressed drawings weigh little.** They take 23 MB on the disk and much less in the download, because a drawing with two colors compresses well. That is why the two columns improved by such different amounts. Say both numbers, or you promise too much to somebody with slow internet.

**Rejected: joining everything in one `RUN` that also deletes.** It would remove `work` from the layers, but it breaks the cache, mixes four subjects in one line and leaves the packages.

**Rejected: building the site on the machine and copying it.** The Dockerfile would be shorter, but the result would depend on the packages of each person, and nobody would check the links.

## Extensions

1. Build only the first stage, and copy the folder out of a container that never starts:

```bash
docker build --target build --tag workshop-drawings:1 practice/m09/smaller-images/start
docker create --name drawings --cap-drop ALL workshop-drawings:1
docker cp drawings:/srv/work drawings
docker rm drawings
docker image rm workshop-drawings:1
```

The command uses the stage `build` of your repaired file. Delete the folder `drawings` at the end.

2. The site is only files, so an image of a small web server, without Python, would be enough. You would lose the program that the team knows and gain another base to follow and update. `python:3.12-alpine` is a smaller step: the server uses only the standard library, so it would probably work, but test it. Choose by who maintains it, not only by the size.
3. The installation of the packages comes from the cache, and `COPY pages`, the creation of the site and the check run again. In the final image, the base stays the same. The layers of `site` and `manual.py` come after it and are small, so the technician downloads some kilobytes.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
