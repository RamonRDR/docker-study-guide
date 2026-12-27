# Junior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Junior

**How to use.** Reserve 30 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-junior` · Difficulty: medium

## Stage 1: Opening (3 minutes)

Tell me about one program that you put in a container, at work or while you were studying. Which problem did the container solve, and what did it not solve?

## Stage 2: Concepts (7 minutes)

Answer each question in about two minutes. One: you type `docker run` with the name of an image. What happens until you see the output of the program? Two: a program must keep its data when the container is replaced, needs a folder for temporary files and must read a settings file of your machine. What do you use for each one? Three: why do we write `127.0.0.1` before the port in `--publish`?

## Stage 3: Reviewing a Dockerfile (9 minutes)

This Dockerfile builds, and the service answers. The folder of the project also has a `.env` file and no `.dockerignore`. Walk me through it from the first line to the last. What would you change, and why?

```dockerfile
FROM python:latest
COPY . /srv
WORKDIR /srv
RUN pip install -r requirements.txt
ENV API_KEY=not-a-real-key-55
EXPOSE 7000
CMD python returns.py
```

## Stage 4: The service does not answer (7 minutes)

A colleague started the service and cannot open it in the browser. These are the three commands that they ran on their machine. Explain what each output proves, find the cause and say how you repair it.

```text
$ docker ps --format "{{.Names}}: {{.Status}} | {{.Ports}}"
returns: Up 2 minutes | 7000/tcp

$ docker logs returns
returns listening on 0.0.0.0:7000

$ curl http://127.0.0.1:7000/health
curl: (7) Failed to connect to 127.0.0.1 port 7000 after 0 ms: Couldn't connect to server
```

## Stage 5: Your first week (4 minutes)

It is your first week here, and you receive a repository with a Dockerfile and a Compose file that you do not know. How do you start it for the first time, and what do you do if it does not work?

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
