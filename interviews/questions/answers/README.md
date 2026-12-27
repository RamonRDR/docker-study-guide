# Technical Interview Questions: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Junior

### Question 1

A colleague edited a file inside a running container, and the change disappeared the next day. Use this case to explain the difference between an image and a container.

An image is the package: the files and the command to start. It does not change when it runs. A container is one execution of that package, with a private layer on top for everything that it writes. My colleague changed a file in that layer. The change survives a stop and a start of the same container. But if somebody updated the service, for example with `docker compose down` and `up`, the old container was removed, its layer went with it, and the new one started again from the image.

So I would first confirm it: `docker ps` shows when the current container was created. Then I would put the change where it belongs. If it is code, it goes into the project, and we build a new image. If it is a setting, it can be a variable. If it is data, it needs a volume. Editing inside a container is fine for a quick experiment, as long as nobody expects it to last.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that the image does not change and that the container has a layer of its own
- Explains that the layer is lost when the container is removed, not when it stops
- Looks for a fact that confirms the cause, such as the creation time
- Says where the change should go: image, variable or volume

**Lesson:** [Image and Container](../../../modules/m01/image-and-container/README.md), [Data That Disappears](../../../modules/m03/ephemeral-data/README.md)

### Question 2

What is the difference between `RUN` and `CMD`? What happens if you use the wrong one?

The difference is the moment. `RUN` executes while I build the image, and its result is saved in a layer. I use it to install packages or prepare files. `CMD` executes nothing in the build. It records the command that each container runs when it starts.

If I start my API with `RUN python server.py`, the build never ends, because the server waits for requests and the builder waits for the server. In the opposite case, if I put `pip install` in `CMD`, the image is ready quickly, but each container downloads the packages again at the start. It becomes slow, needs the internet, and can receive another version next week. Also, only the last `CMD` counts, so the one that starts the server would be replaced or forgotten.

There are cases in between. A database migration looks like preparation, but it needs the real database, which does not exist during the build. So it runs in a container, before the API. My question is always: does this belong to the package, or to one execution?

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Separates the moment of the build from the start of the container
- Says that the result of `RUN` stays in the image
- Describes a real consequence of using the wrong one
- Decides a case in between, such as a migration, with a reason

**Lesson:** [Your First Dockerfile](../../../modules/m02/first-dockerfile/README.md), [CMD and ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.md)

### Question 3

You change one line of your code, and the build installs all the packages again. Why does it happen, and how do you correct it?

Docker reuses the result of a step only if nothing that it depends on has changed, and after the first step that changes, all the others run again. The usual cause is `COPY . .` before `pip install`. My line of code changes the content of that copy, so the installation, which comes later, loses its cache.

I would put first what changes rarely. In a Python project, I copy only `requirements.txt`, install the packages, and copy the code at the end. Then a change in the code repeats only the last copy, which takes a second. The packages are installed again only when the list changes, and that is what I want.

If it still happens, I look for a file that changes by itself in the first copy, such as a log or a folder `.git`, and refuse it in `.dockerignore`. To prove the correction, I build twice with a small change in between and look for `CACHED` next to the installation. I would not solve it by removing packages or by never rebuilding.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains that a changed step repeats the ones after it
- Finds the cause in the order of the copy and the installation
- Proposes to copy the list of packages before the code
- Says how to prove that the cache works again

**Lesson:** [Using the Build Cache](../../../modules/m02/layer-cache/README.md), [Build Context and .dockerignore](../../../modules/m02/build-context/README.md)

### Question 4

Your API runs in a container, `docker ps` shows it as `Up`, but the browser cannot open it. What do you check, and in which order?

`Up` says only that the process exists, so I follow the path of the call, from the outside to the inside. First, the ports in `docker ps`. If I see only `8080/tcp`, the port is documented but not published, and I must create the container again with `--publish 127.0.0.1:8080:8080`. If it is published, I compare the numbers: the second one must be the port that the program uses.

