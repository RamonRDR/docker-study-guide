# Several Services

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe two services, their network and their volume in one file

## Prerequisites

[Daily Compose Commands](../compose-commands/README.md), and the terminal in the main folder of the repository.

## Concepts

In M04 you created a network and connected containers to it by hand. In Compose, you describe this in the file, and the name of each service is also its name on the network.

- If the file has no `networks`, Compose creates one, called `default`, and puts every service on it. All of them can talk.
- If a service has its own `networks` list, it joins only those networks. Two services need at least one in common.

Networks and volumes appear twice, with two meanings. At the end of the file, you declare that they exist. Inside a service, you say that this service uses them, and for a volume also where.

Services on the same network do not need `ports` to talk. `ports` only opens a path from the machine.

## Examples

This project has the Stockyard API and a small program, `report`, that asks the API for the stock every few seconds. Without the safety options, which are the same as in the other lessons, the file says:

```yaml
services:
  api:
    build: ../../../../stockyard
    image: stock-pair-api:1
    volumes:
      - data:/data

  report:
    build: ../report
    image: stock-pair-report:1

volumes:
  data:
```

The program uses the address `http://api:8080/items`. Start both, wait about five seconds and read the log of one service:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml up --build --detach --wait
docker compose --file practice/m05/services-and-networks/example/compose.yaml ps
docker compose --file practice/m05/services-and-networks/example/compose.yaml logs report
docker network ls --filter name=stock-pair
docker volume ls --filter name=stock-pair
```

Then remove what the project created:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml down --volumes
docker image rm stock-pair-api:1 stock-pair-report:1
```

## Expected results

Without some columns:

```text
SERVICE   STATUS                   PORTS
api       Up 5 seconds (healthy)   8080/tcp
report    Up 5 seconds

report-1  | no answer: <urlopen error [Errno 111] Connection refused>
report-1  | items: 0
report-1  | items: 0

NAME                 DRIVER    SCOPE
stock-pair_default   bridge    local

DRIVER    VOLUME NAME
local     stock-pair_data
```

The first line of the log can be missing. It appears when `report` asks before the API is ready, and this program tries again. The next lesson is about this. No port of the machine is in use: `8080/tcp` is only the information of `EXPOSE`.

## Common errors

Using `localhost` to reach another service: inside `report`, it is `report` itself; use the name `api`. Adding `networks` to only one of the services: that one leaves the `default` network, and the names stop working. Using the port of the machine between services: they use the port of the container, 8080 here.

## Safety

Publish only the services that a person or a program of the machine must call. A service that is used only by other services should have no `ports`. When a service does not need to talk to another one, separate networks say so in the file.

## Guided activity

In `practice/m05/services-and-networks/start/compose.yaml`, both programs are correct, but the report never gets the stock and the API is never healthy. Draw the two services, their networks and the volume. Mark what is wrong, and predict the message in the log of `report`. Then run:

```bash
python practice/check.py m05/services-and-networks
```

```text
Checking practice/m05/services-and-networks/start/compose.yaml
problem: report: this service must not publish a port
problem: api: no volume at /data
problem: report: networks are office, not stock
Result: 3 problem(s).
```

Repair the file and run the checker with `--run`: it starts both services and calls the API from inside `report`. Compare with the [answer](../answers/README.md#several-services).

## Summary

One file describes the services, the networks that join them and the volumes that keep their data. Services find each other by name when they share a network, and `ports` is only for the machine.

## Navigation

[Guide](../../../README.md) · [Previous: Daily Compose Commands](../compose-commands/README.md) · [Next: Startup Order and Readiness](../startup-order/README.md)
