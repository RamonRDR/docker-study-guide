# Health and Restart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

How a container reports if it is healthy, and what the engine does when it ends.

## `HEALTHCHECK`

Records in the image a command that the engine runs from time to time to ask the service if it answers.

**Syntax**

```text
HEALTHCHECK [--interval=TIME] [--timeout=TIME] [--start-period=TIME] [--retries=N] CMD ["PROGRAM", "ARG"]
```

**Example**

```dockerfile
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=5 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8080/health', timeout=2)"]
```

**Note:** The check must call the service, not only prove that a program exists. Docker Engine shows `unhealthy`, but does not restart the container because of it.

**Lesson:** [Health Checks](../../modules/m02/healthcheck/README.md) · [Documentation](https://docs.docker.com/reference/dockerfile/#healthcheck)

## `docker run --health-cmd`

Adds a health check to one container, or replaces the one of the image. It helps with an image that you did not build.

**Syntax**

```text
docker run --health-cmd "COMMAND" [--health-interval TIME] [--health-retries N] IMAGE
```

**Example**

```bash
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1" --health-interval 2s practice-postgres:17
```

**Note:** The command runs inside the container, so it can use only the programs of the image and the internal port. Without `--health-interval`, the first result takes 30 seconds.

**Lesson:** [PostgreSQL in a Container](../../modules/m06/postgresql-container/README.md) · [Documentation](https://docs.docker.com/reference/cli/docker/container/run/)

## `healthcheck`

The Compose key for a health check. `service_healthy` in `depends_on` needs one here or in the image.

**Syntax**

```text
healthcheck:
  test: ["CMD", "PROGRAM", "ARG"]
  interval: TIME
  timeout: TIME
  retries: N
  start_period: TIME
```

**Example**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
```

**Note:** The list must start with `CMD`, or with `CMD-SHELL` for a line of shell. If the check fails in the start period, it does not count as a failure.

**Lesson:** [Startup Order and Readiness](../../modules/m05/startup-order/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/workload-spec/#healthcheck)

## `docker run --restart`

Tells the engine if it must start the container again when the process ends.

**Syntax**

```text
docker run --restart no|on-failure[:N]|always|unless-stopped IMAGE [COMMAND]
```

**Example**

```bash
docker run --detach --name retry-demo --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('trying'); raise SystemExit(1)"
```

**Note:** The default is `no`. A restart can hide a defect: read the logs and the count in `docker inspect --format "{{.RestartCount}}"`. It cannot be used together with `--rm`.

**Lesson:** [Restart Policies](../../modules/m08/restart-policies/README.md) · [Documentation](https://docs.docker.com/engine/containers/start-containers-automatically/)

## `restart`

The Compose key for the restart policy of a service. `unless-stopped` suits a service, and `on-failure:N` suits a task that can fail for a moment.

**Syntax**

```text
restart: "no"|on-failure[:N]|always|unless-stopped
```

**Example**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    restart: unless-stopped
```

**Note:** A change of this key needs `docker compose up`, not `restart`, because it belongs to the container. With `always`, a task that ends well starts again without end.

**Lesson:** [Restart Policies](../../modules/m08/restart-policies/README.md) · [Documentation](https://docs.docker.com/reference/compose-file/services/#restart)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Compose Service Keys](../compose-service-keys/README.md) · [Next: Security Options](../security-options/README.md)