Then I read `docker logs`. The first lines often say the address. If it is `127.0.0.1:8080`, the program accepts only calls from its own container, and it should listen on `0.0.0.0`. The log also shows whether the program is still starting, or whether my call arrived and caused an error.

To divide the problem in two, I call the API from inside with `docker exec` and Python. If it answers there and not from my machine, the cause is the address or the port. If it does not answer there either, the cause is the program. I change one thing at a time and repeat the same call.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that `Up` does not mean that the service answers
- Checks if the port is published and if the numbers are right
- Explains why a program must not listen only on `127.0.0.1`
- Has an order, with a test that divides the problem

**Lesson:** [Publishing Ports](../../../modules/m04/publishing-ports/README.md), [What localhost Means](../../../modules/m04/localhost-in-containers/README.md), [Diagnosing a Connection](../../../modules/m04/network-diagnosis/README.md)

### Question 5

When do you use a named volume, and when a bind mount?

Both keep files outside the container, so they survive when it is removed. The question is who owns the folder. With a named volume, Docker creates and keeps it, and I know only its name. With a bind mount, I choose a folder of my machine, and the container works directly on it.

I use a named volume for the data of the application, such as the files of PostgreSQL. It does not depend on the folders of each person, and it receives the owner that the image prepared. I use a bind mount for development: I save a file in my editor and the container sees it at once, without a new build.

The bind mount needs more care, because the container can change or delete my real files. So I mount the smallest folder that works and add `readonly` when the program only reads. On another machine, the folder may not exist or may have another owner. Neither of them is a backup: if I remove the volume, the data is gone, unless I have a copy elsewhere.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says who chooses and manages the folder in each case
- Gives a typical use for each one
- Names a risk of the bind mount and how to reduce it
- Says that a volume is not a backup

**Lesson:** [Named Volumes](../../../modules/m03/named-volumes/README.md), [Bind Mounts for Development](../../../modules/m03/bind-mounts/README.md), [Volume Backup and Restore](../../../modules/m03/backup-and-restore/README.md)

### Question 6

Your project has one container, and a colleague asks why you wrote a Compose file instead of using `docker run`. What do you answer?

With `docker run`, the port, the volume, the variables and the security options are in a long command that lives in somebody's terminal history. If I forget the volume one day, the API starts normally and the data goes to the wrong place. In a Compose file, those decisions are written in the repository. We review them like code, and everyone starts the same thing with `docker compose up`.

It also helps with changes. I edit the file and run the same command, and Compose creates the container again only if something changed. When the project receives a database, I add a service, and the API finds it by its name.

I would not use it for everything. To see the version of Python or test an image for a minute, `docker run --rm` is shorter. And Compose does not make a bad option good: a port open to the network is as open in the file as in the command. The difference is that in the file somebody can see it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that the decisions become visible, repeatable and reviewed
- Gives a concrete error that the file prevents
- Mentions how a change or a second service becomes easier
- Says when `docker run` is still the better choice

**Lesson:** [Your First Compose File](../../../modules/m05/first-compose-file/README.md), [Daily Compose Commands](../../../modules/m05/compose-commands/README.md)

### Question 7

The same Dockerfile works on your machine and fails on your colleague's. Both start with `FROM python:3.12-slim`. How can that be?

The first suspect is the tag. `3.12-slim` is a name that moves: its owner points it to a new image when there are corrections. If I downloaded it in March and my colleague did it yesterday, we have two images with the same name. I would compare the digests on both machines, with `docker image ls --digests`. The digest comes from the content, so if it is different, the images are different.

To correct it, I write the tag and the digest together in the `FROM`: the tag for people and the digest for Docker. Then both machines use the same base. The price is that we no longer receive corrections by ourselves, so somebody must update the digest from time to time, as a small change that we test.

If the digests are equal, I look at the next differences: packages without a fixed version, a private file that exists only in my folder and enters with `COPY . .`, or another processor, such as `arm64` in a Mac and `amd64` in mine.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains that a tag can point to another image over time
- Compares the digests to confirm it, instead of guessing
- Proposes the tag with the digest and names the price of it
- Has another hypothesis if the digests are equal

