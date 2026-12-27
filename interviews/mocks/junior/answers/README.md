# Junior Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (3 minutes)

While I was studying, I worked with a small inventory API in Python. On my machine it ran with version 3.12, and a friend had an older one, where it failed. I wrote a Dockerfile with the right base image, and then the same image started on both machines. What it did not solve was the data. In my first version, the items were in a file inside the container, and I lost them when I replaced the container to change a port. So I moved the file to a named volume. I also learned that the volume is not a backup, because there is still only one copy.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Tells one concrete case, with a program and its problem
- Explains what the container gave: the same version and files on every machine
- Names a limit, such as the data, without calling the container a solution for everything
- Tells it in less than three minutes

## Stage 2: Concepts (7 minutes)

One: the `docker` program is only the client, and it sends the request to the engine. The engine looks for the image among its own and, if it is missing, downloads it from the registry in its name, normally Docker Hub. Then it creates a container, with its own writable layer and network, and starts the main process. What the process writes to its standard output arrives in my terminal. When the process ends, the container stops.

Two: for the data, a named volume, because it lives outside the container. For the temporary files, a `tmpfs`, which stays in memory and disappears at the stop. For the settings file, a read-only bind mount of that one file, and not of the whole folder, because the program can read everything that I mount.

Three: without the address, Docker publishes the port on every address of the machine, so other people on the same network can call the service. With `127.0.0.1`, only my machine can. A development service often has no password, so I open it to others only when that is really needed.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Separates the client, the engine and the registry, in the right order
- Links the life of the container to its main process
- Chooses a different storage for each need, with the reason
- Says who can call the service with and without `127.0.0.1`

## Stage 3: Reviewing a Dockerfile (9 minutes)

I follow the life of the image. `python:latest` can be another Python next month, so I would write a version with its digest, and the `slim` variant, because this service does not need a compiler.

`COPY . /srv` takes everything, also `.env`, which then goes to anyone who has the image. I would copy only the files that I need and add a `.dockerignore`. The same line comes before `pip install`, so each change in the code installs all the packages again. I would copy `requirements.txt` first, install, and copy the code after it.

`ENV API_KEY` is the most serious point: the key is visible with `docker history` and `docker inspect`. I would take it out, give it to the container at run time as a file and replace the key, because the old one is already known.

`EXPOSE` is only a note, and it is fine. There is no `USER`, so the program runs as root; I would add `USER 10001:10001`. The last line is in the shell form, so the shell can be PID 1 and the program may not receive the stop signal. I would write `CMD ["python", "returns.py"]`, and the program should also handle SIGTERM. If I can do only one thing today, I start with the key and `.env`.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Finds at least four problems, and says the consequence of each one
- Sees that the key and `.env` stay in the image, and that the key must be replaced
- Explains the order of `COPY` and `pip install` with the cache
- Proposes the corrected lines, not only "this is bad practice"
- Says what comes first, and leaves alone what is right

## Stage 4: The service does not answer (7 minutes)

The first output says that the container is running, so the program did not end. The ports column shows `7000/tcp`, without an address of the machine. That is only the note of `EXPOSE`: the port was not published. The log says that the program listens on `0.0.0.0:7000`, so inside the container everything is right. The third one says that nobody accepts connections on port 7000 of the machine, which agrees with the first.

So the cause is the missing `--publish`. I cannot add it to a container that exists. First I would check with `docker diff` that it has no file that someone needs. Then I would remove it and create another one with `--publish 127.0.0.1:7000:7000`, and repeat the same `curl`.

To avoid the problem next time, I would put the port in a Compose file, so that nobody depends on remembering the option. If the log had said `127.0.0.1:7000`, publishing would not be enough, and I would change the address where the program listens.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says what each output proves, before proposing a change
- Separates `EXPOSE` from a published port
- Knows that the port is fixed when the container is created
- Publishes on `127.0.0.1` and repeats the same test at the end

## Stage 5: Your first week (4 minutes)

First I read the README and the two files, because starting a project runs what they say. I look for the ports, the volumes, the folders of my machine that are mounted and the variables that I must fill in. Then I run `docker compose config --quiet`, which finds errors without starting anything, and `docker compose up --build`. If it fails, I run `docker compose ps --all` to see which service stopped, and I read the log of that one first. I give myself a time limit, for example half an hour. After that I ask, and I bring the command, the message and what I already tried. If the README missed a step, I propose the correction, so that the next person does not lose the same time.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Reads the files before running them
- Has an order: state, log, and then a change
- Asks for help in time, with evidence
- Leaves the project better for the next person

**Lesson:** [Client, Engine and Registry](../../../../modules/m00/client-and-engine/README.md), [Your First Dockerfile](../../../../modules/m02/first-dockerfile/README.md), [Reviewing a Dockerfile](../../../../modules/m02/reviewing-a-dockerfile/README.md), [Named Volumes](../../../../modules/m03/named-volumes/README.md), [Publishing Ports](../../../../modules/m04/publishing-ports/README.md), [Daily Compose Commands](../../../../modules/m05/compose-commands/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
