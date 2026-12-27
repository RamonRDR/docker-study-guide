# M05: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Tu primer archivo Compose

Estas líneas faltaban en el servicio:

```yaml
environment:
  STOCKYARD_DB: /data/stock.db
ports:
  - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
read_only: true
```

- Sin `environment`, la API funciona, pero guarda los datos en el archivo predeterminado de la imagen, `/data/stockyard.db`.
- Sin `ports`, el servicio queda sano y el equipo no puede llamarlo.
- Sin `read_only`, nada falla, y por eso esta es la más fácil de pasar por alto.

El servicio se iniciaría sin los artículos antiguos. Compose agrega el nombre del proyecto al volumen, así que `data` en este archivo es el volumen `stock-from-run_data`, y el comando usaba uno llamado solo `data`. La lección de copias de seguridad de M03 muestra cómo mover el contenido de un volumen. El archivo completo está [aquí](../../../practice/m05/first-compose-file/answer/compose.yaml).

[Volver a la lección](../first-compose-file/README.es.md)

## Comandos diarios de Compose

1. `start 1` y `start 2`. `up` inició otra vez el mismo contenedor, así que su log continúa.
2. Las mismas dos líneas. El contenedor ya estaba en ejecución y era igual al archivo, así que Compose respondió `Running` y no hizo nada.
3. Nada. `down` eliminó el contenedor y, con él, el log.
4. Solo `start 3`. El contenedor es nuevo y su log está vacío, pero el diario en el volumen todavía tenía dos líneas.
5. Solo `start 1`. `down --volumes` borró también el diario.

Elimina todo por su nombre y vuelve a la carpeta principal:

```bash
docker compose down --volumes
docker image rm shift-journal:1
cd ../../../..
```

[Volver a la lección](../compose-commands/README.es.md)

## Varios servicios

- **Red.** `api` estaba en `stock` y `report` en `office`. Sin una red en común, el nombre `api` no existe para `report`. Su log diría:

```text
report-1  | no answer: <urlopen error [Errno -2] Name or service not known>
```

- **Volumen.** Estaba montado en `/srv/data`, pero la API escribe en `/data`. Con `read_only`, esa carpeta no acepta escritura, así que la API nunca queda sana.
- **Puerto.** `report` no escucha en ningún puerto, así que el 9000 no sirve para nada. Solo ocuparía un puerto del equipo.

En el archivo corregido, los dos servicios tienen esta lista, y `office` ya no se declara al final:

```yaml
networks:
  - stock
```

El archivo completo está [aquí](../../../practice/m05/services-and-networks/answer/compose.yaml).

[Volver a la lección](../services-and-networks/README.es.md)

## Orden de inicio y disponibilidad

`prepare` espera a que la base de datos responda, y `report` espera a que exista la tabla:

```yaml
prepare:
  depends_on:
    db:
      condition: service_healthy

report:
  depends_on:
    prepare:
      condition: service_completed_successfully
```

- `report` no necesita nombrar `db`, porque `prepare` solo puede terminar bien después de que `db` esté sana. Nombrarla también sería correcto, y más claro si un día se elimina `prepare`.
- Con `service_started`, `report` se iniciaría junto con `prepare` y podría buscar una tabla que todavía no existe.
- `--host 127.0.0.1` importa. En el primer inicio, esta imagen ejecuta un servidor temporal que responde solo dentro del contenedor, por un archivo de socket. Sin la opción, la comprobación podría pasar demasiado pronto.

