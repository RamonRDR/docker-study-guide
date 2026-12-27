# CMD and ENTRYPOINT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Predict which command a container runs from CMD, ENTRYPOINT and its arguments

## Prerequisites

[Installing Python Dependencies](../python-dependencies/README.md).

## Concepts

`ENTRYPOINT` and `CMD` are two lists that Docker joins to form the command of the container. What you write after the name of the image in `docker run` replaces `CMD`, never `ENTRYPOINT`.

| The image has | `docker run image` runs | `docker run image X` runs |
|---|---|---|
| Only `CMD ["A", "B"]` | `A B` | `X` |
| `ENTRYPOINT ["E"]` and `CMD ["B"]` | `E B` | `E X` |

Use only `CMD` for a service, such as an API: it is easy to replace when you want to look inside. Use `ENTRYPOINT` with `CMD` for a tool that always runs the same program and receives different arguments.

Both accept two forms. The exec form is a list in JSON, `["python", "show.py"]`, and runs the program directly. The shell form is plain text, `python show.py`, and runs it through `/bin/sh -c`. Prefer the exec form; the next lesson shows one more reason.

## Examples

The example prints the arguments that it received. Its Dockerfile ends with:

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

```bash
docker build --tag which-command:1 practice/m02/cmd-and-entrypoint/example
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" which-command:1
docker run --rm --cap-drop ALL which-command:1
docker run --rm --cap-drop ALL which-command:1 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL which-command:1 python --version
docker run --rm --cap-drop ALL --entrypoint python which-command:1 --version
```

## Expected results

```text
["python","show.py"] ["BOLT-M8"]
arguments: ['BOLT-M8']
arguments: ['NUT-M8', 'WASHER-M8']
arguments: ['python', '--version']
Python 3.12.16
```

The fourth line is the surprise: `python --version` did not run Python's version. It became two arguments of `show.py`. To replace the program, use `--entrypoint`, which goes before the name of the image and also discards the `CMD`.

## Common errors

Writing two `CMD` lines: only the last one counts. Using single quotes in the list, `['python']`: it is not valid JSON, so Docker treats the line as shell text. Using the shell form for `ENTRYPOINT`: the shell ignores the `CMD` and the arguments of `docker run`.

## Safety

Anyone who can run the image can also change its command, with arguments or with `--entrypoint`. An `ENTRYPOINT` is a convenience, not a protection. What limits the container are the user, the permissions and what you connect to it.

## Guided activity

`label.py` prints one shelf label for each code that it receives. The Dockerfile in `practice/m02/cmd-and-entrypoint/start` has only this command:

```dockerfile
CMD ["python", "label.py", "SAMPLE"]
```

Predict what each `docker run` does, and then try:

```bash
docker build --tag shelf-label:1 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:1
docker run --rm --cap-drop ALL shelf-label:1 NUT-M8
python practice/check.py m02/cmd-and-entrypoint
```

The last command gives:

```text
Checking practice/m02/cmd-and-entrypoint/start/Dockerfile
problem: missing instruction: ENTRYPOINT ["python", "label.py"]
problem: missing instruction: CMD ["SAMPLE"]
problem: remove this instruction: CMD ["python", "label.py", "SAMPLE"]
Result: 3 problem(s).
```

Repair the Dockerfile so that `docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8` prints two labels, and an execution without arguments prints a sample. Compare with the [answer](../answers/README.md#cmd-and-entrypoint).

## Summary

The command is `ENTRYPOINT` plus `CMD`, and arguments of `docker run` replace only `CMD`. Use the exec form in both, and `--entrypoint` when you really need another program.

## Navigation

[Guide](../../../README.md) · [Previous: Installing Python Dependencies](../python-dependencies/README.md) · [Next: Signals and PID 1](../signals-and-pid-one/README.md)
