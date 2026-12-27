# Dockerfile Repair: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

```dockerfile
# practice/m09/dockerfile-repair/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONUNBUFFERED=1
WORKDIR /srv
COPY make_zones.py zones.txt ./
RUN python make_zones.py
COPY board.py check.py ./
# Only this folder belongs to the user of the program.
RUN mkdir /state && chown 10001:10001 /state
USER 10001:10001
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["python", "check.py"]
# The exec form lets CMD reach the program, and the stop signal too.
ENTRYPOINT ["python", "board.py"]
CMD ["--port", "8060"]
```

The eight comments, in the order of the lines:

1. **`FROM python:3.12-slim`.** The same Dockerfile can give another image next month. Add the digest.
2. **`ENV MAP_TOKEN=…`.** Everybody who has the image has the token, and no program reads it. Remove the line, and replace the token if it is real.
3. **`RUN cd /srv`.** The change of folder ends with that step. The files went to `/`, mixed with the system. Use `WORKDIR /srv`.
4. **`COPY . .`.** `pay.txt` and the Dockerfile enter, and each change in `board.py` prepares the zones again. Copy the four files by name, in two steps.
5. **`chmod 777 /state`.** Every process of the container can change the counts. Give the folder to the user of the board.
6. **`curl` in the health check.** The image does not have it, so the check fails even when the board is well. Use `check.py`.
7. **`ENTRYPOINT python board.py`.** The shell receives `--port 8060` and does not pass it on, so the board uses its default, 8000. The shell also keeps the stop signal. Use the list form.
8. **No `USER`.** The board runs as root. Add `USER 10001:10001` after the last step that needs root.

## Expected result

```text
$ python practice/check.py m09/dockerfile-repair --answer --run
Checking practice/m09/dockerfile-repair/answer/Dockerfile
Result: no problem found.
```

What the two containers answered here:

| Question | Before | After |
|---|---|---|
| Log | `board listens on port 8000` | `board listens on port 8060` |
| Folder and user | `/` and 0 | `/srv` and 10001 |
| Main process | `/bin/sh -c "python board.py" --port 8060` | `python board.py --port 8060` |
| Health | `exec: "curl": executable file not found in $PATH` | `healthy` |
| Exit code of the stop | 137 | 0 |

To finish, remove the images that you built, for example `docker image rm courier-board:1`.

## Decisions

**Look for defects that hide each other.** The health check had two reasons to fail: no `curl`, and nobody on port 8060. If you repair only the first, the state is still `unhealthy`, and it is easy to undo a correct change. The message of the check tells you that the reason is a new one.

**`ENTRYPOINT` with `CMD` is right here.** The board always runs the same program and receives an option. The defect was the form, not the choice.

**Rejected: installing `curl`.** It repairs the symptom with a new package to update. Python is already in the image.

**Rejected: writing the port inside `board.py`.** Requirement 5 asks for a choice, and the program already has the option.

## Extensions

1. `check.py` always asks port 8060. One way is to keep 8060 inside every container and choose the port of the machine with `--publish`. It needs no change, and is the best here. Another way is a variable that both programs read.
2. `docker history --no-trunc` shows the `ENV` line, and `docker inspect` shows the variable in the configuration of the image and of each container. Anybody who downloads the image can read it.
3. There is more than one good answer. The missing digest can wait a day: it does not break today's image. The token cannot wait, because you cannot take back an image that somebody already downloaded. Write down what you accepted and when you will repair it.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
