# Health Checks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write a health check that tells a running process from a service that answers

## Prerequisites

[Signals and PID 1](../signals-and-pid-one/README.md).

## Concepts

`running` means only that the main process exists. A service can be running and not answer: it may be still loading, or blocked. A health check is a command that the engine runs inside the container, from time to time, to ask the service itself.

The exit code of the command is the answer: 0 is healthy, and 1 is unhealthy. The options decide the rhythm:

| Option | Meaning | Default |
|---|---|---|
| `--interval` | Time between two checks | 30 seconds |
| `--timeout` | Time limit for one check | 30 seconds |
| `--start-period` | Time to start, in which failures do not count | 0 |
| `--retries` | Failures in a row until `unhealthy` | 3 |

The state goes from `starting` to `healthy` or `unhealthy`. Docker Engine only shows it: it does not restart an unhealthy container. Other tools use the information, such as Compose, which can wait for a healthy service.

## Examples

The practice has a small service on port 9000. The health check in its Dockerfile is:

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
```

Run the service, and also a container of the same image in which the service never starts, because it only sleeps:

```bash
docker build --tag health-weak:1 practice/m02/healthcheck/start
docker run --detach --name service-weak --cap-drop ALL health-weak:1
docker run --detach --name asleep-weak --cap-drop ALL health-weak:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-weak:1 --format "{{.Names}}: {{.Status}}"
```

Repeat the last command after about 15 seconds.

## Expected results

At first, both show `(health: starting)`. Then:

```text
asleep-weak: Up 15 seconds (healthy)
service-weak: Up 15 seconds (healthy)
```

The second container serves nobody, and it is "healthy". The check only asks if Python exists, so it can never fail. It is worse than no check, because people trust it.

## Common errors

Using `curl` in the check: the `slim` image does not have it, so the check always fails; Python can make the request. Asking for the published port of your machine: the check runs inside, so it uses `127.0.0.1` and the internal port. Making the check depend on other services: if the database is out, all your containers become unhealthy together.

## Safety

Docker keeps the output of the last checks, and `docker inspect` shows it. Do not print passwords or data of customers there. The address of the check answers to anyone who reaches the service, so it must say only "ok", without versions or internal details.

## Guided activity

Read `check.py`, which already exists in the folder: when does it end with 0, and when with 1? Then make the Dockerfile use it:

```bash
python practice/check.py m02/healthcheck
```

```text
Checking practice/m02/healthcheck/start/Dockerfile
problem: missing instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
problem: remove this instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
Result: 2 problem(s).
```

Build `health-real:1` and repeat the experiment with the names `service-real` and `asleep-real`. Predict the two states, and about how many seconds the second one needs to change. Is the interval of 2 seconds good for production? Compare with the [answer](../answers/README.md#health-checks).

## Summary

A good health check asks the service for an answer and can fail. Test it with a service that does not work. The engine only reports the state; deciding what to do is the job of a person or another tool.

## Navigation

[Guide](../../../README.md) · [Previous: Signals and PID 1](../signals-and-pid-one/README.md) · [Next: Reviewing a Dockerfile](../reviewing-a-dockerfile/README.md)
