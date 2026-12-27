# Mid-level Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (4 minutes)

In a study project with an API and PostgreSQL, the first start failed about one time in three. The README said "if it fails, run it again". I looked at the states and saw that the API tried to connect while the database was still preparing its files. Someone had already tried a `sleep`. I added a health check to the database and changed `depends_on` to wait for `service_healthy`. To prove it, I removed the volumes and started the project ten times before the change and ten times after it: three failures before, and none after. The cost is that the start waits a few seconds more on a new volume. I also deleted that sentence from the README, because the file now guarantees it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Describes the problem with evidence, not only the change
- Measures or tests before and after
- Mentions a cost or a rejected option
- Says what was their own work, in less than four minutes

## Stage 2: Concepts (9 minutes)

One: they belong to different moments. The token is for the build, so I use `RUN --mount=type=secret`: the command reads the file, and the file does not stay in the layer. The password is for the container, so I use a Compose secret, a file in `/run/secrets`, and the program receives only the path. I never put them in `ARG`, `ENV`, a copied file or Git. `ARG` stays in the history of the image, and variables appear in `docker inspect`.

Two: the volumes, the networks and the images stay. The writable layer, the log and the variables of the old container go away with it. So before an update I check that every important file goes to a volume, and I copy the log if I still need it. For a moment there is no API, and the clients must accept that or try again.

Three: a digest guarantees the same content, today and on another machine. It does not say that the content is good, and it does not bring corrections. A pinned image gets old in silence, so I pin it and also plan the update as a reviewed change, with the build and the tests.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Separates a secret of the build from a secret of the container
- Says where a badly placed secret can be read
- Names what is lost with the container, including the log
- Presents pinning and updating as two parts of one habit

## Stage 3: Reviewing a Compose file (10 minutes)

The cause is `DB_HOST: localhost`. Inside `tracker`, `localhost` is its own container. The name must be `db`, the name of the service, and the port stays 5432. After that, a new volume or a slow machine would show another problem: the short form of `depends_on` waits only for the start, so I would add a health check with `pg_isready` and `condition: service_healthy`.

Then I order the rest by risk. First, `5432:5432` and `8200:8200` have no address, so the whole network reaches the database and the API. The API does not need the port of `db`, so I would remove it, and publish 8200 on `127.0.0.1`. Second, the password is written twice in a file that goes to Git. I would use a file secret for both services and change the password. Third, `db` has no named volume. The image creates one without a name, and after `docker compose down` the next container starts empty, so the data seems to disappear.

Last, the barriers and the maintenance: a digest for the image, `read_only`, `cap_drop` and a user without root. I would ask for the first three points in this pull request and offer to do the last group in another one, so that this one stays small. Before I approve, I would read `docker compose config` and start it once with an empty volume.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Finds `localhost` first and explains whose address it is
- Sees the open ports, the password in the file and the missing volume
- Orders by who can reach it and what is lost, not by the order of the lines
- Separates what blocks the pull request from what can come later
- Says how to test the result

## Stage 4: A container keeps restarting (12 minutes)

Code 1 means that the program itself reported an error, so nobody killed it, and `false` discards the memory. The restart policy only repeats the same failure. The log names it: the program cannot open `/data/outbox.log`.

The last two outputs give the cause. The process is user 10001, and the file belongs to user 0, with writing only for its owner. The old version ran as root and created it. The new image probably prepares `/data` with the right owner, but Docker copies that owner only to an empty volume, and this one has months of files.

First I stop the service, so that the volume does not change, and I make a copy of it. I would not go back to root as the final solution. The file can be read by others, so I create a new volume and use the new image to copy the file from the old volume, mounted read-only. Whoever copies becomes the owner. Then I compare the two files, point the service to the new volume and start it. I keep the old volume until the team confirms the list. If the parcels cannot wait, starting the previous image again is a fair temporary step, with a date to finish.

For the future, I would test an update with a copy of a volume that is already in use, not only with an empty one, because the empty one always works. I would also give the policy a limit or an alert on the number of restarts: 214 attempts happened, and nobody knew.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Reads the code, `OOMKilled` and the log, and says what each one discards
- Connects the release to the owner of the files in an old volume
- Protects the data before the repair, and never removes the volume
- Repairs the owner, instead of staying as root or using `chmod 777`
- Proposes a test or an alert that would have found it

## Stage 5: A slow build (6 minutes)

I measure first. I change one line of code and build with `--progress plain`, to see which steps are `CACHED` and which one takes the time. I use `docker history` to see which step brings the megabytes. The two problems can have different causes.

For the time, I expect the code to be copied before the installation of the packages. Copying the lock first and the code last is a change of a few lines, and it helps every person on every build, so I start there. I also check the size of the context and `.dockerignore`.

For the size, I look at the base image and at the build tools. The `slim` variant is often enough, and a second stage can leave the compiler out. I run the tests after each change, because a library can miss something in a smaller base.

At the end I show the same two numbers, before and after, for the same change of one line. I do not promise a percentage: if the packages of the API are large, the image stays large, and I say so.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Measures before changing, and separates time from size
- Starts with the change that costs little and helps every build
- Mentions the order of the steps, the base image and a second stage
- Compares the same case before and after, without promising a number

## Stage 6: A situation at work (4 minutes)

I would not start with "no". I would ask which operation fails and ask to see the message, because that is the fastest way to a real solution. Then I would say what the option costs: it removes almost all the barriers between the container and the machine, so a flaw in this service becomes a flaw in the server. And "next week" rarely has a date or an owner. I would offer an alternative with a time limit: let us look at the error together for thirty minutes. It is often the owner of a folder or a missing `tmpfs`. If we do not find it, I would prefer to keep the current version in production and release tomorrow. If the person still wants to go on, the decision is not mine alone, so I would take it to whoever is responsible for the server, with the facts and without drama.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks for the real error before discussing the solution
- Explains the risk in terms of what someone could do, with respect
- Offers an alternative that takes the release into account
- Knows who must decide if there is no agreement

**Lesson:** [Using the Build Cache](../../../../modules/m02/layer-cache/README.md), [Users and File Permissions](../../../../modules/m03/file-permissions/README.md), [What localhost Means](../../../../modules/m04/localhost-in-containers/README.md), [Startup Order and Readiness](../../../../modules/m05/startup-order/README.md), [Validating a Compose File](../../../../modules/m05/validating-compose/README.md), [Database Credentials](../../../../modules/m06/database-credentials/README.md), [Secrets During the Build](../../../../modules/m07/build-secrets/README.md), [Dropping Privileges](../../../../modules/m07/dropping-privileges/README.md), [Restart Policies](../../../../modules/m08/restart-policies/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
