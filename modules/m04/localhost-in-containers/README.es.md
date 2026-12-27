# Qué significa localhost

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar por qué localhost dentro de un contenedor no es el equipo y corregir un servicio que solo escucha allí

## Prerrequisitos

[Publicar puertos](../publishing-ports/README.es.md), con el puerto 9100 libre y la terminal en la carpeta principal del repositorio.

## Conceptos

`localhost` y `127.0.0.1` siempre significan "este mismo equipo", y para un programa en un contenedor el equipo es el contenedor. Cada contenedor tiene su propio `127.0.0.1`. El de tu equipo es otro, y el de cada uno de los demás contenedores también.

Esto tiene dos consecuencias:

- Un programa que **llama** a `localhost` busca el servicio en su propio contenedor.
- Un programa que **escucha** en `127.0.0.1` acepta solo llamadas de su propio contenedor. Un puerto publicado llega por la otra dirección, la que el contenedor tiene en la red de Docker, y ahí nadie responde.

La solución habitual es escuchar en `0.0.0.0`, que significa "todas las direcciones de este contenedor". Eso no abre el servicio a la red: esa decisión sigue en `--publish`.

## Ejemplos

La carpeta `practice/m04/localhost-in-containers/start` tiene un pequeño servicio de precios. Construye la imagen, publica su puerto y espera la comprobación de salud:

```bash
docker build --tag local-prices:1 practice/m04/localhost-in-containers/start
docker run --detach --name local-one --cap-drop ALL --publish 127.0.0.1:9100:9100 local-prices:1
docker exec local-one python -c "import time; time.sleep(4)"
docker ps --filter name=local-one --format "{{.Status}} {{.Ports}}"
docker logs local-one
```

Llama al servicio desde dentro, desde el equipo y desde otro contenedor. En PowerShell, usa `Invoke-RestMethod` en lugar de `curl`:

```bash
docker exec local-one python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
curl http://127.0.0.1:9100/price
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
```

## Resultados esperados

El contenedor está sano, su puerto está publicado, y el registro explica lo que sigue:

```text
Up 4 seconds (healthy) 127.0.0.1:9100->9100/tcp
prices listening on 127.0.0.1:9100
```

Solo la primera llamada tiene respuesta. Las otras dos fallan por motivos distintos:

```text
BOLT-M8 0.35
curl: (56) Recv failure: Connection reset by peer
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

La llamada del equipo llegó al contenedor, pero por una dirección en la que el servicio no escucha. La llamada del otro contenedor nunca salió de él: ahí, `127.0.0.1` es él mismo. El texto del primer error puede ser distinto en Docker Desktop.

## Errores comunes

Confiar en `healthy`: la comprobación se ejecuta dentro, donde `127.0.0.1` funciona. Cambiar el puerto publicado una y otra vez cuando el registro dice `127.0.0.1`. Usar `localhost` como dirección de una base de datos que está en otro contenedor: usa su nombre, tema de las próximas lecciones.

## Seguridad

Las dos direcciones protegen cosas distintas. Dentro, `0.0.0.0` es normal, pero los otros contenedores de la misma red pueden entonces llamar al servicio. En el equipo, mantén `127.0.0.1` en `--publish`. Si ejecutas el mismo programa sin contenedor, `0.0.0.0` sí lo abre a tu red, así que deja `127.0.0.1` como valor predeterminado del código.

## Actividad guiada

Corrige `practice/m04/localhost-in-containers/start/Dockerfile`, sin tocar `prices.py`:

```bash
python practice/check.py m04/localhost-in-containers
```

```text
Checking practice/m04/localhost-in-containers/start/Dockerfile
problem: missing instruction: ENV LISTEN_HOST=0.0.0.0
problem: remove this instruction: ENV LISTEN_HOST=127.0.0.1
Result: 2 problem(s).
```

Ejecuta el verificador también con `--run`. Inicia el contenedor sin red, así que no puede demostrar la llamada desde el equipo. Demuéstrala tú, con un contenedor nuevo. Después predice: ¿cuáles de las tres llamadas del ejemplo funcionan ahora, y puede otro equipo llamar al servicio? Compara con la [respuesta](../answers/README.es.md#qué-significa-localhost).

## Resumen

`127.0.0.1` pertenece a cada contenedor. Un servicio al que otros deben llegar escucha en `0.0.0.0` por dentro, y la dirección en `--publish` limita quién llega desde fuera. Una comprobación de salud no ve este problema.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Publicar puertos](../publishing-ports/README.es.md) · [Siguiente: Redes propias](../user-defined-networks/README.es.md)
