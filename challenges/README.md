# Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**How to use.** In each challenge you repair or write one file. The checker reads it, and with `--run` it also builds and starts it. Try before you open the solutions. A pass does not prove that an image or a project is secure.

## Junior

### 1. Price tags for a bakery

`challenge-junior-01` · Difficulty: easy

About 15 minutes. `tags.py` prints a shelf tag for each product of a bakery. It works on the machine of its author, but not in the container. The image builds without an error, and that is what makes it confusing.

The program expects this in `/srv`:

- `tags.py` and `prices.csv`, side by side.
- `layouts/shelf.txt`, with the folder.

Before you repair the Dockerfile, build the image and run it. Read the last line of the error, correct only its cause and repeat. How many different messages do you find? In the final file, use one `COPY` for the two files, with the program first, and another one for the folder.

Your work goes in `practice/m11/price-tags/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/price-tags
```

### 2. What the website must not show

`challenge-junior-02` · Difficulty: medium

About 20 minutes. The Dockerfile of a small website copies the whole folder `site`. The author wrote a `.dockerignore` to keep some files out, and two private files enter anyway. A page that should be there is missing.

These are the rules:

- Files that end in `.draft` stay out, in any folder. The only exception is `site/example.draft`, which is published on purpose.
- Folders called `private` stay out, wherever they are.
- Files that end in `.csv` have orders of customers, and stay out in any folder.

First, compare the files of the folder with the three rules and write the list of what should enter. Then build and run the image, which prints what did enter. Repair only `.dockerignore`, with patterns that start with `**/` and not with a list of file names.

Your work goes in `practice/m11/website-files/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/website-files
```

### 3. The training room next to the shop

`challenge-junior-03` · Difficulty: medium

About 20 minutes. The shop uses Stockyard on this machine, with the project `stockyard`, the port 8080 and the volume `stockyard_data`. A colleague copied its Compose file to give new employees a place to practice, and changed only the name of the image.

**Do not start this file before you repair it.** In Compose, it is the project of the shop, with the data of the shop.

The training copy must run at the same time as the shop and share nothing with it:

- The project is called `training-room`.
- It answers on port 8090 of this machine, unless `STOCKYARD_PORT` says another one. The port inside the container stays the same.
- Its data goes to a volume of its own, with the name that Compose creates from the project.

Before you use the checker, find with `docker compose config` the three lines that belong to the shop.

Your work goes in `practice/m11/training-room/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/training-room
```

### 4. The counter that forgets

`challenge-junior-04` · Difficulty: medium

About 25 minutes. A museum counts its visitors with a small program: each execution of `python counter.py add` in the service adds one. Every Monday the team runs `docker compose down` and then `up`, and the count starts again at 1.

Repair the Compose file so that:

- The count survives `down` and `up`, in a named volume called `visits`.
- The file is `/var/lib/counter/visits.txt`, in the folder that the image prepares.
- The service runs as `10001:10001`, written in the Compose file.

Read the Dockerfile of the service too, but do not change it. For each line that you change, write what you would see if it were the only one still wrong. With `--run`, the checker adds a visitor, removes the containers, starts again and adds another one.

Your work goes in `practice/m11/visitor-counter/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/visitor-counter
```

## Mid-level

### 5. Alive is not ready

`challenge-mid-01` · Difficulty: medium

About 25 minutes. A furniture shop has a `catalog`, which needs 5 seconds to load its products, and a `kiosk`, which reads them once when it starts. The catalog has two addresses: `/alive` answers at once, and `/ready` answers with an error until the products are loaded.

Today the kiosk ends with an error, and the catalog is always `unhealthy`, although it works. Repair the Compose file:

- The health check runs `check.py`, which is in the image and receives a path as its argument. Choose the right one of the two paths.
- The catalog has up to 15 seconds to start. The other times stay as they are.
- The kiosk starts only when the catalog can give it products.

Before you repair, read why the check fails with `docker inspect`. The answer is in the health log, not in the log of the program.

Your work goes in `practice/m11/slow-catalog/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/slow-catalog
```

### 6. Three rooms and two doors

`challenge-mid-02` · Difficulty: medium

About 30 minutes. An online shop has three services, and each one needs only its neighbor: `shop` asks `quotes` for a price, and `quotes` asks `ledger` for the cost. The Compose file has no `networks`, so today they all share one, and `ledger` even has a port on the machine.

Write the networks that give each service only the path that it needs:

- `street` is a normal network, only for `shop`. It is the one that receives the calls of the published port.
- `pricing` joins `shop` and `quotes`.
- `books` joins `quotes` and `ledger`.
- `pricing` and `books` have no way out to other networks.
- Only `shop` publishes a port.

Draw the three services and the networks on paper before you write. Then predict: what does `shop` see when it looks for the name `ledger`?

Your work goes in `practice/m11/three-rooms/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/three-rooms
```

### 7. One token, three leaks

`challenge-mid-03` · Difficulty: medium

