# Signals and PID 1

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make a container stop cleanly and explain why some take ten seconds and are killed

## Prerequisites

[CMD and ENTRYPOINT](../cmd-and-entrypoint/README.md).

## Concepts

`docker stop` sends the signal SIGTERM, which means "please finish", to one process only: the main one, which has the number 1 (PID 1) inside the container. If it is still there after 10 seconds, the engine sends SIGKILL, which no program can refuse, and the exit code is 137.

A stop takes ten seconds for one of two reasons:

- **Nobody listens.** Linux protects PID 1: a signal without a handler, a function in the program that answers it, has no effect. A Python program without a handler for SIGTERM ends on your machine, but not as PID 1.
- **The message goes to the wrong process.** With a shell script as the command, the shell is PID 1 and your program is its child. The shell does not pass the signal on.

The solution has two parts: the program handles SIGTERM, and it is PID 1. In a script, `exec` before the last command makes the program take the place of the shell.

## Examples

`worker.py` handles SIGTERM: it saves its work and leaves. But the container starts it through `start.sh`:

```text
#!/bin/sh
echo "preparing"
python worker.py
```

See who is PID 1, stop the container and look at the end:

```bash
docker build --tag stock-worker:1 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-1 --cap-drop ALL stock-worker:1
docker exec worker-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-1
docker inspect --format "{{.State.ExitCode}}" worker-1
docker logs worker-1
docker rm worker-1
```

## Expected results

PID 1 is the shell. `docker stop` waits 10 seconds, the exit code is 137, and the log does not have the last message of the program:

```text
['sh', 'start.sh', '']
137
preparing
worker started
```

The program knows how to stop, but nobody told it. In a real service, this is an order half written or a client without an answer.

## Common errors

Increasing the time with `docker stop --timeout 60`: if the signal does not arrive, you only wait more. Using the shell form of `CMD`: the shell can become PID 1 without any script in the project. Reading 137 always as "stopped by force after `docker stop`": it means SIGKILL, which also happens when the memory limit is reached.

## Safety

A clean stop protects data: the program finishes what it started and closes its files. Do not depend only on it, because a power failure sends no signal. Write important data in a way that survives a sudden end, such as a database transaction.

## Guided activity

Repair `practice/m02/signals-and-pid-one/start/start.sh`. The preparation message must stay:

```bash
python practice/check.py m02/signals-and-pid-one
```

```text
Checking practice/m02/signals-and-pid-one/start/start.sh
problem: missing instruction: exec python worker.py
problem: remove this instruction: python worker.py
Result: 2 problem(s).
```

Before you test, write what you expect for the PID 1, the time of the stop, the exit code and the last line of the log. Then build `stock-worker:2` and repeat the commands of the example with the name `worker-2`. Would a line `echo "finished"` after the `exec` appear in the log? Compare with the [answer](../answers/README.md#signals-and-pid-1).

## Summary

`docker stop` talks only to PID 1. Make your program PID 1, with the exec form or `exec`, and make it answer SIGTERM. Exit code 0 and a short stop are the proof.

## Navigation

[Guide](../../../README.md) · [Previous: CMD and ENTRYPOINT](../cmd-and-entrypoint/README.md) · [Next: Health Checks](../healthcheck/README.md)
