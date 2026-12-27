# Data That Disappears

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Show which data is lost when a container is removed and which survives a stop

## Prerequisites

[Build Time and Run Time](../build-args-and-runtime/README.md), with the image `practice-python:3.12` available.

## Concepts

The layers of an image never change. When a container is created, Docker adds an empty layer of its own on top, the writable layer. Every file that the program creates or changes goes there, unless you mount something else at that path.

That layer lives exactly as long as the container:

| What happens | The writable layer |
|---|---|
| The program ends, or `docker stop` | Stays |
| `docker start` or `docker restart` | Is used again |
| `docker rm`, or the end of a container with `--rm` | Is deleted |
| Another container of the same image | Has its own, which starts empty |

This matters because replacing containers is normal. A new version of the image, another variable or another port needs a new container, and the old layer does not go with it.

## Examples

This program adds an order to a file and says how many the file has. Create the container, start the same one again and list what changed in its files:

```bash
docker run --name orders-old --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker start --attach orders-old
docker diff orders-old
```

Keep the container for the activity.

## Expected results

The second start finds the file of the first:

```text
orders: 1
orders: 2
```

`docker diff` confirms where the file is, in the layer of this container:

```text
C /tmp
A /tmp/orders.txt
```

## Common errors

Testing only with `docker restart` and concluding that the data is safe: the loss appears when the container is replaced. Using `--rm` in a container whose files you want to read later. Looking in the image for a file that the container wrote: the image did not change.

## Safety

`docker rm` does not ask about data. Before you remove a container that worked for some time, run `docker diff`. If there is a file you need, `docker cp` copies it out, even from a stopped container.

## Guided activity

The orders of `orders-old` exist only in its writable layer, and the team needs the container again with the variable `SHOP=north`. A variable is fixed when the container is created, so `orders-old` must be replaced. The obvious way is this one. Predict the number that it prints, and run it:

```bash
docker run --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
```

Nothing is lost yet, because `orders-old` still exists. Remove only `orders-new`, and write the steps that create it again with the old orders inside. You need `docker create`, `docker cp` and `docker start`. Which command would have made the loss final? Compare with the [answer](../answers/README.md#data-that-disappears).

## Summary

Files written inside a container survive a stop and a start, and disappear with the container. Since containers are replaced often, data that matters needs a place outside them. The next lesson gives it one.

## Navigation

[Guide](../../../README.md) · [Previous: Build Time and Run Time](../build-args-and-runtime/README.md) · [Next: Named Volumes](../named-volumes/README.md)
