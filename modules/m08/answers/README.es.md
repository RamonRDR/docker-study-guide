# M08: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Códigos de salida y estados

| Contenedor | Estado | Código | Siguiente comprobación |
|---|---|---|---|
| `code-a` | `created` | 126 | El archivo existe, pero no es un programa: corrige el comando |
| `code-b` | `exited` | 3 | El log, que dice `2 items missing`; solo este programa sabe qué significa 3 |
| `code-c` | `exited` | 137 | `OOMKilled` es `false`, así que fue `docker stop` |
| `code-d` | `created` | 125 | El mensaje: la red no existe |

El 125 de `code-d` es el código del comando `docker run`, por eso aparece en la terminal. El registro del contenedor puede tener otro número: con Docker 29.10, es 128. El texto en `State.Error` es el mismo.

En `code-c`, `sleep` era el PID 1 e ignoró SIGTERM, así que la engine usó SIGKILL después de 10 segundos. En `code-stop`, `--init` era el PID 1 y `sleep` era un proceso normal, que SIGTERM termina de inmediato.

En el último caso, comprueba primero `OOMKilled`, porque el límite de memoria es el motivo más común de un SIGKILL que nadie pidió. Si es `false`, busca a una persona o una herramienta que usó `docker kill` o `docker rm --force`, o una falta de memoria en todo el equipo. El comando de la comprobación, en `code-c`, y la limpieza:

```bash
docker inspect --format "{{.State.ExitCode}} {{.State.OOMKilled}}" code-c
docker rm code-ok code-error code-missing code-stop code-a code-b code-c code-d
```

```text
137 false
```

[Volver a la lección](../exit-codes-and-states/README.es.md)

## Logs útiles

La variable `LOG_FILE` envía las líneas a `/tmp/orders.log`, dentro del contenedor. Este comando las muestra mientras el contenedor está en ejecución:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml exec orders tail -n 2 /tmp/orders.log
```

`/tmp` es un `tmpfs`, así que el archivo desaparece incluso con una parada simple. El log se perdería justo cuando un fallo terminara el contenedor. El servicio corregido no tiene el bloque `environment` y tiene este:

```yaml
    logging:
      driver: json-file
      options:
        # At most 3 files of 1 MB: the oldest one is deleted.
        max-size: "1m"
        max-file: "3"
```

El log ocupa unos 3 MB como máximo. Inicia el proyecto de nuevo y espera unos seis segundos. En Bash, `grep` conserva las líneas con una palabra:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | grep WARNING
```

En PowerShell:

```powershell
docker compose --file practice/m08/useful-logs/start/compose.yaml logs --since 1m | Select-String WARNING
```

```text
orders-1  | WARNING order 5 waits: BOLT-M8 is out of stock
```

El nivel al inicio de cada línea es lo que hace posible esta búsqueda. El archivo completo está [aquí](../../../practice/m08/useful-logs/answer/compose.yaml). Limpia:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml down
docker image rm log-orders:1 useful-logs-orders:1
```

[Volver a la lección](../useful-logs/README.es.md)

## Límites de memoria y CPU

`limit-list` no imprime nada y termina con 137, y `limit-stream` imprime `1000000 labels` y termina con 0. La lista necesita más de 100 MB, y la segunda versión mantiene solo un rótulo en memoria. Confirma con:

```bash
docker ps --all --filter name=limit- --format "{{.Names}}: {{.Status}}"
```

```text
limit-child: Exited (0) 5 seconds ago
limit-stream: Exited (0) 6 seconds ago
limit-list: Exited (137) 7 seconds ago
limit-memory: Exited (137) 25 seconds ago
```

Cambia el programa. Con un límite mayor, la primera versión funciona hoy y vuelve a fallar cuando la tienda tenga dos millones de rótulos. Sube el límite cuando la necesidad es real y tiene un máximo conocido.

El tercer caso imprime `helper ended with -9`, y `docker inspect` muestra:

```text
0 true
```

El kernel terminó el proceso auxiliar, no el principal, que continuó y terminó bien. Para Python, `-9` significa que la señal 9 terminó el auxiliar. Así que el código de salida solo puede ocultar una falta de memoria: lee los dos campos. Este es el resultado en el equipo Linux de esta lección. Limpia:

```bash
docker rm limit-memory limit-list limit-stream limit-child
```

[Volver a la lección](../resource-limits/README.es.md)

## Políticas de reinicio

El número entre paréntesis es el código de salida. Los logs, resumidos:

```text
api: Restarting (1) 1 second ago
prepare: Restarting (0) 1 second ago

prepare-1  | database ready
prepare-1  | database ready
api-1      | ValueError: invalid literal for int() with base 10: '8080/tcp'
```

- `prepare` termina con 0. No tiene nada malo: la tarea terminó, y `always` la inició otra vez, sin fin.
- `api` termina con 1. `STOCKYARD_PORT` tiene el valor `8080/tcp`, que Python no puede convertir en número. Este es el defecto oculto, y ninguna cantidad de reinicios lo corrige.

Las líneas corregidas, la primera en `prepare` y las demás en `api`:

```yaml
    restart: on-failure:3

    environment:
      STOCKYARD_PORT: "8080"
    restart: unless-stopped
    depends_on:
      prepare:
        condition: service_completed_successfully