About 25 minutes. The service `courier` gives the state of a parcel to whoever has its token. The token is fictional, and the Compose file shows it in three places. Anyone who can run `docker inspect` or `docker ps` reads it without entering the container.

Repair the file so that the token arrives only as the secret `courier_token`, from the file `../courier_token.txt`:

- The program and its check read the path from `COURIER_TOKEN_FILE`. Look at both programs to see how each one chooses its source.
- The image already has the right command, so the service does not need a `command`.
- The health check must still make a real call with the token.

Then answer: the three values are gone from the file. Is the token now safe?

Your work goes in `practice/m11/courier-token/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/courier-token
```

### 8. The tests that never ran

`challenge-mid-04` · Difficulty: hard

About 30 minutes. The team is proud of this Dockerfile: it has a stage called `test`, so a defect cannot reach the image. Yesterday somebody broke the rule of `boxes.py`, and the build ended well.

See it for yourself. In `boxes.py`, change the calculation to `glasses // PER_BOX`, build the image with `--progress plain` and look for the line of the tests. Undo the change afterwards.

Repair the Dockerfile:

- A test that fails stops the build.
- The final image takes `boxes.py` from the stage `test`, by its full path, `/srv/boxes.py`.
- The final image does not have the folder `tests`.

There are two separate reasons for the tests not to protect anything. Correct only one of them, repeat the experiment and see what happens.

Your work goes in `practice/m11/tests-in-the-build/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/tests-in-the-build
```

## Senior

### 9. The environment that moved

`challenge-senior-01` · Difficulty: hard

About 35 minutes. A garden center prints its list of plants with the command `tabulate`, which comes in a Python package. To keep the image clean, somebody installs the package in a virtual environment in one stage and copies the environment to the final one. The container does not start.

Repair the Dockerfile:

- The environment lives in `/opt/venv`, in both stages.
- The packages come from the lock, `requirements.txt`, with the hashes required and without the downloads of `pip` in the layer.
- The final image finds `tabulate` by its name, because the folder of the programs of the environment comes first in `PATH`.

Investigate before you correct. First add only the `PATH`, build and run. The message changes, and it now seems to deny a file that you can list. Find the first line of that file and explain the message in one sentence.

Your work goes in `practice/m11/moved-environment/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/moved-environment
```

### 10. Half a parcel at each update

`challenge-senior-02` · Difficulty: medium

About 30 minutes. A worker packs parcels and writes in a journal when it opens and when it closes each one. After every update, the warehouse finds one parcel open. The program is correct: after SIGTERM, it finishes the current parcel and leaves. The code is in the folder of the exercise, and you do not need to change it.

A parcel takes up to 25 seconds in the warehouse and 4 seconds here. Write the operation of this service in the Compose file:

- Compose waits 30 seconds for the worker to finish before it ends it by force.
- The worker comes back after a failure and after the engine starts again, but not after somebody stops it.
- It can use 64 MB of memory in total, with no extra swap.
- It can have at most 50 processes.

For each setting, write which accident it limits. With `--run`, the checker stops the worker in the middle of a parcel and then reads the journal.

Your work goes in `practice/m11/packing-worker/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/packing-worker
```

### 11. Two programs, one folder

`challenge-senior-03` · Difficulty: hard

About 40 minutes. In a harbor, `camera` saves photos in a volume and `gallery` shows them. The team had "Permission denied" for a week and tried to solve it with more power: the camera now runs as root. It still fails.

The Dockerfile is right, and you cannot change it. Read who owns `/photos` and which permissions the folder has. Then repair the Compose file so that:

- `camera` runs as `10001:20000`, and is the only one that writes.
- `gallery` runs as `10002:20000`. It reads the photos, and it is neither the owner nor root.
- The volume of `gallery` is only for reading.

Explain in writing: why can root not write in this folder? And if the user of `gallery` were `10001:20000`, everything would appear to work. What would be lost?

Your work goes in `practice/m11/shared-photos/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/shared-photos
```

### 12. Switching versions with a way back

`challenge-senior-04` · Difficulty: hard

About 45 minutes. A shop keeps two versions of its stock service running: `stock-blue`, the old one, and `stock-green`, the new one. The programs should call the name `stock`, so that the team can change the version without touching them. The switch to green was announced yesterday, and `desk` still receives answers from blue.

Finish the switch in the Compose file:

- The shared name `stock` leads only to `stock-green`.
- `stock-blue` keeps running for a quick return. It can be called by its own name.
- `desk` uses the shared name, and starts only when the new version is healthy.

After you correct the address of `desk`, and before anything else, call `stock` 20 times with `python ask.py 20` inside `desk`. What does the result say about the aliases? At the end, write the steps to return to blue and what each one interrupts.

Your work goes in `practice/m11/version-switch/start`. Check it from the main folder of the repository:

```bash
python practice/check.py m11/version-switch
```

## Navigation

[Guide](../README.md) · [Answers](answers/README.md)