**Lesson:** [Tags and Digests](../../../modules/m01/tags-and-digests/README.md), [Updating Pinned Images](../../../modules/m07/updating-images/README.md)

### Question 8

A container in use gives wrong answers. How do you look inside without making things worse?

I start with what only reads. `docker logs --since 10m` shows what the program said about the last requests. `docker inspect` shows how the container was created: which image, which variables and which volumes. Many wrong answers come from there, for example a variable that points to the test database. None of these commands runs anything inside.

If I need to see what the program sees, I use `docker exec` with a command that only reads, such as listing a folder. I remember that it is a new process in the same container, so it uses its memory, and a wrong command could change the data.

I would not edit a file there to repair it. The next container would not have the change. I also would not restart first, because the restart can remove the evidence, such as files in memory. I am careful with what I paste in a chat too, because `docker inspect` can show passwords. If users are suffering, I tell the team, save the log, and only then go back to the last good version.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Starts with commands that only read, and says what each one shows
- Knows that `docker exec` runs a process inside and can change things
- Refuses to repair by hand inside the container, with a reason
- Protects the evidence and the secrets

**Lesson:** [Looking Inside](../../../modules/m01/exec-and-inspect/README.md), [Useful Logs](../../../modules/m08/useful-logs/README.md)

## Mid-level

### Question 9

Should the health check of an API also test the database? Defend your choice.

It depends on who uses the answer and what they do with it. If Compose uses it to decide when another service can start, I want to know that the API can really serve, so testing the database makes sense. If a tool uses it to restart the container, I do not want the database in it. When the database stops for a minute, all the copies of the API would become `unhealthy` and be restarted, although they are fine. A restart would not repair the database, and it would add load when it comes back.

When I can, I offer two addresses. One says "the process answers" and touches nothing else. The other says "I can do my work" and makes a very cheap query, with a short timeout.

In a small project with Compose, where Docker only shows the state, one check that includes the database is enough. I would still make sure that it can fail. A check that runs `python --version` is always green and proves nothing.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Decides by who uses the result and what action follows
- Explains how a check of the database can cause useless restarts
- Proposes a separation between "alive" and "ready", or says when one is enough
- Says that a check must be cheap and must be able to fail

**Lesson:** [Health Checks](../../../modules/m02/healthcheck/README.md), [Connecting API and Database](../../../modules/m06/connecting-api-and-database/README.md)

### Question 10

Your Compose file already has `depends_on` with `service_healthy`. Does the API still need to handle a database that does not answer?

Yes. `depends_on` works at one moment only, when Compose starts the services. It is useful there: without it, the API or the migration would connect to a server that is still preparing its files. But after that, Compose does not watch the relation. If the database restarts at three in the morning for an update, nobody stops the API and starts it again in the right order.

So the program needs its own behavior. I would give the connection a short timeout, such as 3 seconds, so that the requests do not pile up. I would answer 503, which tells the client that the problem is temporary. And the next request must be able to open a new connection, because a pool can keep connections that are already dead.

I would test it: with the project running, I use `docker compose stop db`, call the API, start the database again and call once more. The API should fail quickly and recover alone. I would be careful with automatic repetition of writes, because the first attempt may have been saved.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that `depends_on` acts only at the start
- Gives a situation in which the database stops later
- Describes the behavior of the program: timeout, clear error and new connection
- Proposes a test that stops the database and starts it again

**Lesson:** [Startup Order and Readiness](../../../modules/m05/startup-order/README.md), [Connecting API and Database](../../../modules/m06/connecting-api-and-database/README.md)

### Question 11

Your project has two secrets: a token to download private packages during the build and the password of the database. How do you give each one to the container that needs it?

They live at different moments, so I treat them separately. The token is needed only in one step of the build. I use a build secret: `RUN --mount=type=secret` lends the file to that command, and it is not saved in the image. I would not use `ARG`, because the value stays in the history, and I would not copy the file and delete it later, because the first layer keeps it.

