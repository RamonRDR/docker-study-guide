# Running Stockyard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Start Stockyard, call its API from the host and stop it

## Prerequisites

[The Stockyard Project](../the-stockyard-project/README.md), with Docker running and port 8080 free.

## Concepts

Compose reads `compose.yaml` and does in one command what would take several: builds the image, creates the network and the volume, and starts the container. The set is called a project, and here its name is `stockyard`.

The API listens inside the container. To reach it from the machine, a port must be published. In `127.0.0.1:8080:8080`, the parts are: the address of the machine that accepts connections, the port of the machine and the port of the container.

The address `127.0.0.1` means "only this machine". Without it, Docker accepts connections from the network too.

## Examples

Enter the project folder and start it. `--detach` gives the terminal back, and `--wait` waits until the API is healthy:

```bash
cd stockyard
docker compose up --build --detach --wait
docker compose ps
```

Call the API. In Bash:

```bash
curl http://127.0.0.1:8080/health
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
curl http://127.0.0.1:8080/items
```

In PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8080/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
Invoke-RestMethod http://127.0.0.1:8080/items
```

Read the log and stop the project:

```bash
docker compose logs
docker compose stop
```

## Expected results

`docker compose ps` shows the service as healthy, with the published port. Without some columns:

```text
NAME              STATUS                   PORTS
stockyard-api-1   Up 5 seconds (healthy)   127.0.0.1:8080->8080/tcp
```

The three calls in Bash answer, one per call:

```text
{"status": "ok"}
{"sku": "BOLT-M8", "quantity": 12}
[{"sku": "BOLT-M8", "quantity": 12}]
```

PowerShell shows the same values as a table. After `stop`, the container is in `docker compose ps --all` as `Exited (0)`: the API received the stop signal and ended well. `docker compose start` would start it again.

## Common errors

"port is already allocated" or "address already in use": another program uses port 8080. Choose another port with the variable `STOCKYARD_PORT`, and call that port. "no configuration file provided": the terminal is not in the `stockyard` folder. The service is healthy, but the call from the machine fails: the health check runs inside the container, so look at the published port.

## Safety

Keep `127.0.0.1` in the published port. On Linux, a published port can bypass the rules of common firewalls, so "the firewall blocks it" is not a protection. Stockyard has no login: use only fictional data.

## Guided activity

In `practice/m00/running-stockyard/start/compose.yaml`, the line under `ports` has two defects. The service becomes healthy, but the API does not answer on the machine, and the port is open to the network. From the main folder of the repository, run:

```bash
python practice/check.py m00/running-stockyard
```

```text
Checking practice/m00/running-stockyard/start/compose.yaml
problem: api: port published beyond this machine
problem: api: container port 8080 is not published
Result: 2 problem(s).
```

Fix the line and run the checker with `--run`: it starts the project under another name and on a free port, calls the API and removes everything. Compare with the [answer](../answers/README.md#running-stockyard).

## Summary

`docker compose up` builds and starts, `ps` and `logs` show what happened, and `stop` ends the process and keeps the container. The published port joins the machine to the container, and `127.0.0.1` keeps it on this machine.

## Navigation

[Guide](../../../README.md) · [Previous: The Stockyard Project](../the-stockyard-project/README.md) · [Next: What Is Left Behind](../daily-cleanup/README.md)
