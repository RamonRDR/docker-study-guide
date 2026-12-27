# Rebuilding During Development

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between restarting, recreating and rebuilding after each kind of change

## Prerequisites

[Overrides and Profiles](../overrides-and-profiles/README.md), and the terminal in the main folder of the repository.

## Concepts

You changed a file, and the program still behaves as before. Usually the change is in a place that your command does not read. Ask where the change lives:

| What changed | What it needs | Command |
|---|---|---|
| A file in a volume or a bind mount that the program reads only at the start | The same container, started again | `docker compose restart` |
| `compose.yaml` or `.env` | A new container from the same image | `docker compose up --detach` |
| The `Dockerfile` or a file that it copies | A new image and a new container | `docker compose up --build --detach` |

Each row does more than the one before. When in doubt, use the last one: with the cache, an image without changes is ready in a moment.

For work with many small changes, Compose can watch the files. The `develop` section says what to do when a path changes: `sync` copies the file into the running container, `sync+restart` copies and restarts, and `rebuild` builds a new image.

## Examples

The program in `practice/m05/rebuild-and-watch/example` prints one line at each start. Its three values live in three places: `VERSION` in `board.py`, `LIMIT` in `compose.yaml` and `SHELF` in the `Dockerfile`. Start it:

```bash
cd practice/m05/rebuild-and-watch/example
docker compose up --build --detach
docker compose logs
```

In `board.py`, change `VERSION = 1` to `VERSION = 2` and save. Try the smallest command first, and then the one of the table:

```bash
docker compose restart
docker compose logs
docker compose up --build --detach
docker compose logs
```

Read the `develop` section of the file. It has one rule for each kind of change:

```yaml
develop:
  watch:
    - action: sync+restart
      path: ./board.py
      target: /srv/board.py
    - action: rebuild
      path: ./Dockerfile
```

## Expected results

After `restart`, the same container printed its old line again, because the image still has the old file:

```text
board-1  | version 1, limit 10, shelf A1
board-1  | version 1, limit 10, shelf A1
```

After `up --build`, the container is new, and so is its log:

```text
board-1  | version 2, limit 10, shelf A1
```

## Common errors

Using `restart` after a change in `compose.yaml`: it starts the old container, with the old settings. Using `up` without `--build` after a change in the code: Compose sees an image that exists and says `Running`. Expecting `watch` to work with a service that has only `image`: it needs `build`, because the files come from there.

## Safety

`sync` writes inside the container, so the user of the container must own the file, and the filesystem cannot be read-only. That is why this example has `COPY --chown` and no `read_only`. Accept this only for development, for example in an override, and keep `read_only` in the main file of a real project. The [page about watch](https://docs.docker.com/compose/how-tos/file-watch/) lists the current requirements.

## Guided activity

Open a second terminal in the same folder and leave this command running there:

```text
docker compose watch
```

When it says `Watch enabled`, make these changes one at a time. Before each one, predict what `watch` will do and what line `docker compose logs` will end with:

1. In the `Dockerfile`, change `SHELF=A1` to `SHELF=B2`.
2. In `board.py`, change `VERSION = 2` to `VERSION = 3`.
3. In `compose.yaml`, change `LIMIT: "10"` to `LIMIT: "20"`.

Stop `watch` with Ctrl+C. Now predict all three values, and run:

```bash
docker compose up --detach
docker compose logs
```

One value goes back in time. Which one, and why? Compare with the [answer](../answers/README.md#rebuilding-during-development), which also restores the files.

## Summary

`restart` uses the same container, `up` creates a new one when the settings change, and `up --build` creates a new image too. `watch` automates the choice while you work, but a synchronized file is only in the container, not in the image.

## Navigation

[Guide](../../../README.md) · [Previous: Overrides and Profiles](../overrides-and-profiles/README.md) · [Next: Validating a Compose File](../validating-compose/README.md)
