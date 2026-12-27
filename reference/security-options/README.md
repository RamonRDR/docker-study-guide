# Security Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Options that reduce what a container can do and how much of the machine it can use.

## `docker run --user`

Chooses the user of the process and wins over the `USER` of the image. In Compose, the key is `user`.

**Syntax**

```text
docker run --user USER[:GROUP] IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001:10001 --cap-drop ALL practice-python:3.12 id
```

**Note:** A number does not need to exist in the image, but a name does. The user can lose access to files that belong to another one, such as those of an old volume.

**Lesson:** [Running Without Root](../../modules/m07/running-without-root/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --cap-drop ALL`

Takes away all the capabilities, the pieces of the power of root that the engine gives by default. In Compose, the key is `cap_drop`.

**Syntax**

```text
docker run --cap-drop ALL IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep Cap /proc/self/status
```

**Note:** A program that needs to change the owner of files or to change user can fail. First find out if another user or a prepared folder avoids the need.

**Lesson:** [Dropping Privileges](../../modules/m07/dropping-privileges/README.md) · [Documentation](https://docs.docker.com/engine/containers/run/#runtime-privilege-and-linux-capabilities)

## `docker run --security-opt no-new-privileges:true`

Prevents the process and its children from gaining more privileges than they had at the start, for example through a program such as `su`. In Compose, the key is `security_opt`.

**Syntax**

```text
docker run --security-opt no-new-privileges:true IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep NoNewPrivs /proc/self/status
```

**Note:** It takes nothing away from a process that already starts as root. Use it together with a regular user and `--cap-drop ALL`, not in their place.

**Lesson:** [Dropping Privileges](../../modules/m07/dropping-privileges/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --read-only`

Makes the filesystem of the container only for reading. In Compose, the key is `read_only`.

**Syntax**

```text
docker run --read-only [--tmpfs PATH] IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "open('/tmp/ok.txt', 'w').write('ok'); print('written')"
```

**Note:** The volumes stay writable. When a program fails with "Read-only file system", open only the path of the message, instead of removing the option.

**Lesson:** [Read-Only Containers and tmpfs](../../modules/m03/tmpfs-and-read-only/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --memory`

Limits the memory of the container, so that one program cannot use all the memory of the machine. In Compose, the key is `mem_limit`.

**Syntax**

```text
docker run --memory SIZE IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --memory 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('small enough')"
```

**Note:** A process that passes the limit is killed, normally with exit code 137. If the machine has swap, the container can also use swap up to the same size, unless `--memory-swap` says otherwise.

**Lesson:** [Memory and CPU Limits](../../modules/m08/resource-limits/README.md) · [Documentation](https://docs.docker.com/engine/containers/resource_constraints/)

## `docker run --cpus`

Limits how much processor time the container can use. `0.5` is half of one processor. In Compose, the key is `cpus`.

**Syntax**

```text
docker run --cpus NUMBER IMAGE [COMMAND]
```

**Example**

```bash
docker run --rm --cpus 0.5 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(range(1000000)))"
```

**Note:** A container at this limit becomes slower and is not killed. A limit that is too low can make a health check fail for lack of time.

**Lesson:** [Memory and CPU Limits](../../modules/m08/resource-limits/README.md) · [Documentation](https://docs.docker.com/engine/containers/resource_constraints/)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Health and Restart](../health-and-restart/README.md) · [Next: Inspection and Logs](../inspection-and-logs/README.md)
