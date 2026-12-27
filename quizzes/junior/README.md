# Junior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Junior

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-junior-01` · Difficulty: medium

A program needs a function that exists only in recent Linux kernels. The server has an old kernel, so a colleague builds an image from a newer Linux distribution and runs it there. What happens?

- a) It works, because the image brings the kernel of its own distribution
- b) It still fails, because the container uses the kernel of the server
- c) It works, because the engine updates the kernel when it pulls the image
- d) It fails until the container receives permission to load its own kernel

## Question 2

`quiz-junior-02` · Difficulty: easy

An image takes 200 MB on the disk. You create three containers from it, and each one writes a new file of 5 MB in its own `/tmp`, with no mount. About how much disk do the image and the three containers use together?

- a) 200 MB, because the new files replace free space of the image
- b) 205 MB, because the three containers share one writable layer
- c) 215 MB, because only the writable layers are separate
- d) 615 MB, because each container has a copy of the image

## Question 3

`quiz-junior-03` · Difficulty: easy

A container has no mounts and writes `/tmp/report.csv`. You run `docker stop` and later `docker start` on this same container. The file is still there.

True or false?

## Question 4

`quiz-junior-04` · Difficulty: medium

This image is built with the tag `order-note:1`. What does `docker run --rm --cap-drop ALL order-note:1 shipped today` print?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
USER 10001:10001
ENTRYPOINT ["echo", "order"]
CMD ["pending"]
```

Write the exact text, with the same capital letters and spaces.

## Question 5

`quiz-junior-05` · Difficulty: medium

You build this image on Monday. On Tuesday and on Wednesday, you start a new container from it, without building again. What do the two containers print?

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
RUN date +%A > /srv/day.txt
USER 10001:10001
CMD ["cat", "/srv/day.txt"]
```

- a) Both print Monday, the day when the image was built
- b) One prints Tuesday and the other one prints Wednesday
- c) Both print Tuesday, the day when the first container started
- d) Nothing, because the file of `RUN` is deleted after the build

## Question 6

`quiz-junior-06` · Difficulty: easy

The program in this service listens on `0.0.0.0:5000` inside the container. Which address do you open in the browser of the same machine?

```yaml
services:
  desk:
    image: returns-desk:1
    ports:
      - "127.0.0.1:9000:5000"
```

- a) `http://127.0.0.1:5000`
- b) `http://desk:5000`
- c) `http://desk:9000`
- d) `http://127.0.0.1:9000`

## Question 7

`quiz-junior-07` · Difficulty: easy

You finished the work of the week. You want to remove the containers and the network of one Compose project, and keep its images and the data in its named volume. Which command do you use in the folder of the project?

- a) `docker compose stop`
- b) `docker compose down`
- c) `docker compose down --volumes`
- d) `docker system prune`

## Question 8

`quiz-junior-08` · Difficulty: medium

You start this project for the first time. Which name does `docker volume ls` show for its volume?

```yaml
name: depot

services:
  counter:
    image: depot-counter:1
    volumes:
      - stock:/data

volumes:
  stock:
```

Write the exact text, with the same capital letters and spaces.

## Question 9

`quiz-junior-09` · Difficulty: medium

Two containers are running, and both mount the named volume `labels` at `/labels`, with the same user. The first one writes `/labels/today.txt`. What does the second one find at that path?

- a) Nothing, because each container has its own copy of the volume
- b) Nothing until it restarts, because mounts are read at the start
- c) An error, because the first container has reserved the volume
- d) The new file, because both containers see the same folder

## Question 10

`quiz-junior-10` · Difficulty: easy

The engine is stopped on your machine. `docker image ls` still lists your images, because the client keeps that list.

True or false?

## Question 11

`quiz-junior-11` · Difficulty: medium

Two tasks run every night. This is the output of `docker ps --all` in the morning, without some columns. What do you do first?

```text
STATUS                   NAMES
Exited (0) 5 hours ago   night-import
Exited (1) 5 hours ago   night-labels
```

- a) Run `docker logs night-labels`, because this task reported an error
- b) Run `docker logs night-import`, because a stopped container has failed
- c) Run `docker exec night-labels ls`, to look at the files of the failed task
- d) Run `docker rm night-labels`, so that the next night starts without the error

## Question 12

`quiz-junior-12` · Difficulty: hard

An image has no `USER`. A colleague says: "the program is root only inside the container, so it is not the root of the machine". Which answer is correct for Docker Engine on Linux with its default settings?

- a) Correct: Docker gives another number to root in each container
- b) Correct: without `USER`, Docker chooses a regular user
- c) Wrong: it is user 0 on both sides, with a limited view
- d) Wrong: it can already read every file of the machine

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