The password is needed while the container runs. In Compose, I declare a secret from a file, give it only to the services that use it, and the program reads it in `/run/secrets`. A variable is simpler, but it appears in `docker inspect` and can end up in an error report. The file on my machine stays out of Git.

This has limits. A Compose secret is a mounted file, not encrypted, so whoever controls the engine can read it. And if a secret was once in an image or in Git, I do not only clean it: I change it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Separates the secret of the build from the secret of the running program
- Uses a build secret and says why `ARG` or copy and delete fail
- Gives the password by a file, only to the services that need it
- Knows the limits, and changes a secret that was exposed

**Lesson:** [Database Credentials](../../../modules/m06/database-credentials/README.md), [Secrets During the Build](../../../modules/m07/build-secrets/README.md), [Build Time and Run Time](../../../modules/m03/build-args-and-runtime/README.md)

### Question 12

Every deployment is slow because this service takes ten seconds to stop. What does the output below tell you, and what do you do?

Ten seconds is the default patience of `docker stop`, and 137 is 128 plus 9, the code of SIGKILL. So the program did not end by itself: Docker asked with SIGTERM, waited, and killed it. `OOMKilled` is false, so memory is probably not the cause. The slow deployment is the smaller problem. The program loses whatever it was doing at that moment.

The process list shows why. PID 1 is a shell, and Python is its child. The shell receives the signal and does not pass it on. I would look at the start script and put `exec` before the last command, so that Python takes the place of the shell.

This may not be enough. As PID 1, a program without its own handler ignores SIGTERM, so I would check that the server handles it. Most web servers do. To confirm, I stop the container again: it should take a moment and give the code 0. Reducing the waiting time would make the deployment quick, but would only kill the program sooner.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Reads 137 as SIGKILL and connects it with the ten seconds
- Sees in the output that the shell, and not Python, is PID 1
- Corrects with `exec` and checks that the program handles SIGTERM
- Says how to confirm, and why a shorter wait is not a solution

**Lesson:** [Signals and PID 1](../../../modules/m02/signals-and-pid-one/README.md), [Exit Codes and States](../../../modules/m08/exit-codes-and-states/README.md)

### Question 13

Somebody proposes to change the base image from `python:3.12-slim` to `python:3.12-alpine`, because it is smaller. How do you evaluate this?

I ask first which problem the size causes. The base is a layer that all our images share, so each machine downloads it once. If our packages have 300 MB, saving some 25 MB in the base changes little, and I would look at the packages first.

Then I look at compatibility. Alpine uses musl, another C library, and Debian uses glibc. A package with compiled code needs a version ready for musl. If there is none, `pip` tries to compile it, and then we need a compiler, more build time and perhaps another stage. A project with only pure Python packages would not notice this.

The smaller image also has fewer system packages, and that means fewer updates to follow. That is a real advantage. So I would not say no in general. I would build both versions of our project, run the integration tests in each one, and compare the final size, the build time and what broke. If the difference is small, I stay with the one that the team knows how to diagnose.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks which problem the size causes before accepting the change
- Explains the difference between musl and glibc for compiled packages
- Recognizes the real advantage of fewer packages
- Decides with a comparison of the own project, not with a general rule

**Lesson:** [Choosing a Base Image](../../../modules/m01/choosing-base-images/README.md), [Installing Python Dependencies](../../../modules/m02/python-dependencies/README.md)

### Question 14

An image of a small API has 1.2 GB. How do you find the cause and reduce it?

I measure before I change anything. `docker history` shows the size of each layer and the instruction that created it.

What I do depends on the line. If it is the base, perhaps somebody used the full Python image, and `slim` is enough. If it is `COPY . .`, I list the files inside: I have seen a folder of data and the Git history in an image. The correction there is `.dockerignore`. If it is the installation, I look for the compiler and the test tools, and move them to a build stage, so that only the result reaches the final image. If a file is created in one `RUN` and deleted in the next, its bytes are still there, and both must be in the same instruction.

