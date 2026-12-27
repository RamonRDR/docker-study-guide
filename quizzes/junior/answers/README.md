# Junior Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** b) It still fails, because the container uses the kernel of the server

It still fails. The image brings the files of the distribution, and the container uses the kernel of the server. The function would need another machine or virtual machine with a newer kernel. It is not a question of permissions: a container without limits would still find the same old kernel.

**Lesson:** [Why Containers](../../../modules/m00/why-containers/README.md)

## Question 2

**Answer:** c) 215 MB, because only the writable layers are separate

The three containers read the same 200 MB of the image, which exists once. Only the writable layers are separate, so you add 5 MB for each one: 215 MB. A container is not a full copy of the image, so 615 MB is too much. The files do not go into the image or into a common layer either, so the three files all count.

**Lesson:** [Image and Container](../../../modules/m01/image-and-container/README.md), [Image Layers](../../../modules/m01/layers/README.md)

## Question 3

**Answer:** True

The file is in the writable layer, which lives as long as the container. Stopping ends the process and removes nothing. What deletes the file is `docker rm`, and a new container from the same image would not have it. The answer would be different with a `tmpfs` at `/tmp`, which is emptied at each stop.

**Lesson:** [Data That Disappears](../../../modules/m03/ephemeral-data/README.md), [Container Lifecycle](../../../modules/m01/container-lifecycle/README.md)

## Question 4

**Answer:** `order shipped today`

What comes after the image name replaces `CMD` and is added to `ENTRYPOINT`. So `pending` disappears, and the container runs `echo order shipped today`. Without arguments, it would print `order pending`.

**Lesson:** [CMD and ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.md)

## Question 5

**Answer:** a) Both print Monday, the day when the image was built

`RUN` works once, during the build, and its result is saved in the image. `CMD` works at each start, but here it only shows the saved file, so both containers print Monday. To see the current day, `date` itself would have to be the command of the container.

**Lesson:** [Your First Dockerfile](../../../modules/m02/first-dockerfile/README.md)

## Question 6

**Answer:** d) `http://127.0.0.1:9000`

In `127.0.0.1:9000:5000`, the parts are the address of the machine, the port of the machine and the port of the container. The browser is on the machine, so it uses 9000. Port 5000 exists only inside the container. The name `desk` works for other containers of the project, not for the browser.

**Lesson:** [Publishing Ports](../../../modules/m04/publishing-ports/README.md), [Running Stockyard](../../../modules/m00/running-stockyard/README.md)

## Question 7

**Answer:** b) `docker compose down`

`docker compose down` removes the containers and networks of this project and keeps the images and the named volumes. `docker compose stop` ends the processes but removes nothing. With `--volumes`, the data would be deleted too. `docker system prune` would reach the stopped containers of every other project on the machine.

**Lesson:** [Daily Compose Commands](../../../modules/m05/compose-commands/README.md), [What Is Left Behind](../../../modules/m00/daily-cleanup/README.md)

## Question 8

**Answer:** `depot_stock`

Compose joins the name of the project, `depot`, and the name of the volume in the file, `stock`, with an underscore. This keeps the data of two projects apart, even when both call their volume `stock`. The name of the service does not take part.

**Lesson:** [Your First Compose File](../../../modules/m05/first-compose-file/README.md), [Named Volumes](../../../modules/m03/named-volumes/README.md)

## Question 9

**Answer:** d) The new file, because both containers see the same folder

A named volume is one folder kept by the engine, and both containers see that same folder. The file appears at once, without a restart. Containers do not receive their own copy: only the writable layer is private. The engine does not reserve the volume for one container either, so the programs must agree on who writes what.

**Lesson:** [Named Volumes](../../../modules/m03/named-volumes/README.md)

## Question 10

**Answer:** False

The client only sends requests and shows answers. The images, containers, networks and volumes belong to the engine, so the command fails with "Cannot connect to the Docker daemon". The images are not lost: they appear again when the engine starts. A command such as `docker --version` works without the engine, because it asks only the client.

**Lesson:** [Client, Engine and Registry](../../../modules/m00/client-and-engine/README.md)

## Question 11

**Answer:** a) Run `docker logs night-labels`, because this task reported an error

Code 1 says that the program of `night-labels` reported an error, and its message is in the log, which stays while the container exists. `night-import` ended with 0, so being stopped is its normal end. `docker exec` needs a running container. Removing the container would delete the log before you read it.

**Lesson:** [Exit Codes and States](../../../modules/m08/exit-codes-and-states/README.md), [Foreground and Detached](../../../modules/m01/foreground-and-detached/README.md)

## Question 12

**Answer:** c) Wrong: it is user 0 on both sides, with a limited view

The numbers of the users are shared with the machine, and root is number 0 in both. The container limits what this user sees and can ask for, so it does not control the machine from the start. But if the isolation fails, the program arrives with number 0. A regular user, such as `USER 10001:10001`, reduces what the same flaw can do.

**Lesson:** [What Containers Isolate](../../../modules/m07/what-containers-isolate/README.md), [Running Without Root](../../../modules/m07/running-without-root/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
