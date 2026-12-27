# Diagnosticar una conexión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir una conexión fallida por nombre, red, puerto, dirección y proceso

## Prerrequisitos

[Acceder al equipo](../reaching-the-host/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

"No conecta" tiene muchas causas, y cambiar cosas al azar puede ocultar la primera y agregar otra. Una conexión pasa por cinco puntos. Compruébalos en este orden y detente en el primero que falle:

| Punto | Pregunta | Dónde mirar |
|---|---|---|
| 1. Nombre | ¿Quien llama puede resolverlo? | `gethostbyname` dentro de quien llama |
| 2. Red | ¿Están los dos en la misma red? | `docker ps --all` con `{{.Networks}}` |
| 3. Puerto | ¿Es el puerto en el que escucha el servicio? | `docker logs` del servicio |
| 4. Dirección | ¿Escucha en `0.0.0.0` o solo en `127.0.0.1`? | El mismo registro |
| 5. Proceso | ¿Está vivo y responde bien? | Estado y errores en el registro |

El mensaje de error ya dice por dónde empezar:

- Un nombre que no resuelve: puntos 1 y 2. Un proceso detenido también pierde su nombre.
- "Connection refused": el nombre y la red funcionan. Puntos 3 y 4.
- Conectó, pero se cerró o dio un error: punto 5.
- Tiempo de espera agotado: nadie llegó siquiera a rechazar. Sospecha de una dirección IP de otra red o de un firewall.

## Ejemplos

Antes de buscar un defecto, mira lo que muestra una conexión sana. Inicia un cliente y un servicio que funciona:

```bash
docker network create trace-front
docker network create trace-back
docker build --tag trace-api:1 stockyard
docker run --detach --name trace-client --network trace-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker run --detach --name trace-good --network trace-front --cap-drop ALL trace-api:1
```

Pasa por los cinco puntos, siempre preguntando desde el cliente:

```bash
docker exec trace-client python -c "import socket; print(socket.gethostbyname('trace-good'))"
docker ps --all --filter name=trace- --format "{{.Names}}: {{.State}} {{.Networks}}"
docker logs trace-good
docker exec trace-client python -c "import socket; socket.create_connection(('trace-good', 8080), 3); print('open')"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-good:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

El nombre da una dirección, los dos están en `trace-front`, el registro muestra la dirección y el puerto, el puerto se abre y el proceso responde. Tu dirección IP puede ser otra, y el registro también puede mostrar llamadas de la comprobación de salud:

```text
172.18.0.3
trace-good: running trace-front
trace-client: running trace-front
stockyard listening on 0.0.0.0:8080
open
{"status": "ok"}
```

## Errores comunes

Probar desde el equipo cuando quien llama es un contenedor: son lugares distintos, así que prueba desde quien llama. Cambiar dos cosas a la vez: no sabrás cuál lo corrigió. Detenerse después de la primera corrección: el siguiente punto también puede tener un defecto, y un mensaje nuevo es un avance, no un fracaso.

## Seguridad

No "pruebes" quitando protecciones: publicar en todas las direcciones, unir todas las redes o ejecutar como root puede hacer que el error desaparezca y dejar la puerta abierta. Si cambias algo solo para probar, anótalo y deshazlo.

## Actividad guiada

Una compañera inició otra copia con prisa. El cliente debe llamar a `http://trace-stock:8080/health`:

```bash
docker run --detach --name trace-stock --network trace-back --env STOCKYARD_HOST=127.0.0.1 --env STOCKYARD_PORT=9300 --env STOCKYARD_DB=/stock/stockyard.db --cap-drop ALL trace-api:1
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

El comando tiene más de un defecto, y quizá ya veas algunos. Aun así, sigue las evidencias: en cada paso, escribe el mensaje, el punto de la tabla, el comando que demuestra la causa y la corrección más pequeña. Corrige una cosa, repite la llamada y continúa hasta que responda. Compara con la [respuesta](../answers/README.es.md#diagnosticar-una-conexión).

## Resumen

Sigue la conexión desde quien llama: nombre, red, puerto, dirección y proceso. Cada mensaje de error descarta los puntos anteriores. Demuestra una causa, corrige una cosa y repite la misma llamada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Acceder al equipo](../reaching-the-host/README.es.md)
