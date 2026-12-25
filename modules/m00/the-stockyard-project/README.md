# The Stockyard Project

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find the API, the Dockerfile and the Compose file of Stockyard and say what each one does

## Prerequisites

[Your First Container](../first-container/README.md), Python 3.12 on the machine for the checker, and a copy of this repository made with `git clone` or downloaded as a ZIP file from GitHub. Open the terminal in the main folder of the repository.

## Concepts

Stockyard is the project of the whole guide: a small, fictional inventory API. Three files matter now, all in the `stockyard` folder:

- `app/server.py` is the **API**, the program. It answers `GET /health`, `GET /items` and `POST /items`, and keeps the items in a SQLite file.
- `Dockerfile` is the **recipe of the image**: what goes into the package and how the program starts.
- `compose.yaml` describes **how to run it**: which port to open, where to keep the data and which permissions to remove.

## Examples

Read the [Dockerfile](../../../stockyard/Dockerfile) from top to bottom. These are its main lines:

| Line | What it does |
|---|---|
| `FROM python:3.12-slim@sha256:…` | Starts from an image that already has Python |
| `COPY app ./app` | Puts the code of the API in the image |
| `USER 10001:10001` | Runs the program as a regular user, not as root |
| `CMD ["python", "-m", "app.server"]` | Says which process starts |

Now read [compose.yaml](../../../stockyard/compose.yaml). `build: .` points to the Dockerfile in the same folder, `ports` connects a port of the machine to a port of the container, and `volumes` keeps the `/data` folder outside the container. You will write files like these in M02 and M05. For now, it is enough to find what each one decides.

## Expected results

You can answer from the files, without running anything: the API listens on port 8080 inside the container, the user is 10001, and the data is in the `/data` folder, in the volume called `data`.

## Common errors

Looking for the port only in the code: Compose decides which port of the machine is used. Changing `server.py` and expecting a container that already exists to change: the image holds a copy, so it must be built again. Thinking that `compose.yaml` replaces the Dockerfile: one runs, the other builds.

## Safety

Edit only the files in the `start` folder of each exercise, and keep the ones in `stockyard` as they are. Without `--run`, the checker only reads your file. With `--run`, it also builds an image, starts a container without a network and removes both. Passing does not prove that an image is secure.

## Guided activity

Someone deleted two lines from a copy of the Dockerfile, `practice/m00/the-stockyard-project/start/Dockerfile`. Run the checker and read the two problems:

```bash
python practice/check.py m00/the-stockyard-project
```

```text
Checking practice/m00/the-stockyard-project/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY app ./app
Result: 2 problem(s).
```

Say what each missing line does, put both back in the right place and run the checker again. With Docker running, add `--run` to build the image and test it. Compare with the [answer](../answers/README.md#the-stockyard-project).

## Summary

The API is the program, the Dockerfile says how to package it, and the Compose file says how to run it. To answer a question about a project in containers, first ask which of the three decides.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Container](../first-container/README.md) · [Next: Running Stockyard](../running-stockyard/README.md)
