# Dropping Privileges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Remove capabilities and privilege escalation and justify each exception

## Prerequisites

[Multi-Stage Builds](../multi-stage-builds/README.md), and the terminal in the main folder of the repository.

## Concepts

Linux divides the power of root into parts called capabilities. `CHOWN` changes the owner of any file, `DAC_OVERRIDE` ignores the permissions of files, and `NET_BIND_SERVICE` opens ports below 1024. Docker gives 14 of them to a container that runs as root, by the [list in its documentation](https://docs.docker.com/engine/containers/run/) in December 2026. An API normally needs none.

This guide uses two options in every service. They close different doors:

| Option | What it prevents |
|---|---|
| `--cap-drop ALL` | The container has no capability, not even as root |
| `--security-opt no-new-privileges:true` | A program cannot give the process more privileges than it already has |

The second one exists because of setuid files. They run with the identity of their owner, not of who started them. `su` and `passwd` work this way, and the Python image has both. A regular user who finds a flaw in such a file becomes root.

## Examples

The kernel shows the privileges of a process in `/proc/self/status`. Read three lines, without and with the second option:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep -E "CapEff|CapBnd|NoNewPrivs" /proc/self/status
```

Now see an escalation. The image of the example has a copy of `id`, a harmless command, as a setuid file of root. The user of the image is 10001:

```bash
docker build --tag setuid-demo:1 practice/m07/dropping-privileges/example
docker run --rm --cap-drop ALL setuid-demo:1
docker run --rm --cap-drop ALL --security-opt no-new-privileges:true setuid-demo:1
docker image rm setuid-demo:1
```

## Expected results

`CapEff` is what the process can use now, and `CapBnd` is the most that it could ever receive. Each digit stands for four capabilities, so only zeros means none:

```text
CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	0

CapEff:	0000000000000000
CapBnd:	0000000000000000
NoNewPrivs:	1
```

The two containers of the example:

```text
uid=10001 gid=10001 euid=0(root) groups=10001
uid=10001 gid=10001 groups=10001
```

In the first one, `euid=0(root)` is the effective identity: the process became root, without capabilities but with the files of root. In the second one, the kernel ignored the setuid mark.

## Common errors

Using `--cap-drop ALL` and staying as root: root still owns its files, so use a regular user too. Giving back a capability because "it did not work", without reading which operation failed. Copying an exception from an old project: the reason may no longer exist. Believing that these options limit the network or the volumes: they limit what the process can ask of the kernel.

## Safety

Start with nothing and justify each exception in writing: which operation fails, which single capability solves it, why the design cannot avoid it, and who reviews it and when. "It only works like this" is not a justification. Privileged mode is never the answer: it removes almost all the barriers at once.

## Guided activity

`practice/m07/dropping-privileges/start/compose.yaml` runs the Stockyard API with three exceptions, each one with a comment that justifies it. Read the file, but do not start it. Which justifications are true? Test the operations with the image of the API:

```bash
docker build --tag exception-api:1 stockyard
docker run --rm --cap-drop ALL exception-api:1 python -c "open('/data/test', 'w'); print('10001 writes')"
docker run --rm --cap-drop ALL --user 0:0 exception-api:1 python -c "open('/data/test', 'w'); print('root writes')"
docker run --rm --cap-drop ALL exception-api:1 python -c "import socket; socket.socket().bind(('0.0.0.0', 8080)); print('port 8080 opens')"
python practice/check.py m07/dropping-privileges
```

The checker says:

```text
Checking practice/m07/dropping-privileges/start/compose.yaml
problem: api: Linux capabilities not dropped
problem: api: privilege escalation allowed
problem: api: user is not 10001:10001
Result: 3 problem(s).
```

Write one sentence about each exception, repair the file and run the checker with `--run`. Compare with the [answer](../answers/README.md#dropping-privileges).

## Summary

Remove all the capabilities, forbid new privileges and use a regular user: each measure covers what the others leave open. An exception needs a tested reason, and a repair in the image is often better than the exception.

## Navigation

[Guide](../../../README.md) · [Previous: Multi-Stage Builds](../multi-stage-builds/README.md) · [Next: Secrets During the Build](../build-secrets/README.md)
