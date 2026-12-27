# M04: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Publicar puertos

Solo funciona el primero. La lista y las llamadas, solo con la primera línea de la respuesta de `--head`:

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

- `publish-silent` responde, con el código 200. El puerto se publicó sin ningún `EXPOSE`, así que la nota no es necesaria.
- `publish-wrong` se inicia, y `docker port` mostraría el puerto, pero nada escucha en el 9000 del contenedor. La conexión se acepta y luego se cierra. Un puerto publicado demuestra la configuración, no el programa.
- `publish-twin` no se inicia: "port is already allocated". El conflicto no es el puerto 8080 del contenedor, porque cada uno tiene el suyo. El conflicto es el puerto 8085 del equipo. El contenedor existe, en el estado `created`, y también hay que eliminarlo.

En PowerShell, usa `Invoke-WebRequest http://127.0.0.1:8086` en la primera llamada e `Invoke-RestMethod` en la segunda. Para limpiar:

```bash
docker rm --force publish-none publish-local publish-silent publish-wrong publish-twin
docker image rm publish-api:1
```

[Volver a la lección](../publishing-ports/README.es.md)

## Qué significa localhost

La línea corregida es:

```dockerfile
ENV LISTEN_HOST=0.0.0.0
```

Reemplaza el contenedor, dale dos segundos para iniciarse y llámalo desde el equipo:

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

- Desde dentro, sigue funcionando: `0.0.0.0` incluye `127.0.0.1`.
- Desde el equipo, ahora funciona.
- Desde el otro contenedor, sigue fallando, porque esa llamada va a su propio `127.0.0.1`. Ahí, el servicio nunca fue el problema. Quien llama necesita otra dirección.
- Otro equipo no puede llamarlo, porque el puerto se publicó solo en el `127.0.0.1` de tu equipo.

Para probar la idea antes del build, `--env LISTEN_HOST=0.0.0.0` en `docker run` tiene el mismo efecto en un contenedor. El archivo completo está [aquí](../../../practice/m04/localhost-in-containers/answer/Dockerfile). Para limpiar:

```bash
docker rm --force local-two
docker image rm local-prices:1 local-prices:2
```

[Volver a la lección](../localhost-in-containers/README.es.md)

## Redes propias

Solo debe cambiar el contenedor que está fuera:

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

1. En dos. `connect` agrega una red y no quita la anterior. El contenedor auxiliar no se reinició.
2. Sí. La llamada pasa por `desk-net`. Salir de `bridge` también separa el contenedor auxiliar de los contenedores de otros proyectos.
3. Falla, y el mensaje nombra los miembros que siguen conectados. Tus identificadores son otros. Elimina antes los contenedores:

```bash
docker rm --force desk-api desk-helper
docker network rm desk-net
docker image rm desk-api:1
```

[Volver a la lección](../user-defined-networks/README.es.md)

## Nombres de servicio y DNS

Las últimas líneas de los cuatro errores. Según el DNS de tu equipo, un nombre que no resuelve también puede mostrar "Temporary failure in name resolution":

```text
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
socket.gaierror: [Errno -2] Name or service not known
ConnectionRefusedError: [Errno 111] Connection refused
```

La cuarta no es un problema de nombre. "Connection refused" viene de la dirección de `stock`: el nombre funcionó, y nadie escucha en el puerto 9999.

Estos comandos demuestran las otras. Del registro, aparece solo la última línea:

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

1. `stok` está mal escrito. El primer comando lista todos los nombres que tiene el contenedor: su propio nombre, el alias y el ID corto.
2. El contenedor temporal se inició sin `--network`, así que estaba en la `bridge` predeterminada, que no tiene nombres. La prueba es su propio comando. Agregar `--network names-net` lo corrige.
3. El nombre y la red son correctos, pero `names-orders` está `exited`. El registro da la causa: el archivo que lee no existe. La corrección está en ese programa, no en la red.

Para limpiar:

```bash
docker rm --force names-v2 names-client names-orders
docker network rm names-net
docker image rm names-api:1
```

[Volver a la lección](../service-names-and-dns/README.es.md)

## Aislar servicios

El primer `docker port` no muestra nada. El contenedor está solo en una red interna, y ahí la engine no publica el puerto, sin ningún aviso. El segundo muestra:

