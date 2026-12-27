# Build Context and .dockerignore

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Control which files reach a build and prove that a private file stays out

## Prerequisites

[Your First Dockerfile](../first-dockerfile/README.md).

## Concepts

The folder at the end of `docker build` is the build context: the set of files that the build can use. `COPY` finds nothing outside it. This is why a Dockerfile cannot copy a file from the folder above.

`COPY . .` copies the whole context. It is short, but it also takes the Git history, local settings and private files that nobody meant to share.

The file `.dockerignore`, in the main folder of the context, lists what stays out. Two things surprise people who know `.gitignore`:

- A name without a folder matches only at the top of the context. To match it at any depth, write `**/` before it.
- The order matters: the last line that matches a file decides, and a line that starts with `!` lets a file in again.

## Examples

The practice folder has a file with supplier prices, which is private, and a `.dockerignore` that tries to keep it out:

```text
# Keep the supplier prices out of the image.
prices.csv
```

The program `stock.py` lists the files that arrived in the image:

```bash
docker build --tag context-leak:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-leak:1
```

## Expected results

```text
.dockerignore
Dockerfile
private/prices.csv
stock.py
```

The private file is in the image. It is in the folder `private`, and the line `prices.csv` matches only a file at the top of the context. The build gave no warning, because for Docker nothing is wrong.

## Common errors

Trusting `.dockerignore` without looking at the image: list the files, as this program does. Putting the file next to a Dockerfile that is not at the top of the context: Docker reads the one at the top of the context. Seeing "not found" for a file that exists on your machine: it is outside the context, or `.dockerignore` refused it.

## Safety

`.gitignore` does not protect an image: a file that Git ignores, such as `.env`, still enters with `COPY . .`. If a private file reached an image that you already shared, removing it in a new version is not enough. Treat its content as known, and change the passwords that it had.

## Guided activity

Repair `practice/m02/build-context/start/.dockerignore`. Instead of naming what to refuse, which is easy to forget, refuse everything and let in only what the image needs. The checker says what it expects:

```bash
python practice/check.py m02/build-context
```

```text
Checking practice/m02/build-context/start/.dockerignore
problem: missing instruction: *
problem: missing instruction: !stock.py
Result: 2 problem(s).
```

Do not change the Dockerfile. Build the folder again as `context-clean:1` and prove that the private file stayed out. Then predict: what happens if the two lines change places? And if a new private file appears in the folder tomorrow? Compare with the [answer](../answers/README.md#build-context-and-dockerignore).

## Summary

The context is everything that a build can use, and `.dockerignore` limits it. A list of what may enter is safer than a list of what may not. The proof is in the files of the image.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Dockerfile](../first-dockerfile/README.md) · [Next: Using the Build Cache](../layer-cache/README.md)