El archivo completo está [aquí](../../../practice/m05/startup-order/answer/compose.yaml). La página de Docker sobre el [orden de inicio](https://docs.docker.com/compose/how-tos/startup-order/) tiene las reglas actuales. Guarda la imagen `practice-postgres:17` para M06.

[Volver a la lección](../startup-order/README.es.md)

## Variables y archivos .env

1. `north`, `5`, `red` y 15 caracteres. La terminal gana a `.env` cuando Compose completa el archivo, y `run --env` gana a `env_file` en el contenedor.
2. `north`, `20`, `white` y 15 caracteres. Sin un valor, Compose usa el predeterminado, y `environment` sigue existiendo, con `white`. Gana al `blue` de `env_file`.
3. La línea nueva une los dos lados: Compose la completa con `.env`, y `environment` la lleva al contenedor.

```yaml
environment:
  WAREHOUSE: ${WAREHOUSE}
```

Haz la limpieza. `git restore` devuelve `compose.yaml` a la versión del repositorio. En PowerShell, `rm` también funciona:

```bash
docker compose down
docker image rm label-settings:1
rm .env
git restore compose.yaml
cd ../../../..
```

[Volver a la lección](../variables-and-env-files/README.es.md)

## Overrides y perfiles

El archivo corregido:

```yaml
services:
  api:
    environment:
      STOCKYARD_DB: /tmp/test.db
    ports: !reset []
```

- `ports: []` suma una lista vacía a la lista del primer archivo, así que el puerto se queda. `!reset` elimina lo que vino antes.
- `STOCKYARD_DATABASE` se agregó al entorno sin error, porque Compose no sabe qué nombres lee un programa. La API ignoró ese nombre y usó el volumen.

Con `/tmp/test.db`, los datos están en el `tmpfs`, así que cada inicio de las pruebas empieza vacío. El volumen sigue montado, pero la API no escribe en él. El archivo completo está [aquí](../../../practice/m05/overrides-and-profiles/answer/compose.test.yaml).

[Volver a la lección](../overrides-and-profiles/README.es.md)

## Reconstruir durante el desarrollo

1. `watch` reconstruye la imagen y crea un contenedor nuevo. El log tiene solo `version 2, limit 10, shelf B2`.
2. `watch` copia el archivo y reinicia el mismo contenedor. El log termina con `version 3, limit 10, shelf B2`.
3. No ocurre nada. Ninguna regla tiene la ruta `compose.yaml`, así que el log no cambia.

Después de `up --detach`, el log tiene solo esta línea:

```text
board-1  | version 2, limit 20, shelf B2
```

La versión volvió de 3 a 2. El nuevo `LIMIT` exige un contenedor nuevo, y viene de la imagen del paso 1, construida antes de que existiera la versión 3. El archivo sincronizado estaba solo en el contenedor que Compose reemplazó. `up --build` junta todo. Después, limpia y restaura los archivos:

```bash
docker compose up --build --detach
docker compose logs
docker compose down
docker image rm shelf-board:1
git restore Dockerfile board.py compose.yaml
cd ../../../..
```

La nueva línea es `version 3, limit 20, shelf B2`.

[Volver a la lección](../rebuild-and-watch/README.es.md)

## Validar un archivo Compose

Cuatro líneas causaron los cinco problemas:

- `${STOCKYARD_ADDRESS:-0.0.0.0}` en el puerto. El resultado muestra `host_ip: 0.0.0.0`, todas las direcciones del equipo. Escribe `127.0.0.1`, sin variable.
- `${STOCKYARD_READ_ONLY:-false}` en `read_only`. El servicio en el resultado no tiene la línea `read_only`. Una protección no debe depender de una variable que alguien puede olvidar.
- `cap_drop` en el servicio, solo con `NET_RAW`. Una clave en el servicio reemplaza la del bloque compartido; aquí las listas no se suman, porque es un solo archivo y no la combinación de dos. Quítala, y `ALL` vuelve.
- `./data:/data` en los volúmenes. El `./` lo convierte en una carpeta del equipo, `type: bind`. Esto causa dos problemas, porque el volumen `data` declarado al final queda sin uso, y Compose lo deja fuera del resultado. Escribe `data:/data`.

La dirección del puerto y el `./` se pueden ver en el archivo si lees con cuidado. El `ALL` perdido y el `read_only` son más fáciles de ver en el resultado. El archivo completo está [aquí](../../../practice/m05/validating-compose/answer/compose.yaml).

[Volver a la lección](../validating-compose/README.es.md)
