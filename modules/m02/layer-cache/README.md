# Using the Build Cache

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Order the instructions so that a code change does not reinstall dependencies

## Prerequisites

[Build Context and .dockerignore](../build-context/README.md).

## Concepts

Installing packages can take minutes, and you change your code many times a day. The build cache avoids repeating the slow part, but only if the Dockerfile has the right order.

For each instruction, the builder asks if it already has the result. It reuses the result when nothing that the instruction depends on has changed:

- For `COPY`, the content of the files that it copies.
- For `RUN`, the text of the command. The builder does not look at what the command does.
- For all of them, the steps before. When one step has to run again, all the steps after it run again too.

So put what changes rarely first, and what changes often last.

## Examples

In `practice/m02/layer-cache/start`, `install.py` takes the place of a slow installation: it waits five seconds. The Dockerfile copies everything and then installs:

```dockerfile
WORKDIR /srv
COPY . .
RUN python install.py
```

Build the folder twice, without changing anything. `--progress plain` prints every step as text:

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

## Expected results

The first build waits for the installation. The second one ends almost at once, and shows, among other lines:

```text
[2/4] WORKDIR /srv
CACHED
[3/4] COPY . .
CACHED
[4/4] RUN python install.py
CACHED
```

Now open `app.py` in that folder, add the line `# one more line` at the end, and build again. Only a comment changed, but `COPY . .` sees a different file, and the installation runs again:

```text
[3/4] COPY . .
DONE 0.0s
[4/4] RUN python install.py
DONE 5.2s
```

## Common errors

Expecting `RUN pip install` to look for new versions by itself: the text did not change, so the old result is reused. Adding `--no-cache` to every build because "the cache is wrong": it makes every build slow; use it once when you want everything new, and repair the order. Changing the Dockerfile order without thinking about what each step reads: a step must come after the files that it needs.

## Safety

A reused step also keeps old system packages, without the security corrections that came later. Rebuild with `--pull --no-cache` from time to time, on purpose, and test the result. With a digest in `FROM`, a newer base only arrives when you change the digest.

## Guided activity

Find which files `install.py` reads. Then repair `practice/m02/layer-cache/start/Dockerfile` so that a change in `app.py` does not repeat the installation. The checker says:

```bash
python practice/check.py m02/layer-cache
```

```text
Checking practice/m02/layer-cache/start/Dockerfile
problem: missing instruction: COPY install.py dependencies.txt ./
problem: missing instruction: COPY app.py ./
problem: remove this instruction: COPY . .
Result: 3 problem(s).
```

Build the repaired folder as `cache-fixed:1`. Before each of the next two builds, write which steps will be `CACHED`: first after a new comment in `app.py`, then after the line `scales 3.1` in `dependencies.txt`. Compare with the [answer](../answers/README.md#using-the-build-cache).

## Summary

The builder reuses a step only if its inputs and all the steps before it are the same. Copy the list of dependencies, install, and copy the code last.

## Navigation

[Guide](../../../README.md) · [Previous: Build Context and .dockerignore](../build-context/README.md) · [Next: Installing Python Dependencies](../python-dependencies/README.md)