After each change, I build, compare the size and run the tests, because a small image that does not work is not an improvement. I stop when the rest is really needed. If the packages of the API have 400 MB, that is a decision about the dependencies, not about Docker.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Measures the layers before proposing a change
- Connects each type of cause with its own correction
- Knows that a deletion in a later layer does not remove the bytes
- Checks that the image still works, and says when to stop

**Lesson:** [Image Layers](../../../modules/m01/layers/README.md), [Multi-Stage Builds](../../../modules/m07/multi-stage-builds/README.md), [Build Context and .dockerignore](../../../modules/m02/build-context/README.md)

### Question 15

Your tests can use SQLite in memory or PostgreSQL in a container. The application uses PostgreSQL. Which do you choose?

For everything that touches the database, I choose PostgreSQL, the same version as in production. The two are different in types, in constraints and in how they handle simultaneous writes. For example, SQLite normally accepts text in a column declared as integer, and PostgreSQL refuses it. A test with SQLite would be green, and the error would appear with a real user. Also, only a real PostgreSQL proves that my migrations work.

The container makes this cheap. I start the database with a separate project name, so its volume is not the one of development, wait until it is healthy, run the migrations, run the tests and remove everything, with the volume. That separation is important, because tests delete data.

The price is some seconds at the start, and a machine with Docker. So I would not use the database for a rule that is only a calculation: that one gets a unit test. If the suite becomes slow, I share one server among the tests and clean the tables between them, before I think of another database.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Gives a concrete difference that would hide a defect
- Mentions that the migrations are tested too
- Separates the test data from the development data
- Knows the price, and leaves out the tests that need no database

**Lesson:** [Testing Against a Real Database](../../../modules/m06/testing-with-containers/README.md), [Migrations and Seed Data](../../../modules/m06/migrations-and-seed-data/README.md)

### Question 16

Your team builds one image for development and another one for production, from two Dockerfiles. What is the risk, and what would you propose?

The risk is that we test one thing and deliver another. The two files start equal, somebody corrects one and forgets the other, and in a month they have different packages. Then "it works in development" says little about production.

I would propose one image, built once, and give it from outside what changes: the address of the database, the log level, the passwords. The image that passed the tests is the one that goes on, with the same digest. In Compose, the common part stays in `compose.yaml`, and a small second file has only what development needs, such as a bind mount with the code and automatic reloading.

A developer may need test tools that I do not want in production. For that, I would use one Dockerfile with two stages from the same base and the same lock of packages. The tests of delivery still run against the final stage. I would also look at the resolved configuration with `docker compose config`, because a forgotten development setting is the most likely accident.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains the risk of testing one image and delivering another
- Proposes one image with the configuration from outside
- Says where the differences of development live
- Accepts a justified difference and says how to control it

**Lesson:** [Environment Variables](../../../modules/m03/environment-variables/README.md), [Overrides and Profiles](../../../modules/m05/overrides-and-profiles/README.md), [A Reproducible Environment](../../../modules/m06/reproducible-environment/README.md)

## Senior

### Question 17

A product manager wants customers to upload Python scripts that we run in containers on our server. Is a container enough isolation?

Not alone, for code that we do not trust. A container is a process that shares the kernel with the server and with the other containers. A flaw in that kernel could give a script the whole machine, with the data of the other customers. For our own code, I accept that risk. For code of strangers, somebody will try it.

I would first ask if they need free Python. Perhaps a list of formulas solves it. If they do need it, I want a stronger boundary, such as a small virtual machine for each execution or a service made for this, on machines that hold nothing else of value.

Inside that, I still use a regular user, no capabilities, a read-only filesystem, limits of memory, processor and processes, a time limit, no network and no secrets. Each run starts clean and is removed at the end. These options reduce what a flaw can do. They do not replace the boundary. I would show the product manager both prices: the isolation, and an incident with customer data.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that containers share the kernel, and what follows from it
- Separates trusted code from code of strangers
- Proposes a stronger boundary and asks if the need is real
- Lists the options that reduce damage without calling them enough

