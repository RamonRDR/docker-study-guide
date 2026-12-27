# Looking Inside

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use exec and inspect to answer a question about a running container without changing it

## Prerequisites

[Foreground and Detached](../foreground-and-detached/README.md).

## Concepts

To answer a question about a running container, first decide who knows the answer:

- The **engine** knows how the container was created and its state: command, user, ports, start time, exit code. `docker inspect` reads this record. It works on stopped containers too, and it runs nothing inside.
- The **inside of the container** knows its files and what the programs see. `docker exec` starts one more process there, next to the main one. It needs a running container.

`docker inspect` only reads. `docker exec` does what its command does: `ls` reads, but a command that writes changes the container. Use it to look, not to repair. A repair made there is lost with the container, and nobody can repeat it.

## Examples

Start a small web server in the background. No port is published, so only the inside of the container can call it in this lesson:

```bash
docker run --detach --name shelf-web --workdir /srv --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000
```

Ask the engine for the command and the removed permissions, and ask the inside for the user of a process:

```bash
docker inspect --format "{{json .Config.Cmd}}" shelf-web
docker inspect --format "{{json .HostConfig.CapDrop}}" shelf-web
docker exec shelf-web id
docker diff shelf-web
```

Without `--format`, `docker inspect` prints everything as JSON. Read it once to find the names of the fields, and then ask for one.

## Expected results

```text
["python","-m","http.server","8000"]
["ALL"]
uid=10001 gid=0(root) groups=0(root)
```

The process started by `docker exec` uses the same user as the container. The group is still the group of root, because the command chose only the user; M03 returns to this. `docker diff` prints nothing: looking did not change any file.

## Common errors

"container ... is not running": `docker exec` needs the main process alive; for a stopped container, use `docker logs` and `docker inspect`. "executable file not found": small images do not have every tool, such as `curl` or `ps`; Python can often do the same. Thinking that `exit` in a shell opened with `docker exec` stops the container: it ends only that extra process.

## Safety

The full output of `docker inspect` includes the environment variables, where projects often put passwords. Read it before you paste it in a chat or an issue. Do not use `docker exec --user 0` out of habit: it enters as root, even when the container runs as a regular user.

## Guided activity

With `shelf-web` still running, choose `inspect` or `exec` for each question, and write the command before you try it:

1. When did the container start?
2. Which version of Python does it have?
3. In which folder does its command start?
4. Does the server answer on port 8000, seen from inside?

Prove with `docker diff` that you changed nothing. Then predict what the last line below shows:

```bash
docker exec shelf-web python -c "open('/tmp/fix.txt', 'w').write('x')"
docker diff shelf-web
```

Compare with the [answer](../answers/README.md#looking-inside), which also removes the container.

## Summary

Ask the engine with `docker inspect` for settings and state. Ask the inside with `docker exec` for files and behavior, with commands that only read. `docker diff` shows if you left something behind.

## Navigation

[Guide](../../../README.md) · [Previous: Foreground and Detached](../foreground-and-detached/README.md) · [Next: Image Layers](../layers/README.md)
