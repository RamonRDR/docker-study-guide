# Restart Policies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose a restart policy and explain why it can hide a defect

## Prerequisites

[Memory and CPU Limits](../resource-limits/README.md), with port 8080 free and the terminal in the main folder of the repository.

## Concepts

When the main process ends, the container stops and stays stopped. A restart policy, `--restart` in the command or `restart` in Compose, tells the engine when to start the same container again:

| Policy | After an exit code of 0 | After an error | After the engine starts again |
|---|---|---|---|
| `no`, the default | Stopped | Stopped | Stopped |
| `on-failure:3` | Stopped | Tries at most 3 more times | Stopped |
| `unless-stopped` | Starts | Starts | Starts, unless it was already stopped |
| `always` | Starts | Starts | Starts, even if you had stopped it |

The last column comes from the [documentation](https://docs.docker.com/engine/containers/start-containers-automatically/), read in December 2026. In every policy, `docker stop` is respected while the engine runs.

Choose by the kind of work. A service should always be there: `unless-stopped`. A task ends, so use `on-failure` with a limit, or no policy.

A restart repairs a failure that passes, such as a network that was out for a moment. It does not repair a defect. It hides it: the list says `Up`, while the service falls every few seconds and its clients see errors.

## Examples

Both programs need a file that does not exist. The first fails at once, and the second after 4 seconds. Start them and wait about ten seconds:

```bash
docker run --detach --name again-task --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/srv/stock.csv')"
docker run --detach --name again-service --restart unless-stopped --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(4); open('/srv/stock.csv')"
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.Name}} restarts: {{.RestartCount}}" again-task again-service
docker logs --tail 1 again-service
```

Stop the second one, and see that the engine respects it:

```bash
docker stop again-service
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker rm again-task again-service
```

## Expected results

The list, the counters and the reason:

```text
again-service: Up 2 seconds
again-task: Exited (1) 10 seconds ago
/again-task restarts: 3
/again-service restarts: 2
FileNotFoundError: [Errno 2] No such file or directory: '/srv/stock.csv'
```

`again-task` gave up after 3 new attempts, and its state shows the problem. `again-service` seems fine in the list; only the counter and the log show the defect. Sometimes you will see `Restarting`: the engine waits before each attempt, first 0.1 second and then the double each time, up to one minute.

## Common errors

Expecting a restart to use a new image or a new setting: it is the same container. Expecting it to help an `unhealthy` service: the engine acts only when the process ends. Using `always` on a task: it runs again without end. Reading only the last lines of the log: the first failure can be the one that explains the others.

## Safety

Each attempt repeats what the program does at the start. Before you add a policy, ask if repeating is safe: sending an email or charging a customer twice is not. Look at `RestartCount` often, because a service that starts again all day is a failure that nobody reported.

## Guided activity

In `practice/m08/restart-policies/start/compose.yaml`, `prepare` is a task that creates the database, and `api` is Stockyard. Someone wrote `restart: always` in both "to make it stable". Predict what `ps` will show for each one. Then start the project and wait about ten seconds:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml up --build --detach
docker compose --file practice/m08/restart-policies/start/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m08/restart-policies/start/compose.yaml logs --tail 2
```

If a line says `Up`, repeat the second command until both say `Restarting`. The two services start again and again for different reasons. Explain each one with its exit code and its log. Remove the project, and use the checker:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml down --volumes
python practice/check.py m08/restart-policies
```

```text
Checking practice/m08/restart-policies/start/compose.yaml
problem: api: does not wait for prepare (service_completed_successfully)
problem: prepare: restart is not on-failure:3
problem: api: restart is not unless-stopped
problem: api: STOCKYARD_PORT is not 8080
Result: 4 problem(s).
```

Repair the file and run the checker with `--run`. Which of the four lines was the defect that the policy was hiding? Compare with the [answer](../answers/README.md#restart-policies).

## Summary

Use `unless-stopped` for services and `on-failure` with a limit for tasks. A restart helps with a failure that passes and hides one that stays. `RestartCount` and the log tell the two apart.

## Navigation

[Guide](../../../README.md) · [Previous: Memory and CPU Limits](../resource-limits/README.md) · [Next: Disk Usage and Pruning](../disk-usage/README.md)
