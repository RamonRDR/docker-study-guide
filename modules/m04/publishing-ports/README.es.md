# Publicar puertos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar un puerto solo en el equipo local y distinguirlo de EXPOSE

## Prerrequisitos

[Copia y restauración de volúmenes](../../m03/backup-and-restore/README.es.md), con Docker en ejecución, los puertos 8085 a 8087 libres y la terminal en la carpeta principal del repositorio.

## Conceptos

Un contenedor tiene su propia red, con sus propios puertos. Un programa que escucha en el puerto 8080 de ahí no ocupa el puerto 8080 de tu equipo, y una llamada a tu equipo no llega hasta él. Publicar un puerto es pedir a la engine que entregue las conexiones de un puerto del equipo a un puerto del contenedor.

La dirección al inicio de `--publish` decide quién puede llamar:

| Lo que escribes | Quién llega al contenedor a través del equipo |
|---|---|
| `--publish 127.0.0.1:8085:8080` | Solo programas de este equipo |
| `--publish 8085:8080` | También otros equipos que llegan a cualquier dirección de este |
| `EXPOSE 8080` en el Dockerfile | Nadie: no publica nada |

`EXPOSE` es una nota en la imagen para personas y herramientas: "el programa usa este puerto". No abre el puerto, y un puerto se puede publicar sin ella.

## Ejemplos

El Dockerfile de Stockyard tiene `EXPOSE 8080`. Inicia la misma imagen dos veces, sin y con un puerto publicado:

```bash
docker build --tag publish-api:1 stockyard
docker run --detach --name publish-none --cap-drop ALL publish-api:1
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
docker ps --filter name=publish- --format "{{.Names}}: {{.Ports}}"
docker port publish-local
```

Llama al puerto publicado. Si la llamada falla justo después del inicio, espera un segundo y repítela, porque el programa todavía está iniciando. En Bash:

```bash
curl http://127.0.0.1:8085/health
```

En PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8085/health
```

## Resultados esperados

Las listas y la respuesta en Bash:

```text
publish-local: 127.0.0.1:8085->8080/tcp
publish-none: 8080/tcp
8080/tcp -> 127.0.0.1:8085
{"status": "ok"}
```

`8080/tcp` solo viene de `EXPOSE`. Únicamente la línea con una dirección y una flecha es un puerto publicado, y `docker port` lista solo esos.

## Errores comunes

Intercambiar los números: el puerto del equipo va primero y el del contenedor va al final. Agregar `EXPOSE` para "abrir" un puerto. Intentar publicar un puerto de un contenedor que ya existe: se define al crearlo, así que crea otro.

## Seguridad

Escribe siempre `127.0.0.1`, salvo cuando otros equipos de verdad deban llamar. La opción `--publish-all` también usa todas las direcciones del equipo. En Linux, las reglas de `ufw` no detienen un puerto publicado, como explica la [página sobre firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/). Las versiones de la engine anteriores a la 28.0.0 también tenían un fallo: equipos de la misma red local podían llegar a puertos publicados en `127.0.0.1`. La [página sobre puertos](https://docs.docker.com/engine/network/port-publishing/) tiene la regla actual.

## Actividad guiada

La imagen `practice-python:3.12` no tiene `EXPOSE`. Con `publish-local` todavía en ejecución, predice para cada comando: ¿se inicia el contenedor? ¿Y una llamada a su puerto del equipo recibe respuesta?

```bash
docker run --detach --name publish-silent --publish 127.0.0.1:8086:8000 --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker run --detach --name publish-wrong --cap-drop ALL --publish 127.0.0.1:8087:9000 publish-api:1
docker run --detach --name publish-twin --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

Ejecútalos, observa con `docker ps --all --filter name=publish-` y llama a los puertos 8086 y 8087. ¿Qué demuestra cada resultado? Compara con la [respuesta](../answers/README.es.md#publicar-puertos), que también hace la limpieza.

## Resumen

`--publish DIRECCIÓN:EQUIPO:CONTENEDOR` une un puerto del equipo con un puerto del contenedor. `127.0.0.1` lo mantiene en este equipo. `EXPOSE` solo documenta, y la engine no comprueba si un programa escucha en el puerto que publicas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Qué significa localhost](../localhost-in-containers/README.es.md)
