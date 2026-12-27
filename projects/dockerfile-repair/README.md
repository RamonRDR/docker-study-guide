# Dockerfile Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find and fix every planted defect in a Dockerfile

## Level

Junior. Allow 1 to 2 hours.

## Prerequisites

[Reviewing a Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.md). You also use [CMD and ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.md), [Health Checks](../../modules/m02/healthcheck/README.md) and [Users and File Permissions](../../modules/m03/file-permissions/README.md). The terminal is in the main folder of the guide.

## Scenario

A fictional company of bicycle couriers has a board that counts the deliveries of each zone. Three people changed its Dockerfile over a year, each one to solve the problem of the day. The image builds, with two warnings that nobody reads. The board is `unhealthy` and answers on the wrong port.

```dockerfile
# practice/m09/dockerfile-repair/start/Dockerfile
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
ENV MAP_TOKEN=not-a-real-token-map-3
RUN cd /srv
COPY . .
RUN python make_zones.py
RUN mkdir /state && chmod 777 /state
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["curl", "--fail", "http://127.0.0.1:8060/up"]
ENTRYPOINT python board.py
CMD ["--port", "8060"]
```

There are eight defects, one for each reason to change something. You can see some of them at a glance, and others only make sense when you read two lines together.

## Requirements

1. Write a review comment for each defect: the line, the consequence and the fix. Do this before you use the checker.
2. The program, its data and its check live in `/srv`. Only `make_zones.py` and `zones.txt` come before the step that prepares the zones, and `board.py` and `check.py` come after it.
3. Files that the board does not use stay out of the image.
4. User and group 10001 run the board. They own `/state`, where the board writes, and nothing else.
5. Without arguments, the board listens on port 8060. A person can choose another port after the name of the image, without writing the whole command.
6. The health check uses `check.py`, with the same rhythm as today.
7. The board stops cleanly.
8. No instruction puts a token in the image.

## Getting started

Read the Dockerfile and `board.py` in `practice/m09/dockerfile-repair/start`, and write down what you predict: the working folder, the user, the port and the main process. Then ask the container:

```bash
docker build --tag courier-board:1 practice/m09/dockerfile-repair/start
docker run --detach --name board-1 --cap-drop ALL courier-board:1
docker logs board-1
docker exec board-1 pwd
docker exec board-1 id
docker exec board-1 ls -A
docker exec board-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
```

Wait about 20 seconds before you ask for the result of the health check:

```bash
docker inspect --format "{{(index .State.Health.Log 0).Output}}" board-1
docker rm --force board-1
```

Each answer that surprises you is evidence for a comment. Correct one defect at a time, build again, and see which answer changed.

## Check your work

Use the checker only when your eight comments are ready, because its messages give the answers:

```bash
python practice/check.py m09/dockerfile-repair
python practice/check.py m09/dockerfile-repair --run
```

At the start, it shows 14 lines for the eight defects: many of them need one instruction to go and another one to come. With `--run`, it builds the image, waits for a healthy board, checks the user and stops it.

It cannot read your comments, and it does not try another port or a delivery. Test these yourself, and compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Defects found | Fewer than six before the checker | Seven or eight | Eight, and which ones hide another |
| Comments | "Bad practice" | Line, consequence and fix | The consequence comes from an observation in the container |
| Permissions | `chmod 777`, or the user owns the code | Only `/state` belongs to the user | You show that a delivery is stored and that the code cannot change |
| Command | It works only with the default port | Another port works after the name of the image | You explain what the shell did with `--port 8060` |

## Extensions

1. Run the repaired image with `--port 8061`. The board answers, and the container becomes `unhealthy`. Why, and what would you change?
2. A colleague says that the token is no problem, because "it is only a variable, not a file". Show them two places where it appears.
3. Which of the eight defects would you still accept if the board had to go out in five minutes?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
