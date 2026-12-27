# Nombres de servicio y DNS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Acceder a un servicio por su nombre y diagnosticar un nombre que no resuelve

## Prerrequisitos

[Redes propias](../user-defined-networks/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Los programas se conectan a direcciones, no a nombres. DNS es el servicio que convierte un nombre en una dirección. En una red que tú creas, la propia engine responde a esas preguntas, en la dirección `127.0.0.11` de cada contenedor. Si el nombre no es de un contenedor, pasa la pregunta al DNS del equipo.

En cada red, un contenedor en ejecución responde por su nombre y por sus alias. Un alias, dado con `--network-alias`, es un segundo nombre que dice qué hace el servicio. Permite cambiar `stock-v1` por `stock-v2` mientras quienes llaman siguen usando `stock`. En Compose, el nombre del servicio funciona igual.

Un nombre no resuelve por uno de estos cuatro motivos:

1. Está mal escrito.
2. Quien llama está en la `bridge` predeterminada, que no tiene nombres.
3. Los dos contenedores están en redes distintas.
4. El contenedor que tiene el nombre no está en ejecución.

## Ejemplos

Inicia la primera versión con el alias `stock` y un cliente en la misma red. El cliente pregunta la dirección del alias y después lo llama:

```bash
docker network create names-net
docker build --tag names-api:1 stockyard
docker run --detach --name names-v1 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker run --detach --name names-client --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

Cambia la versión. El cliente no cambia ni se reinicia:

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker rm --force names-v1
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

Las dos respuestas antes del cambio y las dos después. Tus direcciones pueden ser otras:

```text
172.18.0.2
{"status": "ok"}
172.18.0.4
{"status": "ok"}
```

La dirección cambió, y el nombre no. Quien escribió la dirección IP en una configuración estaría ahora llamando a nadie. Conserva `names-v2` y `names-client`.

## Errores comunes

Leer "Connection refused" como un problema de nombre: si la conexión fue rechazada, el nombre ya se resolvió. Leer "Temporary failure in name resolution" como algo que pasa con el tiempo: en una red de Docker, suele ser uno de los cuatro motivos. Un programa que guarda la primera dirección en memoria: después de un reemplazo, debe preguntar otra vez o reiniciarse.

## Seguridad

Un nombre no es una identidad. Cualquier contenedor de la red puede recibir el alias `stock`, y, si dos lo tienen, las llamadas pueden ir a cualquiera de ellos. Decide quién entra en la red y no trates un nombre como una contraseña.

## Actividad guiada

Inicia un contenedor más, `names-orders`, y después ejecuta cuatro llamadas que fallan:

```bash
docker run --detach --name names-orders --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(open('/srv/orders.csv').read())"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stok'))"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import socket; print(socket.gethostbyname('names-orders'))"
docker exec names-client python -c "import socket; socket.create_connection(('stock', 9999), 3)"
```

Una de las cuatro no es un problema de nombre. ¿Cuál, y cómo lo muestra el mensaje? Para las otras tres, elige el motivo de la lista de arriba y encuentra un comando que lo demuestre. Compara con la [respuesta](../answers/README.es.md#nombres-de-servicio-y-dns).

## Resumen

En tu propia red, un contenedor responde por su nombre y sus alias mientras se ejecuta. Usa un alias para la función y deja que la dirección cambie. Cuando un nombre falla, comprueba la escritura, las redes y el estado del contenedor, en ese orden.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Redes propias](../user-defined-networks/README.es.md) · [Siguiente: Aislar servicios](../isolating-services/README.es.md)
