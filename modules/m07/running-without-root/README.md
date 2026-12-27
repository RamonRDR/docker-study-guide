# Running Without Root

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Change an image to a regular user and prove which user runs the process

## Prerequisites

[What Containers Isolate](../what-containers-isolate/README.md), and the terminal in the main folder of the repository.

## Concepts

The numbers of the users are shared with the machine, so a process that is root in the container is number 0 for the kernel too. If the program has a flaw and the isolation fails, the attacker arrives with that number. A regular user reduces what the same flaw can do.

Three things decide who runs the process, from the weakest to the strongest:

1. Nothing written: root.
2. `USER` in the image: the default of its containers.
3. `--user` in `docker run`, or `user` in Compose: it wins over the image.

Prefer a number to a name. A name needs an account in the image, and its number can change from one build to another. A number says the same thing in the Dockerfile, in the owner of a file and in the list of processes of the machine. Write the group too: without it, the group is 0.

## Examples

This Dockerfile, in `practice/m07/running-without-root/start`, creates an account and gives the code to it:

```dockerfile
RUN useradd --system keeper
COPY --chown=keeper watcher.py ./
CMD ["python", "watcher.py"]
```

Build it and ask three witnesses who runs the program: the image, the program itself and the machine. `docker top` lists the processes of a container as the machine sees them:

```bash
docker build --tag root-watcher:1 practice/m07/running-without-root/start
docker run --detach --name watch-1 --cap-drop ALL root-watcher:1
docker image inspect --format "user: '{{.Config.User}}'" root-watcher:1
docker logs watch-1
docker top watch-1
docker exec watch-1 id keeper
docker rm --force watch-1
```

## Expected results

The image has no user, the program says 0, and the machine says `root`. `docker top` is shown without some columns:

```text
user: ''
user 0, group 0
can change its own code: False
UID    PID    CMD
root   7747   python watcher.py
uid=999(keeper) gid=999(keeper) groups=999(keeper)
```

The account exists, with a number that `useradd` chose, and nobody uses it. The third line of the answers is `False` only because this container has no capabilities, the subject of [Dropping Privileges](../dropping-privileges/README.md).

## Common errors

Creating an account and forgetting `USER`: the account changes nothing by itself. Checking only with `docker exec` and `id`: that shows the user of a new process, so look at the main one with `docker top`. Giving the code to the user of the program with `--chown`: a flaw in the program can then rewrite the program. Reading a name in `docker top` as the account of the container: the machine translates the number with its own list of users, so number 999 can appear with another name.

## Safety

`USER` is a default, not a lock: whoever starts the container can choose root again. That is one more reason to control who uses the engine. Do not answer "Permission denied" with `--user 0`; find the file and its owner, as in [Users and File Permissions](../../m03/file-permissions/README.md).

## Guided activity

Repair `practice/m07/running-without-root/start/Dockerfile`, so that a regular user runs the program and cannot change it:

```bash
python practice/check.py m07/running-without-root
```

```text
Checking practice/m07/running-without-root/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY watcher.py ./
problem: missing instruction: USER 10001:10001
problem: remove this instruction: RUN useradd --system keeper
problem: remove this instruction: COPY --chown=keeper watcher.py ./
Result: 5 problem(s).
```

Run the checker again with `--run`. Then predict the user, the group and the answer about the code for each container, or if it does not start:

```bash
docker build --tag root-watcher:2 practice/m07/running-without-root/start
docker run --detach --name watch-2 --cap-drop ALL root-watcher:2
docker run --detach --name watch-3 --cap-drop ALL --user 0 root-watcher:2
docker run --detach --name watch-4 --cap-drop ALL --user 20002 root-watcher:2
docker run --detach --name watch-5 --cap-drop ALL --user keeper root-watcher:2
```

Check your answers with `docker logs` and `docker top`, and compare with the [answer](../answers/README.md#running-without-root).

## Summary

An image without `USER` runs as root, even if it has other accounts. Write `USER` with a number and a group, leave the code to root, and prove the result with `docker top`. The option of who starts the container wins over the image.

## Navigation

[Guide](../../../README.md) · [Previous: What Containers Isolate](../what-containers-isolate/README.md) · [Next: Multi-Stage Builds](../multi-stage-builds/README.md)
