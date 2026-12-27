# Senior Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (5 minutes)

In a study project that simulated a small shop, I moved the stock from SQLite to PostgreSQL. The options were to stay with one file in a volume, to use a database managed by a cloud provider, or to run PostgreSQL in a container next to the API. I chose the container, because the second copy of the API needed to write at the same time, and the project had no budget.

What I gave up was simplicity. Before, the project had one container and no password. After, it had startup order, migrations, a secret file and a backup that is no longer the copy of one file. I underestimated the backup: the first time that I tried to restore, the file existed, but it was from an empty database.

Today I would write the restore test before the change, not after it. I would also write down the condition that justifies the server, more than one writer, so that the next person can see when that reason is no longer true.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Presents at least two real options, with the reason for the choice
- Says what the decision cost, without hiding a mistake
- Shows a lesson that changes how they decide today
- Tells it in less than five minutes, with one example

## Stage 2: Design: a small API and its database (18 minutes)

I would ask three things. Is there personal data of customers? Who receives an alert at 8:00? Where can a copy of the data live outside this server? I assume names and phone numbers, one of the developers, and storage at another provider.

With these numbers, Compose on one server is enough. The night gives time for updates, and half a day is enough to rebuild a server if the files, the images and the backup are elsewhere.

**Image.** One image for the API, built and tested once, sent to a private registry and used by digest. A pinned `slim` base, a lock with hashes, a regular user, the exec form, and a health check that asks only the API.

**Services.** `db`, `migrate` and `api`, plus an entry point that receives HTTPS. Only the entry point publishes a port to the outside, and it needs that. `api` is on two networks, and `db` only on the internal one. `migrate` waits for a healthy `db`, and `api` waits for `migrate` to end well. All of them have `read_only`, `cap_drop: ALL`, `no-new-privileges`, a memory limit with a margin, log limits and `unless-stopped`, except `migrate`, which ends.

**Secrets.** Files outside Git, one password for each environment, and a written way to change them.

**Data.** A named volume with a fixed project name. To lose at most one hour, a nightly copy is not enough: I run `pg_dump` every hour while the shops are open, and send it out of the server, encrypted. Once a month, someone restores it on another machine and counts the bookings. An alert says when a copy is missing.

**Operation.** An outside check of the address, an alert for restarts and disk, and a fixed day each month for the image updates. A deploy is a change of digest, and going back is the previous digest. A migration must therefore work with the old version too: first add a column, and remove the old one only in a later release.

I leave out an orchestrator, a second server and a continuous copy of the database. They solve problems that this company does not have, and three people would have to maintain them. I would review this if the shops start to work at night, or if half a day without service becomes too expensive.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks before designing, and says what is assumed
- Links each choice to a number of the case, such as one hour or half a day
- Covers networks, startup order, secrets, limits and the user of the processes
- Has a backup outside the server, with a tested restore and an alert
- Says what is left out, and which change would reopen the decision

## Stage 3: Reviewing a multi-stage Dockerfile (12 minutes)

It is true only in part. The history of the final image does not show the token, because `ARG` belongs to the first stage. But the token stays in the history of that stage, which anyone can keep with `--target build`, in the terminal of whoever typed `--build-arg`, and perhaps in a build log. And the last stage copies the whole `/srv`, so all the source comes along, with `.git` and any private file of the folder.

My order is this. First, the private files: anyone with the image has the history of the project. I would write a `.dockerignore` that allows only what is needed and copy only the libraries and the code to the last stage. Second, the token: `RUN --mount=type=secret`, and a new token if the old one was in a shared log. Third, there is no `USER` in the last stage, so the service runs as root.

Then the operation. The command runs the migration at every start, and with two copies they can run at the same time; I would give it a service of its own. The shell is PID 1 and does not pass on the stop signal, so each stop takes ten seconds and can cut a request. The health check only imports the module: it passes with the service blocked, and it can even repeat work that the import does. It should ask the service.

Last, the bases have no digest and the packages have no hashes. I would not block an internal service for this, if there is a date for it. I would say what is right too: separating the stages was a good idea, and the final base is small.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Answers the sentence of the author with precision: true for the final history, false for the rest
- Sees that `COPY --from=build /srv .` brings the private files back
- Finds at least two operation defects: the migration, PID 1 or the health check
- Orders by risk, and says what can wait and until when
- Recognizes what is right and gives comments that the author can use

