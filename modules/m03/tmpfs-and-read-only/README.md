# Read-Only Containers and tmpfs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run a service with a read-only filesystem and give it only the writable paths it needs

## Prerequisites

[Users and File Permissions](../file-permissions/README.md), with the image `practice-python:3.12` available.

## Concepts

A service normally writes in one or two folders, but its container accepts writing in others too. With `--read-only`, or `read_only: true` in Compose, the whole filesystem of the container becomes only for reading. A flaw in the program can no longer change its files, and data written in the wrong place gives an error at once, instead of disappearing later.

Then you open only the paths that need writing, and choose the type by how long the data must live:

| Path | Type | Lives until |
|---|---|---|
| `/data`, the stock | Named volume | Someone removes the volume |
| `/tmp`, temporary files | `tmpfs` | The container stops |

A `tmpfs` is a folder kept in memory. It disappears even with a simple stop, so it lives less than the writable layer. In December 2026, the [documentation](https://docs.docker.com/engine/storage/tmpfs/) says that it exists only for Linux containers and that, without a limit, it can use up to half of the memory of the machine. `size=16m` sets the limit.

## Examples

The same program tries to write a temporary file three times: without a writable path, with a `tmpfs`, and with a `tmpfs` that is too small:

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=1m practice-python:3.12 python -c "print(open('/tmp/report.txt', 'w').write('x' * 2000000))"
```

## Expected results

The last line of each one:

```text
OSError: [Errno 30] Read-only file system: '/tmp/report.txt'
2000000
OSError: [Errno 28] No space left on device
```

The second one wrote the 2 million characters. The errors of the others are different, and each one names its cause.

## Common errors

Removing `read_only` when a program fails: read the path in the error and open only that one. Using `tmpfs` for data that must last. Confusing errors: "Read-only file system" asks for a writable path, and "Permission denied" asks for the right owner.

## Safety

Read-only does not cover the volumes: the program can still change or delete everything in `/data`. It is one barrier more, not a replacement for a regular user and backups. A `tmpfs` can also reach the disk if the system uses swap, so it is not a safe for secrets.

## Guided activity

In `practice/m03/tmpfs-and-read-only/start/compose.yaml`, someone mixed up the paths, and the service never becomes healthy. For `/data`, `/tmp` and the rest of the filesystem, write what each one has now and what it should have. Then run:

```bash
python practice/check.py m03/tmpfs-and-read-only
```

```text
Checking practice/m03/tmpfs-and-read-only/start/compose.yaml
problem: api: writable root filesystem
problem: api: no volume at /data
problem: api: no tmpfs at /tmp
Result: 3 problem(s).
```

Correct the file, limit `/tmp` to 16 MB and run the checker with `--run`. Compare with the [answer](../answers/README.md#read-only-containers-and-tmpfs).

## Summary

Close everything with `read_only`, and open only what the service needs: a volume for what must stay, and a `tmpfs` with a limit for what can disappear. The error message tells you which path is missing.

## Navigation

[Guide](../../../README.md) · [Previous: Users and File Permissions](../file-permissions/README.md) · [Next: Volume Backup and Restore](../backup-and-restore/README.md)
