# Installing Python Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Install packages from a lock with hashes and without leaving a cache in the image

## Prerequisites

[Using the Build Cache](../layer-cache/README.md), and access to the internet for the build.

## Concepts

`pip install tabulate` installs the newest version on the day of the build. Two builds of the same code, a month apart, can have different packages. A lock removes that surprise: a file with the exact version of every package, including the ones that your packages need.

The version is a name; the hash identifies the content, like the digest of an image. With `--require-hashes`, pip refuses a package whose file is not the expected one, or that has no hash in the list:

```text
tabulate==0.10.0 --hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

pip also keeps a copy of what it downloads, to reuse it later. In an image, that copy is never used again and stays in the layer. `--no-cache-dir` avoids it.

## Examples

The installation in the Dockerfile has two lines, before the code:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

To see where a hash comes from, ask pip to download the package and calculate it. Nothing stays on your machine, because the container is removed:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 sh -c "cd /tmp && pip download --quiet --no-cache-dir --no-deps tabulate==0.10.0 && pip hash tabulate-0.10.0-py3-none-any.whl"
```

## Expected results

Besides possible notices about pip itself:

```text
tabulate-0.10.0-py3-none-any.whl:
--hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

It is the same hash as in the lock. In a real project, a tool writes the whole list, with every package: `uv pip compile --generate-hashes` or `pip-compile --generate-hashes`.

## Common errors

Writing only the packages that you import, without the ones that they need: with hashes, pip stops and names the missing one. Installing in the container with `docker exec`: the next container does not have the package. Reading "THESE PACKAGES DO NOT MATCH THE HASHES" and removing the hash to make the error disappear: first find out why the file is different.

## Safety

A hash proves that you received the file that you chose, not that the package is good. Check the name letter by letter before you add it, because there are packages with names that imitate famous ones. Update the lock on purpose, with tests, to receive security corrections.

## Guided activity

`report.py` prints the stock as a table. Its lock is ready, but the Dockerfile in `practice/m02/python-dependencies/start` does not use it:

```bash
python practice/check.py m02/python-dependencies
```

```text
Checking practice/m02/python-dependencies/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: remove this instruction: RUN pip install tabulate
Result: 3 problem(s).
```

Repair it, thinking of the cache too, and build it as `pip-lock:1`. Then change the first character of the hash in `requirements.txt` to `0` and predict the result of a new build. Undo that change at the end. Compare with the [answer](../answers/README.md#installing-python-dependencies).

## Summary

Install from a lock with exact versions and hashes, before copying the code, with `--require-hashes` and `--no-cache-dir`. Then the same commit gives the same packages, or the build fails and tells you why.

## Navigation

[Guide](../../../README.md) · [Previous: Using the Build Cache](../layer-cache/README.md) · [Next: CMD and ENTRYPOINT](../cmd-and-entrypoint/README.md)
