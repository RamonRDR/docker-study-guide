# Smaller Images

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reduce an image with several stages and show what was removed and why

## Level

Mid-level. Allow 2 to 3 hours.

## Prerequisites

[Multi-Stage Builds](../../modules/m07/multi-stage-builds/README.md). You also use [Image Layers](../../modules/m01/layers/README.md), [Installing Python Dependencies](../../modules/m02/python-dependencies/README.md) and [Using the Build Cache](../../modules/m02/layer-cache/README.md). The terminal is in the main folder of the guide. The build downloads two packages from PyPI.

## Scenario

A fictional workshop repairs water pumps in villages with slow internet. Its manual is written in Markdown. The build turns the pages into HTML, draws an image in the size of the print shop and in the size of a screen, and checks every link. Then a small server shows the pages on port 8050.

The technicians download the image on the road and complain about its size. Somebody already tried to repair it:

```dockerfile
# practice/m09/smaller-images/start/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py
COPY check_site.py ./
RUN python check_site.py
# The image is too big, so the large files go away here.
RUN rm -r work pages
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

## Requirements

1. The Dockerfile has three stages. `build` installs the packages and creates the site. `check` starts from `build` and runs `check_site.py`. The last one starts again from the pinned base.
2. The final image has, in `/srv`, only `manual.py` and the folder `site`. It runs with user 10001.
3. A page with a broken link must stop the build of the final image. A stage that nobody uses does not count.
4. Write a table of evidence: size before and after, and for each thing that left, what it was for, how much it weighed and how you proved that it is gone.
5. Write one paragraph for the workshop, without technical words: what it gains and what does not get smaller.

## Getting started

Measure before you change anything. Without the numbers of today, you cannot show a difference:

```bash
docker build --tag workshop-manual:1 practice/m09/smaller-images/start
docker image ls --filter "reference=workshop-manual"
docker history --format "{{.Size}}  {{.CreatedBy}}" workshop-manual:1
docker run --rm --cap-drop ALL workshop-manual:1 du -sh /srv
```

The history and `du` seem to disagree. Which one tells you what a technician downloads? Find the two heavy lines, and write what each one is for and who needs it after the build.

For requirement 3, do an experiment with your finished Dockerfile: change `seal.md` to `seals.md` in `pages/index.md` and build. If the build ends well, ask which stage the last one copies from. Undo the change at the end.

## Check your work

```bash
python practice/check.py m09/smaller-images
python practice/check.py m09/smaller-images --run
```

At the start, there are 6 problems. "Remove" speaks of the last stage, and "missing" can speak of any stage. With `--run`, the checker builds the image, opens three files of the site, lists `/srv` and looks for the two packages, which must not be there.

It does not measure the size, and it does not try a broken link. It also cannot read your table. Compare with the [solution](solution/README.md) when you have the numbers.

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Stages | The tools are still in the final image | Only the server and the site arrive there | Each stage has one reason to exist |
| Check of the links | It is in a stage that nobody uses | A broken link stops the build | You show the failed build and the one that passed by mistake |
| Evidence | "It got smaller" | Sizes before and after, with the lines of the history | One proof for each thing that left |
| Honesty | A percentage without context | It says that the base did not change | It separates what is downloaded from what is on the disk |

## Extensions

1. The print shop asks for the large drawings. How do you give them without putting them in the final image?
2. Which base would make the image much smaller, and what would you lose? You do not need to build it.
3. Change one word in `pages/seal.md` and build again. Which steps run, and what must a technician who has the old image download?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
