# Tu primer archivo Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Convertir un comando docker run largo en un archivo Compose e iniciarlo

## Prerrequisitos

[Diagnosticar una conexión](../../m04/network-diagnosis/README.es.md), con la imagen `practice-python:3.12` disponible y la terminal en la carpeta principal del repositorio.

## Conceptos

Un `docker run` largo tiene un problema: vive en el historial de tu terminal. Una compañera no puede revisarlo, y una opción olvidada cambia el resultado. Un archivo Compose escribe las mismas decisiones en un archivo que va a Git.

Cada contenedor que quieres se convierte en un servicio, con un nombre dentro de `services`. La mayoría de las opciones tiene una clave con un nombre parecido:

| En `docker run` | En el servicio |
|---|---|
| La imagen y el comando después de ella | `image` y `command` |
| `--user`, `--workdir` | `user`, `working_dir` |
| `--publish`, `--env` | `ports`, `environment` |
| `--mount type=volume` | `volumes`, en el servicio y al final del archivo |
| `--read-only`, `--tmpfs` | `read_only`, `tmpfs` |
| `--cap-drop`, `--security-opt` | `cap_drop`, `security_opt` |

Algunas opciones desaparecen. `--name` no hace falta, porque Compose crea los nombres a partir del proyecto, el servicio y un número. `--detach` es una elección del momento, así que se queda en el comando `docker compose up`.

## Ejemplos

Este comando sirve una carpeta del contenedor como páginas web:

```bash
docker run --detach --name shelf-web --workdir /usr/share --user 10001 --cap-drop ALL --security-opt no-new-privileges:true --read-only --publish 127.0.0.1:8095:8000 practice-python:3.12 python -m http.server 8000
docker stop shelf-web
docker rm shelf-web
```

Las mismas decisiones están en `practice/m05/first-compose-file/example/compose.yaml`. El archivo usa la referencia completa de la imagen, porque otro equipo puede no tener tu nombre local corto:

```yaml
name: shelf-web

services:
  web:
    image: python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
    user: "10001"
    working_dir: /usr/share
    command: ["python", "-m", "http.server", "8000"]
    ports:
      # Only this machine can reach the server.
      - "127.0.0.1:8095:8000"
    read_only: true
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
```

`--file` dice qué archivo usar, así que puedes quedarte en la carpeta principal. Inícialo y mira el resultado:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml up --detach
docker compose --file practice/m05/first-compose-file/example/compose.yaml ps --format "{{.Name}} {{.Ports}}"
```

Pide la página. En Bash:

```bash
curl --silent --head http://127.0.0.1:8095/
```

En PowerShell:

```powershell
(Invoke-WebRequest http://127.0.0.1:8095/).StatusCode
```

Después, elimina el contenedor y su red:

```bash
docker compose --file practice/m05/first-compose-file/example/compose.yaml down
```

## Resultados esperados

El nombre tiene el proyecto, el servicio y un número:

```text
shelf-web-web-1 127.0.0.1:8095->8000/tcp
```

La respuesta de `curl` empieza con `HTTP/1.0 200 OK`, y PowerShell muestra `200`. Si la llamada falla en el primer segundo, repítela: el servidor todavía se estaba iniciando. `docker stop` y `down` tardan unos 10 segundos, porque este pequeño servidor no reacciona a la señal de parada.

## Errores comunes

Escribir `user: 10001` sin comillas: Compose lee un número y responde "user must be a string". Usar un volumen en el servicio y olvidar declararlo al final del archivo: "refers to undefined volume". Buscar el contenedor solo por el nombre del servicio: los comandos `docker` necesitan el nombre completo, y los comandos `docker compose` necesitan el servicio.

## Seguridad

Compose no agrega protección por sí solo. Si olvidas `read_only`, `cap_drop` o el `127.0.0.1` en la traducción, el servicio se inicia igual, con menos protección que la que tenía el comando. Compara opción por opción.

## Actividad guiada

Una compañera ejecutaba Stockyard con este comando. No lo ejecutes, solo léelo:

```text
docker run --detach --name stock --publish 127.0.0.1:8080:8080 --mount type=volume,src=data,dst=/data --env STOCKYARD_DB=/data/stock.db --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges:true stock-from-run:1
```

Alguien lo tradujo en `practice/m05/first-compose-file/start/compose.yaml` y perdió tres opciones. Encuéntralas comparando, antes de ejecutar el verificador:

```bash
python practice/check.py m05/first-compose-file
```

```text
Checking practice/m05/first-compose-file/start/compose.yaml
problem: api: writable root filesystem
problem: api: container port 8080 is not published
problem: api: STOCKYARD_DB is not /data/stock.db
Result: 3 problem(s).
```

Completa el archivo. En el lado del equipo del puerto, usa `${STOCKYARD_PORT:-8080}`, como hace Stockyard, y ejecuta el verificador con `--run`. Después, responde: ¿el nuevo servicio mostraría los artículos que la compañera guardó con `docker run`? Compara con la [respuesta](../answers/README.es.md#tu-primer-archivo-compose).

## Resumen

Un archivo Compose es un `docker run` que se puede leer, revisar y repetir. Traduce cada opción a su clave, deja los nombres a Compose y comprueba que no se perdió ninguna protección.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Comandos diarios de Compose](../compose-commands/README.es.md)
