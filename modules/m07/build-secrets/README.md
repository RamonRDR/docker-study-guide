# Secrets During the Build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use a build secret and prove that it is not in any layer or in the history

## Prerequisites

[Dropping Privileges](../dropping-privileges/README.md), Python 3.12 on the machine, and the terminal in the main folder of the repository.

## Concepts

Sometimes a build needs a token, for example to download from a private package server. The running program does not need it. The problem is that a build remembers almost everything:

| How the token enters | Where it stays |
|---|---|
| `ARG` and `--build-arg` | In the history of the image |
| `COPY` and a later `rm` | In the layer of the `COPY` |
| `RUN --mount=type=secret` | Nowhere, if the command does not write it |

A [build secret](https://docs.docker.com/build/building/secrets/) is a file lent to one `RUN`. The command reads it at `/run/secrets/` plus its `id`, and the file is not saved with the layer. You say where it comes from with `--secret id=…,src=…`. It is different from the Compose secret of M06, which a container receives when it runs.

## Examples

`fetch_prices.py` stands in for a private download: it refuses to work without a token, and never uses the network. In the example, the token is an `ARG`. The token is fictional:

```bash
docker build --build-arg FEED_TOKEN=not-a-real-token-shelf-42 --tag feed-arg:1 practice/m07/build-secrets/example
docker history --no-trunc --format "{{.CreatedBy}}" feed-arg:1
```

The history covers only the instructions. To search everything, save the image as a file and give it to [search.py](../../../practice/m07/build-secrets/search.py), a short program of this lesson that opens the settings and each layer:

```bash
docker image save --output practice/m07/build-secrets/feed-arg.tar feed-arg:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-arg.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-arg.tar
```

## Expected results

Two lines of the history, and the result of the search:

```text
RUN |1 FEED_TOKEN=not-a-real-token-shelf-42 /bin/sh -c python fetch_prices.py # buildkit
ARG FEED_TOKEN=not-a-real-token-shelf-42
found in a settings file
places with the text: 1
```

The history is part of the settings file of the image. Everyone who receives the image receives the token.

## Common errors

Using a secret and writing it in a file, as in `cat /run/secrets/feed_token > config.txt`: the copy enters the layer. Printing it: it appears in the log of the build. Forgetting `--secret` in the build: the file does not exist, and the command must fail with a clear error. Changing the value and expecting a new execution: the [value does not take part in the cache](https://docs.docker.com/build/cache/invalidation/), so the old step is reused.

## Safety

The file `feed_token.txt` is in this repository only because it is fictional. A real token stays out of Git and out of the build context, with `.gitignore` and `.dockerignore`. If a real token entered an image that somebody else received, replace the token first and repair the Dockerfile after. A command with `--build-arg` or a token typed in the terminal also stays in the history of the shell.

## Guided activity

A colleague removed the `ARG` and says that `practice/m07/build-secrets/start/Dockerfile` is clean: "the file is deleted, and the history does not show the token". Predict which of the two statements is true and what the search finds. Then check:

```bash
docker build --tag feed-copy:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-copy:1 ls /srv
docker history --no-trunc --format "{{.CreatedBy}}" feed-copy:1
docker image save --output practice/m07/build-secrets/feed-copy.tar feed-copy:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-copy.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-copy.tar
python practice/check.py m07/build-secrets
```

The checker says:

```text
Checking practice/m07/build-secrets/start/Dockerfile
problem: missing instruction: RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
problem: remove this instruction: COPY feed_token.txt ./
problem: remove this instruction: RUN python fetch_prices.py feed_token.txt && rm feed_token.txt
Result: 3 problem(s).
```

Repair the Dockerfile, build it as `feed-secret:1` with the option `--secret`, and prove with the search that the token is not there. Compare with the [answer](../answers/README.md#secrets-during-the-build).

## Summary

`ARG` leaves a token in the history, and `COPY` leaves it in a layer, even after `rm`. A secret mount lends it to one command. A clean history is not enough as a proof, so search the layers too.

## Navigation

[Guide](../../../README.md) · [Previous: Dropping Privileges](../dropping-privileges/README.md) · [Next: Updating Pinned Images](../updating-images/README.md)