**Lesson:** [What Containers Isolate](../../../modules/m07/what-containers-isolate/README.md), [Dropping Privileges](../../../modules/m07/dropping-privileges/README.md)

### Question 18

A scanner reports 40 vulnerabilities in your image, three of them critical. The release is tomorrow. What do you do?

I do not count the lines or ignore them. First I try the cheap step: is there a newer image for the same tag? I update the digest, build, run the tests and scan again. Often most of the list disappears.

For the critical ones that stay, I ask three questions. Does a correction exist? Does our program use that part? Can somebody reach it from outside? A flaw in a library that reads the requests of users can stop the release. A flaw in a command that is in the image, but that nobody can call, can wait for next week.

If one is reachable and has no correction, I look for a way to reduce it, such as removing the package or closing the path, and I take the decision about the date to whoever owns that risk. The rest goes into a list with a reason and a date. Then I would correct the real problem: the update of the base should be a small change every few weeks, and not a surprise one day before a release.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Tries the update of the base first and measures again
- Judges each serious line by correction, use and reach
- Records what stays, and takes the risk to whoever owns it
- Proposes a routine so that it does not happen on the last day

**Lesson:** [Updating Pinned Images](../../../modules/m07/updating-images/README.md), [Container Security Review](../../../modules/m07/security-review/README.md)

### Question 19

The team runs everything with Compose on one server, and somebody says that it is time for Kubernetes. How do you decide?

I ask what hurts today, with facts. How often were we out in the last six months, and why? Is the server full in the busiest hour? How long would we need if this machine were lost tonight?

If the pain is that updates interrupt the service for ten seconds, I can put a proxy in front of two copies. If the fear is losing the machine, a tested backup and a script that prepares a new one may be enough. If the server is full, a larger one is often cheaper than a new platform. An orchestrator solves other needs: several machines, a failed one replaced without a person.

It also has a price: somebody must learn it, update it and be called at night. With four people, a managed service is the only form that I would consider.

So I would write down the limit that would change my mind, for example "we need less than five minutes out per month". If we already passed it, I propose a trial with one service that is not critical.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Starts with the need and with facts, not with the tool
- Offers cheaper solutions for specific problems
- Names what an orchestrator gives and what it costs to operate
- Defines a limit that would change the decision

**Lesson:** [Beyond One Machine](../../../modules/m08/beyond-one-machine/README.md)

### Question 20

How do you choose the memory limit of a service that never had one?

I do not choose a round number. I first watch the service without a limit, in a period that includes its worst moment, such as the closing of the month. `docker stats` shows the use now, and a monitoring tool is better, because I need the peak and not the average. I also look at the shape: a line that grows for days is a leak, and a limit would only hide it behind restarts.

Then I add a margin. If the peak is 300 MB, I might start with 450 MB. The limits of all the services, plus the system, should fit in the machine. A limit that is too low kills a service in the middle of its work. One that is too high lets a defect hurt the neighbors, so I start with the services that matter less.

Before production, I repeat the largest real task under the limit. After that, I look for `OOMKilled` and for restarts. If the peak comes from one report that loads everything in memory, I prefer to change the report.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Measures the peak under real work before choosing
- Adds a margin and checks the sum on the machine
- Separates a leak from a normal peak
- Tests the limit and follows the evidence afterwards

**Lesson:** [Memory and CPU Limits](../../../modules/m08/resource-limits/README.md), [Exit Codes and States](../../../modules/m08/exit-codes-and-states/README.md)

### Question 21

At night, the disk of the server is 100% full, and a colleague is about to run `docker system prune --all --volumes`. What do you say?

I ask for two minutes. That command removes every stopped container, with its logs, every image without a container, and the unused volumes without a name. If the database is stopped because the disk is full, its container goes away, and so does the image to which we would return. Named volumes are not removed by that command in current versions, but I would not bet the data on that at night.

`docker system df` tells me where the space is, and it only reads. If it is the build cache, `docker builder prune` returns it, and we lose only time. If it is old images, I remove some by name and keep the last good version. Often it is neither: the log of a container without a limit can take the whole disk, and `system df` does not list it, so I also use the tools of the system.

