# Exit Codes and States

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read the state and exit code of a stopped container and propose the next check

## Prerequisites

[Container Security Review](../../m07/security-review/README.md), with the image `practice-python:3.12` available.

## Concepts

A container that stopped leaves evidence: its state and its exit code. Before you read a line of code, these two values tell you where to look.

The state answers "did it start?". `exited` means that the main process ran and ended. `created` means that it never ran.

The code answers "how did it end?":

| Code | Meaning | Next check |
|---|---|---|
| 0 | The program finished well | Should it have finished? A service should not |
| 1, or another small number | The program reported an error | `docker logs` |
| 125 | `docker run` failed before the command | The message: an option, a network, a port |
| 126 | The command exists but cannot be executed | The permissions of the file |
| 127 | The command was not found | The spelling, and whether the image has the program |
| 137 | SIGKILL ended it | `OOMKilled`, and who ran `docker stop` |
| 143 | SIGTERM ended it | Who asked it to stop |

The last two are 128 plus the number of the signal: 9 for SIGKILL and 15 for SIGTERM. [Signals and PID 1](../../m02/signals-and-pid-one/README.md) explains both. `OOMKilled` is a field that says whether the kernel killed something in the container for lack of memory.

## Examples

Create four endings. The option `--init` puts a very small program as PID 1, which passes the signals on to `sleep`:

```bash
docker run --name code-ok --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('report ready')"
docker run --name code-error --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(10 / 0)"
docker run --name code-missing --user 10001 --cap-drop ALL practice-python:3.12 pyton --version
docker run --detach --init --name code-stop --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-stop
```

Now read the evidence. `docker ps` needs `--all`, because these containers are not running:

```bash
docker ps --all --filter name=code- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.Error}}" code-missing
docker logs --tail 1 code-error
```

## Expected results

The list, and the last line of the log of `code-error`:

```text
code-stop: Exited (143) 1 second ago
code-missing: Created
code-error: Exited (1) 2 seconds ago
code-ok: Exited (0) 2 seconds ago
ZeroDivisionError: division by zero
```

`code-missing` has no code in the list, but its record has one, with the reason. Shortened:

```text
created 127 failed to create task for container: ... exec: "pyton": executable file not found in $PATH
```

## Common errors

Looking only at `docker ps`: stopped containers are not there. Using `--rm` in a container that you want to diagnose: the evidence is deleted with it. Looking for the log of a `created` container: it is empty, because nothing ran; read `State.Error`. Thinking that 137 always means memory: it means SIGKILL, and `OOMKilled` says whether memory was the reason.

## Safety

Read the state, the code and the log before you remove or create a container again: `docker rm` deletes all three. Error messages can contain paths, addresses and data, so read them before you share them.

## Guided activity

For each command, write the state, the exit code and the next check. Then run them; the third one takes about 10 seconds:

```bash
docker run --name code-a --user 10001 --cap-drop ALL practice-python:3.12 /etc/hostname
docker run --name code-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import sys; print('2 items missing'); sys.exit(3)"
docker run --detach --name code-c --user 10001 --cap-drop ALL practice-python:3.12 sleep 60
docker stop code-c
docker run --name code-d --network no-such-network --user 10001 --cap-drop ALL practice-python:3.12 python --version
```

Ask the terminal for the code of the last command, before you run anything else. In Bash:

```bash
echo $?
```

In PowerShell:

```powershell
echo $LASTEXITCODE
```

Check your answers with `docker ps --all` and `docker inspect`. Why did `code-stop` end with 143 and `code-c` did not? Last case: a service shows `Exited (137)`, and nobody ran `docker stop`. What do you check first? Compare with the [answer](../answers/README.md#exit-codes-and-states), which also cleans up.

## Summary

The state says whether the program ran, and the code says how it ended. From 125 to 127, the problem is in how the container was started. Small numbers come from the program, so read the log. Above 128, a signal ended it, so ask who sent it. The [reference of `docker run`](https://docs.docker.com/engine/containers/run/#exit-status) describes the codes 125 to 127.

## Navigation

[Guide](../../../README.md) · [Next: Useful Logs](../useful-logs/README.md)
