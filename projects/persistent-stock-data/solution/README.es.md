# Persistent Stock Data: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

La API escribía en `/tmp/stockyard.db`. `/tmp` es un `tmpfs`, así que cada contenedor nuevo empezaba vacío, mientras el volumen en `/data` nunca recibió un archivo. Por eso también `backup` no encontró nada: "unable to open database file".

Solo con eso reparado, aparecerían dos defectos más: la copia iba a un `tmpfs` que termina con la tarea, y la restauración apuntaba al original.

```yaml
# practice/m09/persistent-stock-data/answer/compose.yaml
name: stock-safe

x-hardening: &hardening
  read_only: true
  cap_drop:
    - ALL
  security_opt:
    - no-new-privileges:true

services:
  api:
    <<: *hardening
    build: ../../../../stockyard
    image: stock-safe-api:1
    environment:
      STOCKYARD_DB: /data/stockyard.db
    ports:
      - "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
    volumes:
      - data:/data
    tmpfs:
      - /tmp

  # The next three start only with "docker compose run".
  backup:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "backup.py"]
    scale: 0
    network_mode: none
    volumes:
      # It reads the stock and writes only the copy.
      - data:/data:ro
      - backups:/backups

  restore:
    <<: *hardening
    build: ./keeper
    image: stock-safe-keeper:1
    command: ["python", "restore.py"]
    scale: 0
    network_mode: none
    volumes:
      - backups:/backups:ro
      # Never the volume of the API: a bad backup must not destroy the original.
      - trial:/data

  # The same API on the restored volume, to read it as the shop would.
  inspect:
    <<: *hardening
    image: stock-safe-api:1
    command: ["python", "-c", "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT sku, quantity FROM items ORDER BY sku').fetchall())"]
    scale: 0
    network_mode: none
    volumes:
      - trial:/data
    tmpfs:
      - /tmp

volumes:
  data:
  backups:
  trial:
```

## Resultado esperado

```text
$ python practice/check.py m09/persistent-stock-data --answer --run
Checking practice/m09/persistent-stock-data/answer/compose.yaml
Result: no problem found.
```

La historia a mano, con el inventario de `BOLT-M8` cambiado a 0 por error después de la copia:

```text
$ docker compose run --rm backup
saved 2 items
$ docker compose run --rm restore
restored 2 items
$ docker compose run --rm inspect
[('BOLT-M8', 12), ('NUT-M8', 30)]
$ curl http://127.0.0.1:8080/items
[{"sku": "BOLT-M8", "quantity": 0}, {"sku": "NUT-M8", "quantity": 30}]
```

El volumen restaurado tiene 12, y el original todavía tiene el error. Compose también muestra líneas sobre los contenedores que crea; aquí no aparecen. Para limpiar, ejecuta esto en la carpeta del proyecto:

```bash
docker compose down --volumes
docker image rm stock-safe-api:1 stock-safe-keeper:1
```

## Decisiones

**Tres volúmenes, no uno.** Una copia en `data` se perdería junto con el original, por ejemplo con un `docker volume rm` equivocado. `trial` existe para que una prueba de la restauración nunca ponga en riesgo a la tienda.

**`ro` en lo que solo se lee.** Un error en la copia no puede dañar el inventario, y un error en la restauración no puede dañar la copia.

**Leer con el programa que usa la tienda.** `restore.py` ya cuenta los artículos. `inspect` va más allá: la API abre el archivo y encuentra las cantidades correctas.

**Rechazado: detener la API y copiar con tar.** Es correcto y simple, y bueno cuando una pausa es aceptable. La tienda quiere vender durante la copia, y SQLite tiene una función para eso. Copiar con `cp` el archivo de una base en uso sería el punto medio peligroso.

**El texto para la tienda.** "Copiamos el inventario cada noche después del cierre. Si algo sale mal, pierden como máximo los cambios de ese día. La copia sigue en la misma computadora, así que no sobrevive a un disco roto: llévenla a otro equipo cada semana."

## Extensiones

1. Dice `refused: this volume already has a stock`. Elimina solo el volumen de prueba con `docker volume rm stock-safe_trial` y ejecútalo otra vez. Compose crea uno vacío.
2. `docker cp` lee de un contenedor que se creó y nunca se inició:

```bash
docker create --name stock-copy --cap-drop ALL --mount type=volume,src=stock-safe_backups,dst=/backups,readonly stock-safe-keeper:1
docker cp stock-copy:/backups/stock.db stock.db
docker rm stock-copy
```

Borra `stock.db` al final y no le hagas commit.

3. La API debe detenerse primero, porque escribiría en el archivo durante la copia. Haz también una copia del inventario dañado, si alguien puede necesitarla. Después:

```bash
docker compose stop api
docker run --rm --cap-drop ALL --mount type=volume,src=stock-safe_trial,dst=/from,readonly --mount type=volume,src=stock-safe_data,dst=/data stock-safe-keeper:1 cp /from/stockyard.db /data/stockyard.db
docker compose up --detach --wait
curl http://127.0.0.1:8080/items
```

Pregunta qué se vendió después de la copia antes de hacer esto: esos cambios desaparecen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
