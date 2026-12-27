# M04: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Publishing Ports

Only the first one works. The list and the calls, with only the first line of the answer of `--head`:

```bash
docker ps --all --filter name=publish- --format "{{.Names}}: {{.State}} {{.Ports}}"
curl --silent --head http://127.0.0.1:8086
curl --silent --show-error http://127.0.0.1:8087/health
```

```text
publish-twin: created
publish-wrong: running 8080/tcp, 127.0.0.1:8087->9000/tcp
publish-silent: running 127.0.0.1:8086->8000/tcp
publish-local: running 127.0.0.1:8085->8080/tcp
publish-none: running 8080/tcp
HTTP/1.0 200 OK
curl: (56) Recv failure: Connection reset by peer
```

- `publish-silent` answers, with code 200. The port was published without any `EXPOSE`, so the note is not necessary.
- `publish-wrong` starts, and `docker port` would show the port, but nothing listens on 9000 in the container. The connection is accepted and then closed. A published port proves the setting, not the program.
- `publish-twin` does not start: "port is already allocated". The container port 8080 is not the conflict, because each container has its own. The conflict is port 8085 of the machine. The container exists, in the state `created`, and must be removed too.

In PowerShell, use `Invoke-WebRequest http://127.0.0.1:8086` for the first call and `Invoke-RestMethod` for the second. Clean up:

```bash
docker rm --force publish-none publish-local publish-silent publish-wrong publish-twin
docker image rm publish-api:1
```

[Back to the lesson](../publishing-ports/README.md)

## What localhost Means

The repaired line is:

```dockerfile
ENV LISTEN_HOST=0.0.0.0
```

Replace the container, give it two seconds to start and call it from the machine:

```bash
docker rm --force local-one
docker build --tag local-prices:2 practice/m04/localhost-in-containers/start
docker run --detach --name local-two --cap-drop ALL --publish 127.0.0.1:9100:9100 local-prices:2
docker exec local-two python -c "import time; time.sleep(2)"
docker logs local-two
curl http://127.0.0.1:9100/price
```

```text
prices listening on 0.0.0.0:9100
BOLT-M8 0.35
```

- From inside, it still works: `0.0.0.0` includes `127.0.0.1`.
- From the machine, it works now.
- From the other container, it still fails, because that call goes to its own `127.0.0.1`. The service was never the problem there. The caller needs another address.
- Another machine cannot call it, because the port is published only on `127.0.0.1` of your machine.

To test the idea before you build, `--env LISTEN_HOST=0.0.0.0` in `docker run` has the same effect on one container. The complete file is [here](../../../practice/m04/localhost-in-containers/answer/Dockerfile). Clean up:

```bash
docker rm --force local-two
docker image rm local-prices:1 local-prices:2
```

[Back to the lesson](../localhost-in-containers/README.md)

## User-Defined Networks

Only the container that is outside needs to change:

```bash
docker network connect desk-net desk-helper
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker ps --filter name=desk- --format "{{.Names}}: {{.Networks}}"
docker network disconnect bridge desk-helper
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker network rm desk-net
```

```text
{"status": "ok"}
desk-helper: bridge,desk-net
desk-api: desk-net
{"status": "ok"}
Error response from daemon: error while removing network: network desk-net has active endpoints (name:"desk-api" id:"2f18a1cf8bb8", name:"desk-helper" id:"9f9c23fd3d31")
exit status 1
```

1. In two. `connect` adds a network and does not take away the previous one. The helper did not restart.
2. Yes. The call goes through `desk-net`. Leaving `bridge` also separates the helper from the containers of other projects.
3. It fails, and the message names the members that are still connected. Your identifiers are different. Remove the containers first:

```bash
docker rm --force desk-api desk-helper
docker network rm desk-net
docker image rm desk-api:1
```

[Back to the lesson](../user-defined-networks/README.md)

## Service Names and DNS

The last lines of the four errors. Depending on the DNS of your machine, a name that does not resolve can also show "Temporary failure in name resolution":

```text
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
ConnectionRefusedError: [Errno 111] Connection refused
```

The fourth is not a problem of name. "Connection refused" comes from the address of `stock`: the name worked, and nobody listens on port 9999.

These commands prove the others. Only the last line of the log is shown:

```bash
docker inspect --format "{{range .NetworkSettings.Networks}}{{.DNSNames}}{{end}}" names-v2
docker ps --all --filter name=names- --format "{{.Names}}: {{.State}} {{.Networks}}"
docker logs names-orders
```

```text
[names-v2 stock d421a0212b45]
names-orders: exited names-net
names-v2: running names-net
names-client: running names-net
FileNotFoundError: [Errno 2] No such file or directory: '/srv/orders.csv'
```

