# Technical Interview Questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**How to use.** Answer aloud, in two or three minutes, before you open the answers. Then judge yourself with the rubric. Nobody else and no program grades you.

## Junior

### Question 1

`question-junior-01` · Difficulty: easy

A colleague edited a file inside a running container, and the change disappeared the next day. Use this case to explain the difference between an image and a container.

### Question 2

`question-junior-02` · Difficulty: easy

What is the difference between `RUN` and `CMD`? What happens if you use the wrong one?

### Question 3

`question-junior-03` · Difficulty: medium

You change one line of your code, and the build installs all the packages again. Why does it happen, and how do you correct it?

### Question 4

`question-junior-04` · Difficulty: medium

Your API runs in a container, `docker ps` shows it as `Up`, but the browser cannot open it. What do you check, and in which order?

### Question 5

`question-junior-05` · Difficulty: easy

When do you use a named volume, and when a bind mount?

### Question 6

`question-junior-06` · Difficulty: easy

Your project has one container, and a colleague asks why you wrote a Compose file instead of using `docker run`. What do you answer?

### Question 7

`question-junior-07` · Difficulty: medium

The same Dockerfile works on your machine and fails on your colleague's. Both start with `FROM python:3.12-slim`. How can that be?

### Question 8

`question-junior-08` · Difficulty: medium

A container in use gives wrong answers. How do you look inside without making things worse?

## Mid-level

### Question 9

`question-mid-01` · Difficulty: medium

Should the health check of an API also test the database? Defend your choice.

### Question 10

`question-mid-02` · Difficulty: medium

Your Compose file already has `depends_on` with `service_healthy`. Does the API still need to handle a database that does not answer?

### Question 11

`question-mid-03` · Difficulty: medium

Your project has two secrets: a token to download private packages during the build and the password of the database. How do you give each one to the container that needs it?

### Question 12

`question-mid-04` · Difficulty: medium

Every deployment is slow because this service takes ten seconds to stop. What does the output below tell you, and what do you do?

```text
PID   COMMAND
1     /bin/sh ./start.sh
7     python server.py

$ docker stop orders-api
$ docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" orders-api
137 false
```

### Question 13

`question-mid-05` · Difficulty: medium

Somebody proposes to change the base image from `python:3.12-slim` to `python:3.12-alpine`, because it is smaller. How do you evaluate this?

### Question 14

`question-mid-06` · Difficulty: medium

An image of a small API has 1.2 GB. How do you find the cause and reduce it?

### Question 15

`question-mid-07` · Difficulty: medium

Your tests can use SQLite in memory or PostgreSQL in a container. The application uses PostgreSQL. Which do you choose?

### Question 16

`question-mid-08` · Difficulty: medium

Your team builds one image for development and another one for production, from two Dockerfiles. What is the risk, and what would you propose?

## Senior

### Question 17

`question-senior-01` · Difficulty: hard

A product manager wants customers to upload Python scripts that we run in containers on our server. Is a container enough isolation?

### Question 18

`question-senior-02` · Difficulty: hard

A scanner reports 40 vulnerabilities in your image, three of them critical. The release is tomorrow. What do you do?

### Question 19

`question-senior-03` · Difficulty: medium

The team runs everything with Compose on one server, and somebody says that it is time for Kubernetes. How do you decide?

### Question 20

`question-senior-04` · Difficulty: hard

How do you choose the memory limit of a service that never had one?

### Question 21

`question-senior-05` · Difficulty: hard

At night, the disk of the server is 100% full, and a colleague is about to run `docker system prune --all --volumes`. What do you say?

### Question 22

`question-senior-06` · Difficulty: hard

Somebody says: "The database is safe, because it is in a volume." How do you answer, and what plan do you propose?

### Question 23

`question-senior-07` · Difficulty: hard

A monitoring tool asks you to mount `/var/run/docker.sock` in its container, "only for reading". Do you approve it?

### Question 24

`question-senior-08` · Difficulty: hard

The new version of an API renames a column of the database. How do you deliver it so that you can go back in five minutes?

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
