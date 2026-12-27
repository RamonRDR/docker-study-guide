# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Senior

**How to use.** Reserve 60 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-senior` · Difficulty: hard

## Stage 1: Opening (5 minutes)

Tell me about a technical decision with containers that had a real cost. Which options did you have, what did you give up, and what would you do differently today?

## Stage 2: Design: a small API and its database (18 minutes)

Twelve bicycle repair shops will use an API to book repairs, with PostgreSQL. There are about 40 users, from 8:00 to 19:00. The company has one server and three developers, and no operations team. They can lose at most one hour of bookings and can wait half a day if the server is lost. Design the setup with Docker, from the image to the backup. First tell me what you would ask. Say what you leave out on purpose.

## Stage 3: Reviewing a multi-stage Dockerfile (12 minutes)

The author says: "it has two stages, so the token and the tools stay out of the final image". The service runs in two copies, and the folder of the project has a `.git` folder and no `.dockerignore`. Is the sentence true? Review the file, order your findings by risk and say what you would accept for now.

```dockerfile
FROM python:3.12 AS build
ARG FEED_TOKEN
WORKDIR /srv
COPY . .
RUN python tools/fetch_wheels.py "$FEED_TOKEN" && pip install --target libs wheels/*.whl

FROM python:3.12-slim
WORKDIR /srv
ENV PYTHONPATH=/srv/libs
COPY --from=build /srv .
HEALTHCHECK CMD ["python", "-c", "import server"]
CMD ["sh", "-c", "python migrate.py && python server.py"]
```

## Stage 4: An incident: the data is gone (10 minutes)

It is 9:10 on a Monday. On Sunday, someone reorganized the folders of the server and started the rental service again. The API is healthy, but the list of rentals is empty, and customers are already creating new ones. You have these outputs. What do you do in the first ten minutes, what is the cause, and what do you change afterwards?

```text
$ pwd
/opt/rental-2026

$ docker compose ps --format "{{.Name}}: {{.Status}}"
rental-2026-api-1: Up 14 hours (healthy)
rental-2026-db-1: Up 14 hours (healthy)

$ docker volume ls --filter name=rental
DRIVER    VOLUME NAME
local     rental-2026_data
local     rental_data

$ head -n 3 compose.yaml
services:
  api:
    image: registry.example.com/rental/api:4.2
```

## Stage 5: Decisions for a team (10 minutes)

Two decisions, about five minutes for each one. One: your team maintains twenty services, and their base images were last updated a year ago. A scanner shows 340 findings. What is your plan for the next three months? Two: another team asks you to mount the socket of the engine in a dashboard container, so that everyone can see the logs. What do you answer?

## Stage 6: Your questions (5 minutes)

What would you ask us, to know how we run our services? Give at least three questions, and say what each answer would tell you.

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