## Stage 4: An incident: the data is gone (10 minutes)

First I protect the data. I tell the team that nobody removes a volume or runs a prune, and I say to the users that the service is in maintenance. Then I stop the API, because each new rental makes the repair harder.

The outputs show two volumes. The Compose file has no `name`, so the project takes the name of its folder. The folder was `rental` and is now `rental-2026`, so Compose created another project with another volume, and that one is empty. The old data should be in `rental_data`. Before I believe it, I mount that volume read-only in a temporary container and look at the size and the dates of the files, and I make a copy of both volumes.

To return, I set `name: rental` in the file and start the service again. It uses the old volume, and I check a rental that I know. The rentals of this morning are in the other volume. I would not mix the two databases in a hurry: I export these few rows, someone from the business checks them, and we add them to the correct one. I keep `rental-2026_data` until this is done.

Afterwards I write what happened without blaming the person. The defect is a name that depended on a folder. I would fix the name of the project in every Compose file, and add an alert for a list that is suddenly empty, because `healthy` said only that the process answered. I would also check why the change was made on a Sunday, alone and without a check at the end.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Stops the damage first: no removal, no new writes, and a message to the users
- Explains the empty list with the name of the project and the two volumes
- Proves the idea by reading the old volume before changing anything
- Remembers the rentals created this morning
- Repairs the process, not only the name, and does not look for someone to blame

## Stage 5: Decisions for a team (10 minutes)

One: 340 is not a plan, and zero is not my goal. In the first two weeks, I separate the services that people outside can reach, and I update their base image first. Many findings come from the same few base images, so one new digest can remove a large part of the list. For what is left, I ask three questions: is there a correction, is the package in the final image, and can someone reach it?

In the second month, I make the update a routine. A tool opens a change with the new digest, the tests run, and a person reviews it. A service without tests gets at least one that starts it and calls it, because otherwise nobody will dare to update. In the third month, the rest follows, and we define a rule, for example at most 30 days between updates. What we accept has a reason, an owner and a date. I would show the age of the images to the managers, more than the number of findings.

Two: I answer no to the socket and yes to the need. Whoever can use the socket can create a container that sees the whole machine, so a flaw in the dashboard would give the server away. Mounting it as read-only does not help, because the orders still pass. What they need is to read logs. I would send the logs to a central place where each person has their own access, and the lines have no secrets. If that takes three weeks, I offer something smaller now, such as a daily export of the services that they follow. If someone still wants the socket, it is a risk of the whole server, and the person responsible for it must accept it in writing.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Turns the list into an order, by exposure and by correction
- Builds a routine that continues after the three months
- Explains why the socket is worth as much as the server, also as read-only
- Answers the need of the other team with a real alternative
- Says who accepts a risk, and leaves it in writing

## Stage 6: Your questions (5 minutes)

First: when did you last restore a backup, and how long did it take? A date and a number tell me that the data is safe. "We have backups" tells me that nobody has tried. Second: how does a change of one line arrive in production, and how do you go back? I want to know whether the server runs the same image that was tested, and whether going back is a habit or an adventure. Third: tell me about the last failure, and what changed after it. If the answer is the name of a person, the team hides mistakes; if it is a change in the process, it learns. I would also ask what you expect from me in the first three months, because I would like to start with the service that hurts the most, and not with the tool that I like the most.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks about facts, such as a date or an example, not about opinions
- Covers data, changes and failures
- Says what each answer would reveal
- Shows interest in the problems of the team, not only in tools

**Lesson:** [Signals and PID 1](../../../../modules/m02/signals-and-pid-one/README.md), [Volume Backup and Restore](../../../../modules/m03/backup-and-restore/README.md), [Isolating Services](../../../../modules/m04/isolating-services/README.md), [Your First Compose File](../../../../modules/m05/first-compose-file/README.md), [Migrations and Seed Data](../../../../modules/m06/migrations-and-seed-data/README.md), [Database Credentials](../../../../modules/m06/database-credentials/README.md), [Multi-Stage Builds](../../../../modules/m07/multi-stage-builds/README.md), [Secrets During the Build](../../../../modules/m07/build-secrets/README.md), [Updating Pinned Images](../../../../modules/m07/updating-images/README.md), [What Containers Isolate](../../../../modules/m07/what-containers-isolate/README.md), [Beyond One Machine](../../../../modules/m08/beyond-one-machine/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