```

La condición solo es posible ahora: con `always`, la tarea nunca queda terminada. `unless-stopped` es mejor que `always` aquí, porque una API que detuviste a propósito no debe volver cuando el equipo se enciende. El archivo completo está [aquí](../../../practice/m08/restart-policies/answer/compose.yaml). El verificador elimina lo que inicia. Comprueba que no quedó nada de tu prueba:

```bash
docker ps --all --filter name=restart-policies
docker image ls stockyard-practice:m08-restart
```

Las dos listas muestran solo el encabezado. Si la imagen `stockyard-practice:m08-restart` sigue ahí, elimínala con `docker image rm`.

[Volver a la lección](../restart-policies/README.es.md)

## Uso de disco y limpieza

1. Nada. El contenedor detenido `disk-catalog` todavía usa la imagen, así que está en uso.
2. Los dos contenedores, con sus logs y con los 20 MB de `/tmp/export.csv`. Si alguien necesitaba ese archivo, desapareció.
3. La imagen `disk-catalog:1`. Ningún contenedor la usa ahora. `practice-python:3.12` se queda, porque no tiene la label.
4. Nada. Los dos volúmenes tienen nombre, y sin `--all` solo se eliminan volúmenes sin nombre.

El filtro `label!=` excluye una label. Dos filtros juntos deben cumplirse los dos. La [página del comando](https://docs.docker.com/reference/cli/docker/volume/prune/) explica las combinaciones:

```bash
docker volume prune --all --filter label=disk.lesson=m08 --filter label!=disk.keep
docker volume ls --filter label=disk.lesson=m08
```

```text
Deleted Volumes:
disk-scratch

Total reclaimed space: 0B
DRIVER    VOLUME NAME
local     disk-orders
```

Para un solo volumen, `docker volume rm disk-scratch` es más simple y más seguro; el filtro vale la pena cuando hay muchos. La lección termina aquí, así que elimina el último por su nombre:

```bash
docker volume rm disk-orders
```

[Volver a la lección](../disk-usage/README.es.md)

## Diagnosticar un conjunto roto

1. **El nombre de la base de datos.** `migrate` tiene `DB_NAME: stock`. La API no tiene esa variable, así que usa el valor predeterminado, `stockyard`, que también es el nombre en `db`. Escribe `DB_NAME: stockyard`. Ahora `migrate` termina con 0, y la API se inicia, pero la llamada sigue fallando. Después de unos segundos:

```text
api: Exited (137) 11 seconds ago
db: Up 24 seconds (healthy)
migrate: Exited (0) 15 seconds ago
```

2. **El límite de memoria.** El código 137 y un log vacío piden una comprobación más, `docker inspect --format "{{.State.OOMKilled}} {{.RestartCount}}" broken-stack-api-1`. Muestra `true 3`: el kernel terminó la API antes de que escribiera una línea, y la política lo intentó 3 veces más. El archivo tiene `mem_limit: 24m`, y `docker stats` muestra que la API sana usa unos 43 MB. Escribe `128m` en `mem_limit` y en `memswap_limit`. Ahora la API está sana, y la llamada falla de otra forma:

```text
curl: (56) Recv failure: Connection reset by peer
```

3. **El puerto publicado.** La comprobación de salud se ejecuta dentro, así que el proceso está bien, y el problema está entre el equipo y el contenedor. `docker compose ps` muestra `127.0.0.1:8080->8000/tcp`, y el log de la API dice que escucha en el 8080. Escribe 8080 como el puerto del contenedor.

Las tres causas dieron tres síntomas distintos, cada uno visible solo después de corregir el anterior. Confirma con el mismo comando, desde la carpeta principal:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml up --build --detach --wait
curl http://127.0.0.1:8080/health
```

Imprime `{"status":"ok"}`. El archivo completo está [aquí](../../../practice/m08/debugging-a-broken-stack/answer/compose.yaml). Limpia:

```bash
docker compose --file practice/m08/debugging-a-broken-stack/start/compose.yaml down --volumes
docker image rm stockyard-practice:m08-debug
rm stockyard-postgresql/secrets/db_password.txt
```

[Volver a la lección](../debugging-a-broken-stack/README.es.md)

## Más allá de un equipo

El log completo, en el equipo de esta lección:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
client-1  | no answer, 16.4 seconds after the last line
client-1  | answer, 0.2 seconds after the last line
client-1  | no answer, 11.3 seconds after the last line
client-1  | answer, 0.8 seconds after the last line
```

- **La parada de una copia.** Una llamada falló, porque fue a la copia que se estaba deteniendo, y la siguiente encontró la otra. Tu cliente puede no notar nada.
- **La actualización de las dos.** La interrupción es casi igual que con una sola copia. Compose reemplazó las dos al mismo tiempo, así que por un momento no había ninguna. Un orquestador reemplaza una y espera a que esté sana antes de tocar la siguiente.

Los casos:

1. Compose basta: una tienda, con tiempo cada noche para una actualización. Lo primero que falta es una copia de seguridad en otro equipo, con restauración probada.
2. No basta. La pérdida del equipo, e incluso cada actualización, detendría los pagos. Necesita varios equipos y un orquestador o un servicio administrado, y una base de datos que también sobreviva a la pérdida de un equipo. HTTPS y autenticación van antes que todo.
3. Compose basta. El tamaño no es el problema: faltan alertas. Un orquestador también fallaría en silencio durante cinco días.

Limpia y vuelve a la carpeta principal:

```bash
docker compose down
docker image rm stockyard-practice:m08-beyond beyond-client:1
cd ../../../..
```

[Volver a la lección](../beyond-one-machine/README.es.md)
