# An Image for FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build a non-root FastAPI image from the hashed lock

## Prerequisites

[PostgreSQL in a Container](../postgresql-container/README.md), with the terminal in the main folder of the repository.

## Concepts

Version 0.1.0 used only the standard library. Version 0.2.0 uses three packages: FastAPI, the framework; Uvicorn, the server that receives the HTTP requests and calls the application; and psycopg, which talks to PostgreSQL. This changes four points of the image:

- **Two lists of packages.** `requirements.in` has the three that people chose. `requirements.txt` is the lock that a tool generated from it: every package, with version and hashes. People edit the first, and the image installs the second.
- **No compiler.** `psycopg[binary]` brings a compiled client for PostgreSQL, so the `slim` base is enough.
- **The command is the server.** `uvicorn app.main:app` means the object `app` in the file `app/main.py`. By default, Uvicorn [listens on 127.0.0.1](https://github.com/encode/uvicorn/blob/master/docs/settings.md), so the command needs `--host 0.0.0.0`.
- **The SQL files go too.** The same image starts the API and prepares the database, so it carries the `migrations` folder.

## Examples

Read the [Dockerfile](../../../stockyard-postgresql/Dockerfile) and build it. Then ask the image for its user, its files, its tools and its packages:

```bash
docker build --tag fastapi-demo:1 stockyard-postgresql
docker run --rm --cap-drop ALL fastapi-demo:1 id
docker run --rm --cap-drop ALL fastapi-demo:1 ls
docker run --rm --cap-drop ALL fastapi-demo:1 python -c "import shutil; print(shutil.which('gcc'), shutil.which('curl'))"
docker run --rm --cap-drop ALL fastapi-demo:1 pip list --no-cache-dir
```

## Expected results

A regular user, only the necessary files, and no compiler or `curl`. This is why the health check uses Python:

```text
uid=10001 gid=10001 groups=10001
app
migrations
requirements.txt
None None
```

`pip list` shows many more packages than the three of `requirements.in`. The others are their dependencies, and only the lock fixes their versions.

## Common errors

Editing `requirements.txt` by hand: the hashes stop matching; change `requirements.in` and generate the lock again. Using `--reload` in the command of the image: it watches the files to restart the server, and is only for development. "Could not import module": the name before the colon is not the path of the file, or the folder was not copied.

## Safety

The code and the packages belong to root, and the API runs as user 10001, so a flaw in the API cannot change them. The hashes prove that a package is the one in the lock, not that it is free of vulnerabilities: a lock also needs updates.

## Guided activity

The Dockerfile in `practice/m06/fastapi-image/start` has three mistakes. Read it first and try to find them. Then predict whether this build ends, and run it with the checker:

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/start/Dockerfile stockyard-postgresql
python practice/check.py m06/fastapi-image
```

```text
Checking practice/m06/fastapi-image/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: missing instruction: COPY migrations ./migrations
problem: missing instruction: CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
problem: remove this instruction: COPY requirements.in ./
problem: remove this instruction: RUN pip install --no-cache-dir --requirement requirements.in
Result: 6 problem(s).
```

Repair the file and run the checker with `--run`. Which file of the project stopped the first build? Which of the three mistakes would a build never show? Compare with the [answer](../answers/README.md#an-image-for-fastapi).

## Summary

The image of a FastAPI project installs the lock before the code, runs Uvicorn on `0.0.0.0` as a regular user and carries the SQL files. People edit `requirements.in`, and the image never uses it.

## Navigation

[Guide](../../../README.md) · [Previous: PostgreSQL in a Container](../postgresql-container/README.md) · [Next: Connecting API and Database](../connecting-api-and-database/README.md)
