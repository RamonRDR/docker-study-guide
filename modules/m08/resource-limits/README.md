# Memory and CPU Limits

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Limit the memory and CPU of a container and recognize when it was killed for memory

## Prerequisites

[Useful Logs](../useful-logs/README.md), with the image `practice-python:3.12` available.

## Concepts

Without limits, a container can use all the memory and all the processors of the engine. One program with a defect then harms every other container on the machine. A limit keeps the damage inside one container.

The two resources behave in different ways when the limit arrives:

| Option | In Compose | At the limit |
|---|---|---|
| `--memory 64m` | `mem_limit: 64m` | The kernel kills a process with SIGKILL |
| `--cpus 0.5` | `cpus: 0.5` | The program waits, and becomes slower |

Memory cannot be shared in turns, but processor time can. `--cpus 0.5` means half a second of processor for each second.

One detail surprises people. Swap is disk space used as slow memory. If the machine has swap and you give only `--memory 64m`, the container can use another 64 MB of swap. With `--memory-swap` equal to `--memory`, the total is the limit, and there is no swap. The [page about limits](https://docs.docker.com/engine/containers/resource_constraints/) has the other cases.

## Examples

This program asks for 10 MB at a time, up to 200 MB, and the container has 64 MB:

```bash
docker run --name limit-memory --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "b = []; [(b.append(bytearray(10_000_000)), print(len(b) * 10, 'MB')) for n in range(20)]"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-memory
```

The same calculation, with one processor and with a quarter of one:

```bash
docker run --rm --cpus 1 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
docker run --rm --cpus 0.25 --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; start = time.perf_counter(); sum(range(60_000_000)); print(round(time.perf_counter() - start, 1), 'seconds')"
```

To choose a limit, first measure a service in normal use:

```bash
docker run --detach --name limit-web --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker stats --no-stream --format "{{.Name}}: {{.CPUPerc}} {{.MemUsage}}" limit-web
docker rm --force limit-web
```

## Expected results

The memory, and the record of the container:

```text
10 MB
20 MB
30 MB
40 MB
50 MB
60 MB
137 true
```

The program did not print an error, because SIGKILL gives no time for it. The two calculations and the measurement, which depend on your machine:

```text
0.8 seconds
3.1 seconds
limit-web: 0.01% 15.55MiB / 64MiB
```

## Common errors

Looking in the log for the reason of a kill: the log simply stops, and the reason is in `OOMKilled`. Setting the limit equal to what `docker stats` shows: at a busy moment, the service needs more, so leave a margin. Raising the limit every week: if the use only grows, the program keeps something that it should release.

## Safety

Keep a memory limit in tests like these: without it, the program takes the memory of the machine, and the kernel may kill something else. A database killed for memory can lose the work in progress, so give it more margin than you give to an API.

## Guided activity

Two versions of a report count one million labels with 64 MB. The first one builds a list with all of them, and the second one looks at one at a time. Predict the output and the exit code of each one:

```bash
docker run --name limit-list --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(len([str(n) * 10 for n in range(1_000_000)]), 'labels')"
docker run --name limit-stream --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(1 for label in (str(n) * 10 for n in range(1_000_000))), 'labels')"
```

Would you raise the limit or change the program? In the third case, the main program starts another process, which asks for 100 MB. Predict the two values of `docker inspect`:

```bash
docker run --name limit-child --memory 64m --memory-swap 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "import subprocess; r = subprocess.run(['python', '-c', 'bytearray(100_000_000)']); print('helper ended with', r.returncode)"
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" limit-child
```

Compare with the [answer](../answers/README.md#memory-and-cpu-limits), which also cleans up.

## Summary

A memory limit ends a process, and a processor limit slows it down. Exit code 137 with `OOMKilled` as `true` is the signature of a lack of memory. Measure first, leave a margin, and suspect the program before you raise the limit.

## Navigation

[Guide](../../../README.md) · [Previous: Useful Logs](../useful-logs/README.md) · [Next: Restart Policies](../restart-policies/README.md)
