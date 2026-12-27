# Multi-Stage Builds

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate build tools from the final image and measure the difference

## Prerequisites

[Running Without Root](../running-without-root/README.md), access to the internet for the build, and the terminal in the main folder of the repository.

## Concepts

Some tools are needed only to prepare the program: a compiler, a packager, a test tool. If they stay in the image, everybody downloads them, somebody has to update them, and an attacker can use them.

Deleting them in a later step does not help, because the layer below keeps the bytes. A multi-stage build solves it with two images in one Dockerfile. Each `FROM` starts a new stage, from zero:

- `FROM … AS build` gives a name to a stage.
- `COPY --from=build` takes files from that stage instead of your machine.
- The last stage is the image that receives the tag. Only what you copy into it goes along, and `USER`, `ENV` and `WORKDIR` of the other stages do not.

## Examples

`practice/m07/multi-stage-builds/start` prints shelf labels in Spanish. The translations are in a text file, and the tool Babel converts it to the format that Python reads. After that, `label.py` uses only the standard library. The current Dockerfile does everything in one stage. Build it and look at its layers:

```bash
docker build --tag staged-labels:1 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:1
docker history --format "table {{.Size}}\t{{.CreatedBy}}" staged-labels:1
docker run --rm --cap-drop ALL staged-labels:1 python -c "import babel; print(babel.__version__)"
```

## Expected results

The labels, then the layers of this Dockerfile that have files, and the version of a tool that the program never uses:

```text
bolt = perno
washer = arandela
SIZE      CREATED BY
12.3kB    COPY label.py ./ # buildkit
152kB     RUN /bin/sh -c pybabel compile --directory l…
24.6kB    COPY locale ./locale # buildkit
47.2MB    RUN /bin/sh -c pip install --no-cache-dir --…
12.3kB    COPY requirements-build.txt ./ # buildkit
2.19.0
```

The heaviest layer is Babel. The result of its work is a few kilobytes.

## Common errors

"not found" in `COPY --from`: the path is the one in the other stage, not on your machine. Copying the whole folder `/` or `/usr` from the build stage: the tools come back. Writing `USER` only in the first stage: the last one starts again as root. Promising a percentage to every project: the gain is the size of what you leave out, so a program without build tools gains almost nothing.

## Safety

A smaller image has fewer programs to update, but it is not secure only because it is small. The build stage also matters: it runs code from the internet on your engine, so its base has a digest and its packages have hashes.

## Guided activity

Divide `practice/m07/multi-stage-builds/start/Dockerfile` in two stages. The first one is called `build`, and both use the same `FROM` image and the folder `/srv`:

```bash
python practice/check.py m07/multi-stage-builds
```

```text
Checking practice/m07/multi-stage-builds/start/Dockerfile
problem: missing instruction: COPY --from=build /srv/locale ./locale
problem: remove this instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
problem: remove this instruction: RUN pybabel compile --directory locale
Result: 3 problem(s).
```

"Remove" is about the last stage; the two commands must stay in the first one. Before you build `staged-labels:2`, predict: how many MB will the image lose, and what will `import babel` do? What would happen if the last stage used `COPY locale ./locale`, without `--from`? Compare with the [answer](../answers/README.md#multi-stage-builds).

## Summary

Prepare in one stage and ship another. The final image receives only the results that you copy. Measure with `docker image ls` and `docker history`, because the gain depends on what stays out.

## Navigation

[Guide](../../../README.md) · [Previous: Running Without Root](../running-without-root/README.md) · [Next: Dropping Privileges](../dropping-privileges/README.md)