```text
5432/tcp -> 127.0.0.1:5433
```

El atajo hizo mucho más de lo que parece:

- Todo programa de este equipo puede ahora intentar llegar a la base de datos en el puerto 5433.
- Todo contenedor de `iso-front` puede intentarlo por nombre, sin ningún puerto publicado.
- La base de datos tiene una ruta hacia fuera por `iso-front`, así que el aislamiento de `--internal` ya no vale para ella.

Deshazlo y ejecuta la consulta desde dentro del contenedor, donde ya está el programa `psql`:

```bash
docker network disconnect iso-front iso-db-two
docker port iso-db-two
docker exec iso-db-two psql --username postgres --tuples-only --command "SELECT 'inside'"
```

`docker port` vuelve a no mostrar nada, y la consulta imprime `inside`. Para limpiar, conservando `practice-postgres:17` para los próximos módulos:

```bash
docker rm --force iso-api iso-db iso-db-two
docker network rm iso-front iso-back
docker image rm iso-api:1
```

[Volver a la lección](../isolating-services/README.es.md)

## Acceder al equipo

El comando muestra `172.17.0.1` en la mayoría de los equipos Linux. Usa tu valor en la primera terminal:

```bash
python -m http.server 8095 --bind 172.17.0.1 --directory practice/m04/reaching-the-host/shared
```

Después repite la tercera llamada y prueba la dirección anterior del equipo:

```bash
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
curl http://127.0.0.1:8095/price.txt
```

```text
BOLT-M8 0.35
curl: (7) Failed to connect to 127.0.0.1 port 8095 after 0 ms: Couldn't connect to server
```

El contenedor lee el precio. En `127.0.0.1`, el equipo ya no obtiene respuesta, porque el servicio ahora tiene una sola dirección. Los otros equipos de tu red normalmente no tienen ruta a `172.17.0.1`, pero todo contenedor de este equipo puede llamar al servicio, así que no es privado.

1. Moverlo a un contenedor. Es nuevo, así que nada lo ata al equipo, y la red de [Aislar servicios](../isolating-services/README.es.md) lo protege.
2. `host.docker.internal`, con `--add-host` en los equipos Linux. El programa usa el mismo nombre en todos los sistemas, y solo cambia el comando.

Al final, detén el servicio con Ctrl+C. Los contenedores se eliminaron solos.

[Volver a la lección](../reaching-the-host/README.es.md)

## Diagnosticar una conexión

De cada error, aparece solo la última línea.

1. **Nombre y red.** El mensaje dice que el nombre no resuelve. Está bien escrito, así que mira el estado y las redes. El contenedor está en ejecución, pero solo en `trace-back`. Conéctalo:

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

2. **Puerto.** Ahora la conexión es rechazada, así que el nombre y la red son correctos. El registro dice 9300, y el cliente llama al 8080. Antes de crear el contenedor de nuevo, prueba el puerto 9300 para ver si el puerto es la única causa:

```bash
docker exec trace-client python -c "import socket; socket.create_connection(('trace-stock', 9300), 3); print('open')"
```

3. **Dirección.** También es rechazada. La misma línea del registro lo explica: la API escucha en `127.0.0.1`, solo para su propio contenedor. La imagen ya tiene el puerto y la dirección correctos, así que la corrección es quitar las dos variables. Se definen al crear el contenedor, así que reemplázalo, ahora en la red correcta:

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

4. **Proceso.** La conexión se abre, y el servidor la cierra sin respuesta. Esto ya no es un problema de red. El registro dice que la API no puede abrir su base de datos: la carpeta `/stock` no existe en la imagen. Sin esa variable, la API usa su valor predeterminado, `/data/stockyard.db`:

```bash
docker rm --force trace-stock
docker run --detach --name trace-stock --network trace-front --cap-drop ALL trace-api:1
docker exec trace-client python -c "import time; time.sleep(2)"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

La respuesta es `{"status": "ok"}`. Cuatro defectos dieron tres mensajes distintos, y cada corrección mostró el siguiente. Para limpiar:

```bash
docker rm --force trace-client trace-good trace-stock
docker network rm trace-front trace-back
docker image rm trace-api:1
```

[Volver a la lección](../network-diagnosis/README.es.md)
