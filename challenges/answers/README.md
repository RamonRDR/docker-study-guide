# Challenges: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. Price tags for a bakery

There are three messages, one behind the other. Python cannot open `tag.py`, because the command has the wrong name. Then it does not find `layouts/shelf.txt`. At the end it does not find `prices.csv`, which nobody copied.

The second one is the surprise. When the source is a folder, `COPY` takes what is inside it, not the folder. So `COPY layouts ./` leaves `shelf.txt` loose in `/srv`. Write the name again in the destination to keep the folder.

The build does not run the program and does not know which files it reads. It would complain about a source that does not exist, but not about a file that you forgot or a wrong name in `CMD`. This is why you run the image once before you say that it is ready.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY tags.py prices.csv ./
# COPY takes the content of a folder, so the destination repeats its name.
COPY layouts ./layouts
USER 10001:10001
CMD ["python", "tags.py"]
```

**Lesson:** [Your First Dockerfile](../../modules/m02/first-dockerfile/README.md), [Looking Inside](../../modules/m01/exec-and-inspect/README.md)

### 2. What the website must not show

Each defect has a different cause:

- `private` matches only at the top of the context. The recipe is two folders below, so it entered. `**/private` matches at any depth.
- `site/*.csv` names one folder, and the `*` does not cross to the next one. The orders of `site/cakes/spring` entered.
- The exception came before the rule. The last line that matches a file decides, so `**/*.draft` refused the example again.

The image prints four files: the pages of the bread and the cake, the example and the first page. The number alone would not help: the start has five files, and it is wrong in both directions.

A list of what may enter, with `*` first, is safer when the image needs few files. Here the site has many pages and receives new ones each week, so a list of refusals is less work. The price is that a new kind of private file will enter until somebody writes its rule.

```text
# Unfinished pages stay out at any depth; this example is published on purpose.
**/*.draft
!site/example.draft
# Private folders and exported orders, wherever they are.
**/private
**/*.csv
```

**Lesson:** [Build Context and .dockerignore](../../modules/m02/build-context/README.md)

### 3. The training room next to the shop

The project name is the most dangerous line. Compose recognizes its containers by the project and the service, not by the folder of the file. With `name: stockyard`, an `up` would replace the API of the shop with the training one, and a `down --volumes` would delete the stock of the shop.

The port only causes an error: two containers cannot publish port 8080 at the same address. An error that you see at once is the best kind.

The volume causes no error at all. A `name` inside `volumes` fixes the real name, so Compose does not put the project in front of it. With a new project name and the old volume, both APIs would write to the same file, and the exercises of the new employees would appear in the real stock. Without that line, the volume is `training-room_data`.

The answer still has one thing in common with the shop: the program is built from the same folder. That is what you want, because people practice with the version that they will use.

```yaml
# The project name separates the containers, the network and the volume.
name: training-room

services:
  api:
    build: ../../../../stockyard
    image: training-room-api:1
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8090}:8080"
    volumes:
      - data:/data
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  data:
```

**Lesson:** [Your First Compose File](../../modules/m05/first-compose-file/README.md), [Named Volumes](../../modules/m03/named-volumes/README.md), [Publishing Ports](../../modules/m04/publishing-ports/README.md)

### 4. The counter that forgets

Three lines are wrong, and only one of them would give an error:

- The file in `/tmp` is in memory. The program works, and the count is lost with the container.
- The volume without a name gives no error either. `down` removes the container and leaves that volume behind, without anyone who uses it. The next `up` creates another one, empty.
- The user `10002` is the one that fails, with "Permission denied", but only after you correct the path. The image gives the folder to `10001`, and a new volume receives the owner of that folder. In `/tmp`, everybody can write, so the first defect was hiding this one.

An error that appears after a correct change does not mean that the change was wrong. It can be the next cause.

A named volume survives `down`, but not `down --volumes`. It is also the only copy of the count, so it is not a backup.

```yaml
name: visitor-counter

services:
  counter:
    build: ../counter
    image: visitor-counter:1
    # The image gives the data folder to this user.
    user: "10001:10001"
    environment:
      COUNTER_FILE: /var/lib/counter/visits.txt
    volumes:
      - visits:/var/lib/counter
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  visits:
```

**Lesson:** [Data That Disappears](../../modules/m03/ephemeral-data/README.md), [Named Volumes](../../modules/m03/named-volumes/README.md), [Users and File Permissions](../../modules/m03/file-permissions/README.md)

## Mid-level

### 5. Alive is not ready

The check never asked the catalog anything. The `slim` image has no `curl`, so each check failed before it made a call, and the health log says `executable file not found`. An `unhealthy` service can be a good service with a bad check.

If you only change the program and keep `/alive`, everything looks better: the catalog is healthy after a second. But the kiosk then starts too early and receives the error 503. The check must ask what the dependent service needs to know, and here that is "do you have the products?".

With `/ready`, the start becomes the problem. The interval is 1 second and there are 3 attempts, so the catalog would be `unhealthy` before it finishes loading. The failures inside `start_period` do not count, and a success ends the wait. More `retries` would also work, but it would make a real failure slower to notice during the whole life of the service.

The last line is `condition: service_healthy`. The short list waits only until the container has started.

This protects the start, and nothing else. If the catalog stops an hour later, the kiosk needs its own way to try again.

```yaml
name: slow-catalog

services:
  catalog:
    build: ../catalog
    image: slow-catalog:1
    healthcheck:
      # "ready" fails while the products load; "alive" would answer too early.
      test: ["CMD", "python", "check.py", "/ready"]
      interval: 1s
      timeout: 2s
      retries: 3
      start_period: 15s
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  kiosk:
    build: ../catalog
    image: slow-catalog:1
    command: ["python", "kiosk.py"]
    depends_on:
      catalog:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

**Lesson:** [Health Checks](../../modules/m02/healthcheck/README.md), [Startup Order and Readiness](../../modules/m05/startup-order/README.md)

### 6. Three rooms and two doors

The answer of the shop is the same before and after: `shop > quotes > ledger`. What changes is everything that no user sees. Before, a flaw in `shop`, the only service that strangers can call, gave direct access to the books. Now `shop` cannot even resolve the name `ledger`, because a name exists only for those who share a network with it.

`quotes` is in two networks, but it does not join them. A container does not pass the traffic of one to the other. An attacker who controls `shop` would first need a flaw in `quotes`, which offers one kind of answer and not all of `ledger`.

With `internal: true`, `quotes` and `ledger` have no route to the internet, so stolen data has a longer way out. The price is that they cannot download anything either. A service that must call a supplier would need one more network.

One network called `back` for `quotes` and `ledger` together with `shop` would be simpler, and it is enough when all the services have the same value. Two are worth it here, because the books are worth more than the prices.

```yaml
name: three-rooms

services:
  shop:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: shop
      NEXT: http://quotes:8080
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    networks:
      - street
      - pricing
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  quotes:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: quotes
      NEXT: http://ledger:8080
    # The only service in both internal networks.
    networks:
      - pricing
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  ledger:
    build: ../rooms
    image: three-rooms:1
    environment:
      ROLE: ledger
    networks:
      - books
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

networks:
  street:
  pricing:
    internal: true
  books:
    internal: true
```

**Lesson:** [Isolating Services](../../modules/m04/isolating-services/README.md), [Several Services](../../modules/m05/services-and-networks/README.md)

### 7. One token, three leaks

The variable is the leak that people know. The other two are easier to miss:

- The arguments of a command are part of the configuration of the container, and `docker ps --no-trunc` prints them. On a normal Linux machine, the list of processes shows them too, even to a user who cannot use Docker.
- The test of a health check is stored in the same configuration. Somebody who cleaned only `environment` would think that the work was finished.

With the secret, the configuration has only a path. `COURIER_TOKEN_FILE` is not sensitive: it says where the file is and not what is in it.

The order matters in `courier.py`: the file wins over the argument. If you add the secret and forget to remove `command`, everything works and the leak stays. This is why you check the result with `docker inspect` and not only with a call.

Is it safe? It is safer. Whoever controls the engine can still read the file from inside the container. And a token that was visible must be considered known: the last step in real life is to ask the courier for a new one.

```yaml
name: courier-token

services:
  courier:
    build: ../courier
    image: courier-token:1
    # Only the path is visible; the program and its check read the file.
    environment:
      COURIER_TOKEN_FILE: /run/secrets/courier_token
    secrets:
      - courier_token
    healthcheck:
      test: ["CMD", "python", "check.py"]
      interval: 2s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

secrets:
  courier_token:
    file: ../courier_token.txt
```

**Lesson:** [Database Credentials](../../modules/m06/database-credentials/README.md), [Container Security Review](../../modules/m07/security-review/README.md), [Environment Variables](../../modules/m03/environment-variables/README.md)

### 8. The tests that never ran

The line of the tests is not in the output, because that stage never ran. The builder starts from the last stage and builds only what it needs. Nothing in the final image came from `test`, so the whole stage was skipped, without a warning.

The second reason is `|| true`, which turns any failure into a success. Probably somebody added it to get past a bad day. If you remove only this, nothing changes, because the stage still does not run. If you correct only the `COPY`, the tests run, fail, and the build goes on.

`COPY --from=test /srv/boxes.py ./` solves the first problem: the final stage now needs the other one, and receives exactly the file that was tested. The folder `tests` stays behind, because the program does not use it.

There is a limit. When nothing changed, the builder takes the result of the tests from the cache, which is right for tests that depend only on the files. It would be wrong for tests that call a database or another service, and a build has none of them. Many teams prefer to build the stage on its own, with `--target test`, in a separate step. Then the final image does not depend on the tests, and the team depends on nobody forgetting that step.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS test
WORKDIR /srv
COPY boxes.py ./
COPY tests ./tests
RUN python -m unittest discover -s tests

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
# This copy makes the final image depend on the tests: without it, the builder skips that stage.
COPY --from=test /srv/boxes.py ./
COPY pack.py ./
USER 10001:10001
CMD ["python", "pack.py"]
```

**Lesson:** [Multi-Stage Builds](../../modules/m07/multi-stage-builds/README.md), [Using the Build Cache](../../modules/m02/layer-cache/README.md)

## Senior

### 9. The environment that moved

At the start, the engine does not find `tabulate` at all, and the code is 127. With the `PATH`, it finds the file, and the message is `no such file or directory`. The file that is missing is another one. The first line of the script is `#!/build/venv/bin/python`: the interpreter by its path in the first stage, which does not exist in the final image.

A virtual environment is not a folder that you can move. Its scripts record the path where it was created. So create it in the build stage at the path that it will have at the end, and copy it to the same place. The interpreter inside the environment is a link to the Python of the image, so both stages also need the same Python in the same path. Here they share the base and its digest.

`python -c "import tabulate"` with the Python of the environment works even in the broken image. A test that only imports the package would not see the defect. Test with the command that the container runs.

Was the second stage worth it? With this small package written only in Python, it saves very little, because the final base also has `pip`. It pays when the installation needs a compiler or other tools. If it needs none, one stage and `--no-cache-dir` are easier to maintain, and I would say so in a review.

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /build
# The scripts of the environment record this path, so it must be the final one.
RUN python -m venv /opt/venv
COPY requirements.txt ./
RUN /opt/venv/bin/pip install --no-cache-dir --require-hashes --requirement requirements.txt

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY --from=build /opt/venv /opt/venv
COPY plants.csv ./
ENV PATH=/opt/venv/bin:$PATH
USER 10001:10001
CMD ["tabulate", "--header", "--sep", ",", "plants.csv"]
```

**Lesson:** [Multi-Stage Builds](../../modules/m07/multi-stage-builds/README.md), [Installing Python Dependencies](../../modules/m02/python-dependencies/README.md), [Exit Codes and States](../../modules/m08/exit-codes-and-states/README.md)

### 10. Half a parcel at each update

The lost parcels come from `stop_grace_period: 1s`. A good handler for SIGTERM is useless if the engine sends SIGKILL a second later, and the exit code is 137. Without the line, the default of 10 seconds would pass here, with parcels of 4 seconds, and fail in the warehouse. The value comes from the longest task, plus a margin. The price is an update that can take half a minute.

The other settings limit accidents of a different kind:

- `restart: unless-stopped` covers a crash and a restart of the machine. It would also hide a worker that falls every minute, so somebody must look at the number of restarts.
- `mem_limit` protects the neighbors on the machine. With `memswap_limit` equal to it, the worker does not use the disk as slow memory.
- `pids_limit` stops a program that creates processes without an end, which can block the whole machine.

A memory limit also brings back the first problem: a process that passes it receives SIGKILL, with no time to close the parcel. No setting of Compose solves that. The worker should look for open parcels when it starts, and be able to do one again without harm. A good stop makes this rare, but does not replace it.

```yaml
name: packing-worker

services:
  worker:
    build: ../packing
    image: packing-worker:1
    # The longest parcel takes 25 seconds; the default would allow only 10.
    stop_grace_period: 30s
    restart: unless-stopped
    mem_limit: 64m
    # Equal to the memory: no swap on top of it.
    memswap_limit: 64m
    pids_limit: 50
    volumes:
      - parcels:/parcels
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  parcels:
```

**Lesson:** [Signals and PID 1](../../modules/m02/signals-and-pid-one/README.md), [Memory and CPU Limits](../../modules/m08/resource-limits/README.md), [Restart Policies](../../modules/m08/restart-policies/README.md)

### 11. Two programs, one folder

Root ignores file permissions because of a capability, `DAC_OVERRIDE`, and not because of the number 0. With `cap_drop: ALL`, that capability is gone. The folder belongs to `10001`, its mode is `750`, and root is then only one more of "the others", who cannot even enter. The answer was never more power. It was the right identity.

The two services share the group `20000`. The camera, as the owner, writes. The gallery, by the group, enters and reads. `camera.py` creates the photos with the mode `640`, so nobody else can read them.

With `10001` in both, the gallery would be the owner too. A flaw in the service that shows photos could then delete them, and `ls` could not say who wrote each file. If the volume were also open for writing, nothing would be left between the flaw and the photos.

With the right users, the permissions already refuse the gallery. So why `:ro`? It does not depend on the mode of each folder. If a future version of the camera creates a folder that the group can write, the permissions open and the mount does not. The two errors are different, which helps in a diagnosis: `Permission denied` comes from the permissions, and `Read-only file system` from the mount.

The weak point is that these numbers are in two files. A comment in both, or a short test like the one of the checker, keeps them together.

```yaml
name: shared-photos

services:
  camera:
    build: ../photos
    image: shared-photos:1
    command: ["python", "camera.py"]
    # Owner of the folder: the only one that writes.
    user: "10001:20000"
    volumes:
      - photos:/photos
    healthcheck:
      test: ["CMD", "python", "-c", "open('/photos/harbor.txt')"]
      interval: 1s
      timeout: 3s
      retries: 5
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

  gallery:
    build: ../photos
    image: shared-photos:1
    command: ["python", "gallery.py"]
    # Another user in the same group: it reads and never writes.
    user: "10002:20000"
    volumes:
      - photos:/photos:ro
    depends_on:
      camera:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true

volumes:
  photos:
```

**Lesson:** [Users and File Permissions](../../modules/m03/file-permissions/README.md), [Dropping Privileges](../../modules/m07/dropping-privileges/README.md), [Running Without Root](../../modules/m07/running-without-root/README.md)

### 12. Switching versions with a way back

With the address corrected, some of the 20 answers come from blue and some from green, in a proportion that changes. Two containers have the alias `stock`, so the DNS of the engine gives both addresses. No error appears. In a real shop, the same product would show two different quantities, depending on the call.

This can be useful when both versions are equal: it is a simple way to share the calls. During a switch between versions that are different, it is a defect, unless somebody planned it.

So the alias goes only to green. `stock-blue` stays in the network and answers by the name of its service. `desk` depends on green with `service_healthy`, because a switch to a version that is not ready is only a planned failure.

To return, move the alias to `stock-blue` and run `docker compose up --detach`. Compose creates both containers again, because the aliases are part of their configuration, so there is a short interruption. A program that keeps a connection open, or remembers the address, also needs to reconnect. Without any interruption, you need a proxy in front of the two versions, or an orchestrator.

The way back has one more condition, which this file does not show: both versions must be able to use the same data. If green changed the tables in a way that blue does not understand, blue is running, but it is not a way back.

```yaml
name: version-switch

x-stock: &stock
  build: ../stock
  image: version-switch:1
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true
  healthcheck:
    test: ["CMD", "python", "ask.py", "1", "http://127.0.0.1:9000"]
    interval: 1s
    timeout: 3s
    retries: 10

services:
  stock-blue:
    <<: *stock
    environment:
      VERSION: blue
    networks:
      # Still running for a quick return, but without the shared name.
      shop:

  stock-green:
    <<: *stock
    environment:
      VERSION: green
    networks:
      shop:
        aliases:
          - stock

  desk:
    <<: *stock
    command: ["python", "desk.py"]
    environment:
      STOCK_URL: http://stock:9000
    networks:
      shop:
    healthcheck:
      disable: true
    depends_on:
      stock-green:
        condition: service_healthy

networks:
  shop:
    internal: true
```

**Lesson:** [Service Names and DNS](../../modules/m04/service-names-and-dns/README.md), [Startup Order and Readiness](../../modules/m05/startup-order/README.md), [Beyond One Machine](../../modules/m08/beyond-one-machine/README.md)

## Navigation

[Guide](../../README.md) · [Back to the questions](../README.md)
