# Environment Variables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Configure the same image for two uses with environment variables

## Prerequisites

[Reviewing a Dockerfile](../../m02/reviewing-a-dockerfile/README.md), with Docker running and the terminal in the main folder of the repository.

## Concepts

The shop and the training room need the same API with different data. Building one image for each would give you two packages to test. It is better to build once and pass what changes from outside, in environment variables: names with a text value that a process receives when it starts.

The value can come from two places:

- `ENV` in the Dockerfile gives a default to every container of the image.
- `--env` in `docker run`, or `environment` in Compose, gives a value to one container and wins over the default.

The values are fixed when the container is created. To change one, create another container. And a variable has an effect only if the program reads that exact name.

## Examples

The Stockyard image has the default `STOCKYARD_DB=/data/stockyard.db`. Build it under a name of this lesson and start it for two uses:

```bash
docker build --tag config-api:1 stockyard
docker run --detach --name config-shop --cap-drop ALL config-api:1
docker run --detach --name config-training --cap-drop ALL --env STOCKYARD_DB=/tmp/training.db config-api:1
```

Ask each process which file it uses, and then read the variables from outside:

```bash
docker exec config-shop python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker exec config-training python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" config-training
docker rm --force config-shop config-training
docker image rm config-api:1
```

## Expected results

One image, two configurations:

```text
/data/stockyard.db
/tmp/training.db
```

`docker inspect` lists all the variables, without entering the container. Only the ones of Stockyard:

```text
STOCKYARD_DB=/tmp/training.db
STOCKYARD_HOST=0.0.0.0
STOCKYARD_PORT=8080
```

## Common errors

Misspelling a name: the program does not know it and uses the default, usually without a warning. Putting `--env` after the image name: it becomes part of the command of the container. Changing `STOCKYARD_PORT` inside the container to free a port of the machine: the port of the machine is chosen in `ports`.

## Safety

Do not put passwords or tokens in environment variables of an image or a container. You have just seen that `docker inspect` shows every value, and programs often print their variables in error reports. M07 presents an alternative.

## Guided activity

The file `practice/m03/environment-variables/start/compose.yaml` should start a training API that stores its data in `/data/training.db`. Someone set two variables, and both are wrong. Read the `environment` block and predict what each one causes. Then run:

```bash
python practice/check.py m03/environment-variables
```

```text
Checking practice/m03/environment-variables/start/compose.yaml
problem: api: STOCKYARD_DB is not /data/training.db
problem: api: STOCKYARD_PORT is not 8080
Result: 2 problem(s).
```

Correct both lines, without deleting them, and run the checker with `--run`. Compare with the [answer](../answers/README.md#environment-variables).

## Summary

Build once and configure each container from outside. `ENV` gives the default, and `--env` or `environment` replaces it for one container. The names must match what the program reads, and the values are visible to anyone who can use the engine.

## Navigation

[Guide](../../../README.md) · [Next: Build Time and Run Time](../build-args-and-runtime/README.md)
