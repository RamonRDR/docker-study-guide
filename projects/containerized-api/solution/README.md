# Containerized API: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

```dockerfile
# practice/m09/containerized-api/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY toolshed ./toolshed

# The files stay with root, so the program can read them and cannot change them.
USER 10001:10001

# Without this address, the program listens only inside the container.
ENV TOOLSHED_HOST=0.0.0.0
EXPOSE 8070
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=3 CMD ["python", "-m", "toolshed.probe"]
CMD ["python", "-m", "toolshed"]
```

The other file refuses everything, lets the folder in and takes one file out again:

```text
# practice/m09/containerized-api/answer/.dockerignore
# Refuse everything, let the program in, and take its private file out again.
*
!toolshed
toolshed/members.csv
**/__pycache__
```

## Expected result

```text
$ python practice/check.py m09/containerized-api --answer --run
Checking practice/m09/containerized-api/answer/Dockerfile
Result: no problem found.
```

The same commands on the two images, on the machine where this project was written:

| What you ask | `toolshed:1` | `toolshed:2` |
|---|---|---|
| `curl` from the machine | `Recv failure: Connection reset by peer` | `{"drill": 2, "ladder": 1, "sander": 3}` |
| First line of the log | `toolshed listens on 127.0.0.1:8070` | `toolshed listens on 0.0.0.0:8070` |
| User | 0 | 10001 |
| `members.csv` in the image | Yes | No |
| Main process | `/bin/sh -c python -m toolshed` | `python -m toolshed` |
| `docker stop` | 10.2 seconds, code 137 | 0.2 seconds, code 0 |

Remove what you created:

```bash
docker rm --force toolshed-2
docker image rm toolshed:1 toolshed:2
```

## Decisions

**The address is a decision of the image.** The default `127.0.0.1` is good on the volunteer's machine. In a container, it makes the program answer only itself. The health check would still pass, because it runs inside. The variable changes the address without touching the code.

**The order in `.dockerignore`.** The last line that matches decides. With `toolshed/members.csv` before `!toolshed`, the phones would enter again. Moving the file out of the folder is better still, but the volunteer's program is not yours to rearrange, so you tell them about it.

**The files stay with root.** Every user can read them, which is all that the program needs.

**Rejected: `COPY . .` with a good `.dockerignore`.** Today the result is the same. The two files protect each other: if somebody weakens one of them, the tests and the notes still stay out.

**Rejected: `ENTRYPOINT`.** Toolshed is a service that receives no arguments. With only `CMD`, a person can replace the command to look inside.

## Extensions

1. It works, also after a loan. The program reads its files and keeps the loans in memory. That is a good reason to use `--read-only` on the computer of the shed.
2. Only the left side changes: `--publish 127.0.0.1:9000:8070`. The program, the health check and `EXPOSE` continue with 8070. Nobody needs a new image to choose a port of the machine.
3. The ladder is free again, because the loan existed only in the memory of the old container. The program needs to write the loans in a file or a database, in a volume. Until then, tell the shed that each restart forgets the loans. The next project, [Persistent Stock Data](../../persistent-stock-data/README.md), is about this.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