1. `stok` is misspelled. The first command lists every name that the container has: its own name, the alias and the short ID.
2. The temporary container was started without `--network`, so it was in the default `bridge`, which has no names. The proof is its own command. Adding `--network names-net` repairs it.
3. The name and the network are right, but `names-orders` is `exited`. The log gives the cause: the file that it reads does not exist. The repair is in that program, not in the network.

Clean up:

```bash
docker rm --force names-v2 names-client names-orders
docker network rm names-net
docker image rm names-api:1
```

[Back to the lesson](../service-names-and-dns/README.md)

## Isolating Services

The first `docker port` shows nothing. The container is only in an internal network, and there the engine does not publish the port, without any warning. The second one shows:

```text
5432/tcp -> 127.0.0.1:5433
```

The shortcut did much more than it seems:

- Every program of this machine can now try the database at port 5433.
- Every container of `iso-front` can try it by name, without any published port.
- The database has a route to the outside through `iso-front`, so the isolation of `--internal` no longer holds for it.

Undo it and run the query from inside the container, where the `psql` program already is:

```bash
docker network disconnect iso-front iso-db-two
docker port iso-db-two
docker exec iso-db-two psql --username postgres --tuples-only --command "SELECT 'inside'"
```

`docker port` shows nothing again, and the query prints `inside`. Clean up, and keep `practice-postgres:17` for the next modules:

```bash
docker rm --force iso-api iso-db iso-db-two
docker network rm iso-front iso-back
docker image rm iso-api:1
```

[Back to the lesson](../isolating-services/README.md)

## Reaching the Host

The command shows `172.17.0.1` on most Linux machines. Use your value in the first terminal:

```bash
python -m http.server 8095 --bind 172.17.0.1 --directory practice/m04/reaching-the-host/shared
```

Then repeat the third call and test the old address of the machine:

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
curl http://127.0.0.1:8095/price.txt
```

```text
BOLT-M8 0.35
curl: (7) Failed to connect to 127.0.0.1 port 8095 after 0 ms: Couldn't connect to server
```

The container reads the price. At `127.0.0.1`, the machine no longer has an answer, because the service has only one address now. The other machines of your network do not normally have a route to `172.17.0.1`, but every container on this machine can call the service, so it is not private.

1. Move it to a container. It is new, so nothing holds it to the machine, and the network of [Isolating Services](../isolating-services/README.md) protects it.
2. `host.docker.internal`, with `--add-host` on the Linux machines. The program uses the same name on every system, and only the command changes.

At the end, stop the service with Ctrl+C. The containers removed themselves.

[Back to the lesson](../reaching-the-host/README.md)

## Diagnosing a Connection

Of each error, only the last line is shown.

1. **Name and network.** The message says that the name does not resolve. It is spelled correctly, so look at the state and the networks. The container is running, but only in `trace-back`. Connect it:

```bash
docker ps --all --filter name=trace-stock --format "{{.Names}}: {{.State}} {{.Networks}}"
docker network connect trace-front trace-stock
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
docker logs trace-stock
```

```text
trace-stock: running trace-back
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
stockyard listening on 127.0.0.1:9300
```

2. **Port.** Now the connection is refused, so the name and the network are right. The log says 9300, and the client calls 8080. Before you create the container again, test port 9300 to see if the port is the only cause:

```bash
docker exec trace-client python -c "import socket; socket.create_connection(('trace-stock', 9300), 3); print('open')"
```

3. **Address.** It is also refused. The same line of the log explains it: the API listens on `127.0.0.1`, only for its own container. The image already has the right port and address, so the repair is to take away the two variables. They are fixed at creation, so replace the container, now in the right network:

```bash
docker rm --force trace-stock
docker run --detach --name trace-stock --network trace-front --env STOCKYARD_DB=/stock/stockyard.db --cap-drop ALL trace-api:1
docker exec trace-client python -c "import time; time.sleep(2)"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
docker logs --tail 2 trace-stock
```

```text
http.client.RemoteDisconnected: Remote end closed connection without response
sqlite3.OperationalError: unable to open database file
```

4. **Process.** The connection opens, and the server closes it without an answer. This is no longer a problem of network. The log says that the API cannot open its database: the folder `/stock` does not exist in the image. Without that variable, the API uses its default, `/data/stockyard.db`:

```bash
docker rm --force trace-stock
docker run --detach --name trace-stock --network trace-front --cap-drop ALL trace-api:1
docker exec trace-client python -c "import time; time.sleep(2)"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

The answer is `{"status": "ok"}`. Four defects gave three different messages, and each repair showed the next one. Clean up:

```bash
docker rm --force trace-client trace-good trace-stock
docker network rm trace-front trace-back
docker image rm trace-api:1
```

[Back to the lesson](../network-diagnosis/README.md)
