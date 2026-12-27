# Variables and .env Files

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Predict the final value of a variable and keep private values out of Git

## Prerequisites

[Startup Order and Readiness](../startup-order/README.md), and the terminal in the main folder of the repository.

## Concepts

Two different things are called variables in Compose, and most surprises come from mixing them.

- **Filling the file.** Before it does anything, Compose replaces each `${NAME}` in the Compose file. It looks first in your terminal, then in the file `.env` next to `compose.yaml`, and then uses the default after `:-`.
- **Filling the container.** The program receives only what the service gives it, by `environment` or by the files in `env_file`, plus the `ENV` of the image.

So a name in `.env` does not enter the container by itself. When the same name arrives in the container by several ways, the first of this list wins:

1. `docker compose run --env`, for one execution.
2. `environment` in the service.
3. `env_file` in the service.
4. `ENV` in the Dockerfile.

`${NAME:?message}` has no default: Compose stops and shows the message if the value is missing. Use it for values that nobody should guess. Docker's page about [precedence](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/) has every case.

## Examples

The program in `practice/m05/variables-and-env-files/example` prints four settings. They come from these four files, shortened:

```text
Dockerfile     ENV WAREHOUSE=north LOW_STOCK=10 LABEL_COLOR=gray
settings.env   LOW_STOCK=20
               LABEL_COLOR=blue
.env.example   WAREHOUSE=south
               LABEL_COLOR=green
               SUPPLIER_TOKEN=fake-token-1234
compose.yaml   env_file: settings.env
               LABEL_COLOR: ${LABEL_COLOR:-white}
               SUPPLIER_TOKEN: ${SUPPLIER_TOKEN:?copy .env.example to .env}
```

`.env.example` goes to Git and shows which names are needed. Each person copies it to `.env`, which stays on the machine. `config --quiet` only checks the file, so run it before and after the copy:

```bash
cd practice/m05/variables-and-env-files/example
docker compose config --quiet
cp .env.example .env
docker compose config --quiet
docker compose build --quiet
docker compose run --rm show
git check-ignore --verbose .env
```

## Expected results

The first command stops with this message, and after the copy it prints nothing:

```text
error while interpolating services.show.environment.SUPPLIER_TOKEN: required variable SUPPLIER_TOKEN is missing a value: copy .env.example to .env
```

The program prints:

```text
WAREHOUSE=north
LOW_STOCK=20
LABEL_COLOR=green
SUPPLIER_TOKEN: 15 characters
```

`LOW_STOCK` comes from `env_file`, which wins over the image. `LABEL_COLOR` comes from `.env`, through `environment`, which wins over `env_file`. `WAREHOUSE` is still `north`: `.env` says `south`, but no line of the Compose file uses it.

The last command names the line of `.gitignore` that keeps `.env` out of Git.

## Common errors

Putting a value in `.env` and expecting the program to see it: name it under `environment` too. Forgetting a variable set in the terminal hours ago: it wins over `.env`, without a warning. Creating `.gitignore` after the first commit: Git continues to follow a file that it already knows.

## Safety

`.env` keeps a value out of Git, but it is not a safe. The value is readable in the file, in `docker inspect` and in the output of `docker compose config`. `docker compose config --environment` also shows all the variables of your terminal, so do not paste these outputs in an issue. If a real password was ever in a commit, change the password: deleting the file does not remove it from the history.

## Guided activity

Write the four lines that you expect in each case. Case 1 sets a variable in the terminal and gives another one to a single execution. In Bash:

```bash
export LABEL_COLOR=red
docker compose run --rm --env LOW_STOCK=5 show
unset LABEL_COLOR
```

In PowerShell:

```powershell
$env:LABEL_COLOR = "red"
docker compose run --rm --env LOW_STOCK=5 show
Remove-Item Env:LABEL_COLOR
```

For case 2, delete the line `LABEL_COLOR=green` from your `.env`. Is the color now `blue`, `gray` or `white`? Run it:

```bash
docker compose run --rm show
```

For case 3, make the program print `WAREHOUSE=south` with one new line in `compose.yaml`, without writing `south` there. Compare with the [answer](../answers/README.md#variables-and-env-files).

## Summary

The terminal and `.env` fill the Compose file; `environment` and `env_file` fill the container. To predict a value, first resolve `${NAME}`, and then apply the order. Commit `.env.example`, never `.env`.

## Navigation

[Guide](../../../README.md) · [Previous: Startup Order and Readiness](../startup-order/README.md) · [Next: Overrides and Profiles](../overrides-and-profiles/README.md)
