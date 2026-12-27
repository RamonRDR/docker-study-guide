# Orden de inicio y disponibilidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer que un servicio espere a que su dependencia esté sana, no solo iniciada

## Prerrequisitos

[Varios servicios](../services-and-networks/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

"Iniciado" y "listo" son momentos distintos. Un servidor de base de datos se inicia en un instante, pero necesita unos segundos para preparar sus archivos antes de aceptar conexiones. Un servicio que se conecta en ese intervalo recibe un error.

`depends_on` define el orden. Su `condition` dice qué esperar:

| Condición | El servicio se inicia cuando la dependencia | Úsala para |
|---|---|---|
| `service_started` | Se inició; la forma corta, en lista, significa esto | Una dependencia que puede llegar después |
| `service_healthy` | Pasa su comprobación de salud | Servidores, como una base de datos |
| `service_completed_successfully` | Terminó con código de salida 0 | Tareas que se ejecutan una vez, como crear tablas |

`service_healthy` necesita una comprobación de salud en la dependencia. En M02 escribiste una en el Dockerfile. Para una imagen que no construiste, escribe `healthcheck` en el archivo Compose.

## Ejemplos

Esta lección usa PostgreSQL solo como ejemplo de inicio lento; M06 trata de la base de datos en sí. Si todavía no tienes su imagen, descárgala, con el nombre corto para los comandos:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
docker run --rm --user 70:70 --cap-drop ALL practice-postgres:17 postgres --version
```

En `practice/m05/startup-order/example/compose.yaml`, el servicio `question` se conecta una vez a `db` y pide el número 1. Tiene la forma corta, `depends_on` con `- db`. La base de datos se guarda en memoria, así que todo inicio es un primer inicio. Inícialo, espera unos cinco segundos y lee qué ocurrió:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml up --detach
docker compose --file practice/m05/startup-order/example/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
```

Ahora la base de datos está lista. Inicia solo el servicio que falló, lee su log otra vez y elimina el proyecto:

```bash
docker compose --file practice/m05/startup-order/example/compose.yaml start question
docker compose --file practice/m05/startup-order/example/compose.yaml logs question
docker compose --file practice/m05/startup-order/example/compose.yaml down
```

## Resultados esperados

`docker run` muestra `postgres (PostgreSQL) 17.12`. Después, `question` falla, aunque se inició después de `db`:

```text
db: Up 5 seconds
question: Exited (2) 5 seconds ago

question-1  | psql: error: connection to server at "db" (172.18.0.2), port 5432 failed: Connection refused
```

La segunda vez, sin cambios en el archivo, el log termina con la respuesta:

```text
question-1  |  answer
question-1  | --------
question-1  |       1
question-1  | (1 row)
```

El orden era correcto las dos veces. Lo que cambió fue la disponibilidad de `db`.

## Errores comunes

Agregar `sleep 10` antes del comando: es poco en un equipo lento y demasiado en uno rápido. Usar `service_healthy` para una dependencia sin comprobación de salud: Compose se detiene con un error que dice que no hay un healthcheck configurado. Creer que `depends_on` protege el servicio durante toda su vida: solo actúa cuando Compose lo inicia. Si la base de datos se reinicia después, el propio programa debe intentarlo otra vez.

## Seguridad

La contraseña en estos archivos es falsa, y la base de datos no tiene puerto publicado ni volumen. No copies esta forma en un proyecto real: una contraseña en un archivo Compose va a Git. M06 usa un archivo separado para ella.

## Actividad guiada

El proyecto en `practice/m05/startup-order/start/compose.yaml` tiene tres servicios: `db`, `prepare`, que crea una tabla y termina, y `report`, que lee la tabla. Antes de abrir el archivo, escribe qué debe esperar cada servicio. Después, ejecuta:

```bash
python practice/check.py m05/startup-order
```

```text
Checking practice/m05/startup-order/start/compose.yaml
problem: prepare: does not wait for db (service_healthy)
problem: report: does not wait for prepare (service_completed_successfully)
problem: db: no health check
Result: 3 problem(s).
```

Agrega esta comprobación a `db`. `pg_isready` viene con PostgreSQL y dice si el servidor acepta conexiones:

```yaml
healthcheck:
  test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "practice"]
  interval: 1s
  timeout: 3s
  retries: 30
```

Corrige los dos `depends_on` y ejecuta el verificador con `--run`. ¿Por qué `report` no necesita nombrar `db`? Compara con la [respuesta](../answers/README.es.md#orden-de-inicio-y-disponibilidad).

## Resumen

El `depends_on` corto da orden, no disponibilidad. Para un servidor, usa una comprobación de salud y `service_healthy`; para una tarea que se ejecuta una vez, usa `service_completed_successfully`. El programa todavía debe manejar una dependencia que falla después.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Varios servicios](../services-and-networks/README.es.md) · [Siguiente: Variables y archivos .env](../variables-and-env-files/README.es.md)