I free enough space and check the database. The next day we correct the cause: a size limit for the logs, a cleaning routine with a filter, and an alert at 80%.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Stops the command and says exactly what it would remove
- Finds what uses the space with a command that only reads
- Chooses the smallest removal and protects data and the way back
- Corrects the cause afterwards: logs, routine and alert

**Lesson:** [Disk Usage and Pruning](../../../modules/m08/disk-usage/README.md), [Useful Logs](../../../modules/m08/useful-logs/README.md)

### Question 22

Somebody says: "The database is safe, because it is in a volume." How do you answer, and what plan do you propose?

The volume protects us from one thing: the replacement of the container. It does not protect from a broken disk, from `down --volumes`, or from a wrong `DELETE`, which the volume saves faithfully.

I ask the business two questions. How much work can we lose, and how long can we be out? If the answer is one day and two hours, a copy each night is enough. If it is five minutes, we need the continuous archiving of PostgreSQL or a managed database.

For the simple case, I run `pg_dump` in a temporary container, on the same network. It gives a consistent copy while the database works. The result goes to another machine, encrypted, with old copies kept for some weeks, because we can take days to notice an error. The job must report its failures.

Then the most important part: once a month, we restore the last copy in a new volume, count the rows and measure the time. Until we do that, I would say that we have files, and not that we have a backup.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says what a volume protects from and what it does not
- Asks how much data and how much time can be lost
- Makes a consistent copy and keeps it in another place
- Requires a restore that is tested and measured

**Lesson:** [Volume Backup and Restore](../../../modules/m03/backup-and-restore/README.md), [PostgreSQL in a Container](../../../modules/m06/postgresql-container/README.md)

### Question 23

A monitoring tool asks you to mount `/var/run/docker.sock` in its container, "only for reading". Do you approve it?

Not in this form. That file is the door of the engine, and the engine works as root. Whoever can talk to it can ask for a new container that sees all the files of the server. "Only for reading" does not help: `:ro` protects the file from being replaced or deleted, but the program can still send any request through it. So one flaw in this tool would give away the machine.

I ask what the tool needs to know. If it is the state and the memory of the containers, there are other ways. The services can offer their own metrics on an internal network, or an agent can run directly on the server, installed and updated by us.

If there is no alternative, I would put a small proxy in between, which accepts only the few read requests that the tool needs. Even that can expose information, because the configuration of a container can have secrets in variables. I would record the exception with an owner and a date to review it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Says that access to the engine is equal to control of the machine
- Explains why a read-only mount does not limit the requests
- Asks for the real need and offers alternatives
- If there is an exception, limits it and records who owns it

**Lesson:** [What Containers Isolate](../../../modules/m07/what-containers-isolate/README.md), [Container Security Review](../../../modules/m07/security-review/README.md)

### Question 24

The new version of an API renames a column of the database. How do you deliver it so that you can go back in five minutes?

The image is the easy half. I keep the digest of the current version, so that going back is one line in the Compose file. The database is the hard half: after the rename, the old image asks for a column that does not exist.

I would divide the change into three deliveries. The first adds the new column, copies the values and changes the API to write both and still read the old one. The second reads the new one. In both, the previous version still works, so I can go back at any moment. The third removes the old column, days later, when nobody uses it. Before that one, I make a backup, because it cannot be undone.

I would rehearse the migration with a copy of realistic size, because a large table can stay blocked for minutes. I also write down before the delivery what makes us go back, such as the rate of errors, and who decides.

If the system can stop at night and the table is small, one step with a backup is simpler.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Sees that the database, and not the image, blocks the way back
- Divides the change so that two versions work with the same tables
- Keeps the previous digest, and makes a backup before the final step
- Says when a simple stop is the better choice

**Lesson:** [Migrations and Seed Data](../../../modules/m06/migrations-and-seed-data/README.md), [Beyond One Machine](../../../modules/m08/beyond-one-machine/README.md), [Tags and Digests](../../../modules/m01/tags-and-digests/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
