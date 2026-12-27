# Acceder al equipo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar las formas en que un contenedor accede a un servicio del equipo y sus límites en cada sistema

## Prerrequisitos

[Aislar servicios](../isolating-services/README.es.md), con Python en el equipo, el puerto 8095 libre y dos terminales en la carpeta principal del repositorio.

## Conceptos

A veces la dirección es la contraria: el programa del contenedor necesita un servicio que se ejecuta directamente en tu equipo, como una base de datos antigua instalada sin Docker. `localhost` no funciona, porque es el propio contenedor. Estas son las opciones:

| Opción | Dónde funciona | Qué saber |
|---|---|---|
| El nombre `host.docker.internal` | Docker Desktop | Existe sin ninguna opción |
| El mismo nombre, con `--add-host host.docker.internal:host-gateway` | Docker Engine en Linux | Tú creas el nombre en cada contenedor |
| Mover el servicio a un contenedor | Todos los sistemas | La mejor cuando es posible: misma red, llamada por nombre |

`host-gateway` se reemplaza por la dirección del equipo en la red predeterminada de Docker, normalmente `172.17.0.1`. Un servicio que escucha solo en el `127.0.0.1` de un equipo Linux no responde en esa dirección. Es la misma regla de [Qué significa localhost](../localhost-in-containers/README.es.md), en la otra dirección.

## Ejemplos

En la primera terminal, inicia un servicio en el equipo, sin Docker. Comparte una carpeta con un precio ficticio, y solo con este equipo:

```bash
python -m http.server 8095 --bind 127.0.0.1 --directory practice/m04/reaching-the-host/shared
```

En la segunda terminal, prueba tres formas de llegar a él desde un contenedor:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://localhost:8095/price.txt', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
docker run --rm --add-host host.docker.internal:host-gateway --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://host.docker.internal:8095/price.txt', timeout=3).read().decode())"
```

## Resultados esperados

En Linux con Docker Engine, las tres fallan. La última línea de cada una:

```text
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

1. `localhost` es el contenedor, donde nada escucha en el 8095.
2. El nombre no existe, porque nadie lo creó.
3. El nombre existe y llega al equipo, pero el servicio escucha solo en `127.0.0.1`.

En Docker Desktop, la segunda encuentra el nombre. Esta guía no se ejecutó ahí, y la [documentación](https://docs.docker.com/desktop/features/networking/networking-how-tos/), leída en diciembre de 2026, no dice si un servicio que escucha solo en `127.0.0.1` responde. Prueba primero con `127.0.0.1`, porque es la dirección más segura.

## Errores comunes

Escribir `172.17.0.1` en el código: la dirección puede cambiar entre equipos, y en Docker Desktop no es una dirección de tu sistema. Olvidar `--add-host` en solo uno de varios contenedores. Ver un tiempo de espera agotado en Linux con todo correcto: un firewall del equipo puede bloquear las llamadas que vienen de los contenedores.

## Seguridad

La respuesta rápida que aparece en los foros es hacer que el servicio escuche en `0.0.0.0`. En el equipo, eso lo abre a todas las redes a las que está conectado, incluida la de una cafetería. Los servicios de desarrollo muchas veces no tienen contraseña. Elige la dirección más restringida que funcione, comparte solo la carpeta o los datos necesarios y detén el servicio al final. Esta guía no usa `--network host`, que quita el aislamiento de red del contenedor.

## Actividad guiada

En Linux, haz que la tercera llamada funcione sin `0.0.0.0`. Primero, pregunta a Docker la dirección del equipo en la red predeterminada:

```bash
docker network inspect --format "{{range .IPAM.Config}}{{.Gateway}}{{end}}" bridge
```

Detén el servicio con Ctrl+C e inícialo de nuevo con otro `--bind`. Predice si todavía responde en el `127.0.0.1` del equipo. En Docker Desktop, repite en su lugar la segunda llamada y anota qué ocurre. Después elige una opción de la tabla para cada caso:

1. La API en un contenedor necesita un PostgreSQL nuevo para desarrollo.
2. El equipo de trabajo tiene Windows, macOS y Linux, y todos necesitan un servidor de licencias instalado en cada equipo.

Compara con la [respuesta](../answers/README.es.md#acceder-al-equipo).

## Resumen

`localhost` nunca sale del contenedor. `host.docker.internal` da nombre al equipo: listo en Docker Desktop, creado con `--add-host` en Linux. El servicio también debe escuchar en una dirección a la que llegue el contenedor, y esa dirección debe ser la más restringida posible.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Aislar servicios](../isolating-services/README.es.md) · [Siguiente: Diagnosticar una conexión](../network-diagnosis/README.es.md)
