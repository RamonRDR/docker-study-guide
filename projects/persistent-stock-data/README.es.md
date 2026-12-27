# Persistent Stock Data

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conservar, copiar y restaurar los datos del inventario mientras se reemplazan los contenedores

## Nivel

Junior. Reserva de 2 a 3 horas.

## Prerrequisitos

[Copia y restauración de volúmenes](../../modules/m03/backup-and-restore/README.es.md). También usas [Volúmenes con nombre](../../modules/m03/named-volumes/README.es.md), [Variables de entorno](../../modules/m03/environment-variables/README.es.md), [Contenedores de solo lectura y tmpfs](../../modules/m03/tmpfs-and-read-only/README.es.md) y [Tu primer archivo Compose](../../modules/m05/first-compose-file/README.es.md). La terminal está en la carpeta principal de la guía, y el puerto 8080 está libre.

## Escenario

Una ferretería ficticia cuenta sus tornillos con Stockyard 0.1.0. Dos veces este mes el inventario amaneció vacío, siempre después de que alguien actualizó el contenedor. La tienda también pidió una copia de seguridad, y alguien del equipo escribió dos tareas para eso, `backup` y `restore`. Nunca se probaron.

La tienda no quiere dejar de vender para hacer una copia. En M03 detuviste el programa y juntaste los archivos con tar. Aquí, `backup.py` usa la función de copia de SQLite, que hace una copia correcta mientras la API trabaja:

```python
# practice/m09/persistent-stock-data/start/keeper/backup.py
"""Copy the stock to /backups while the API works, and check the copy."""
import os
import sqlite3
from contextlib import closing

SOURCE = "/data/stockyard.db"
TARGET = "/backups/stock.db"

# mode=ro does not create an empty database when the volume is the wrong one.
with closing(sqlite3.connect("file:%s?mode=ro" % SOURCE, uri=True)) as source, \
        closing(sqlite3.connect(TARGET + ".part")) as target:
    source.backup(target)
    state = target.execute("PRAGMA integrity_check").fetchone()[0]
    total = target.execute("SELECT COUNT(*) FROM items").fetchone()[0]
if state != "ok":
    raise SystemExit("the copy is damaged: " + state)
# The previous backup is replaced only by a complete one.
os.replace(TARGET + ".part", TARGET)
print("saved %d items" % total)
```

Los programas de `keeper` son correctos. Los defectos están en `compose.yaml`.

## Requisitos

1. La API guarda los datos en `/data/stockyard.db`, en el volumen `data`. El inventario sobrevive al reemplazo del contenedor.
2. `backup` lee `data` y no puede cambiarlo. Escribe la copia en otro volumen, `backups`, montado en `/backups`.
3. `restore` lee `backups` y no puede cambiarlo. Escribe en un tercer volumen, `trial`, montado en `/data`. Nunca toca el volumen de la API.
4. Una tarea nueva, `inspect`, usa la imagen de la API para mostrar el inventario del volumen `trial`.
5. En cada servicio, escribe primero el volumen que lee y después el que escribe.
6. Las tres tareas tienen `scale: 0`, ninguna red y las mismas protecciones que la API.
7. Muestras la historia completa: guardar dos artículos, hacer una copia, dañar el inventario, reemplazar el contenedor, restaurar y leer los dos volúmenes.

## Cómo empezar

`scale: 0` es nuevo: el servicio está en el archivo, pero `up` no crea ningún contenedor para él. `docker compose run --rm backup` lo inicia una vez.

Ve a la carpeta, inicia el proyecto como está, guarda un artículo y repite lo que hace la tienda. En Bash:

```bash
cd practice/m09/persistent-stock-data/start
docker compose up --build --detach --wait
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
docker compose run --rm backup
docker compose up --detach --wait --force-recreate
curl http://127.0.0.1:8080/items
```

En PowerShell, solo cambia el `curl` con datos:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
```

El inventario desaparece, y la copia falla con un error. Los dos tienen la misma causa. ¿Qué archivo escribe la API, y dónde está esa ruta? Dibuja los servicios y los volúmenes, con una flecha para cada lectura y cada escritura, antes de editar. Después elimina el proyecto con `docker compose down --volumes` y corrige el archivo.

## Comprueba tu trabajo

Desde la carpeta principal de la guía:

```bash
python practice/check.py m09/persistent-stock-data
python practice/check.py m09/persistent-stock-data --run
```

Al principio hay 13 problemas. Un mensaje como `backup: volumes.0.read_only is not True` habla del primer volumen de la lista de `backup`, porque la cuenta empieza en 0. Con `--run`, el verificador cuenta la historia del requisito 7 en un proyecto propio y compara los números de los dos volúmenes.

El verificador no puede ver con qué frecuencia la tienda hace una copia, si la copia sale del equipo ni si alguien sabe usarla. Escribe tres líneas sobre esto para la tienda. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Causa de la pérdida | "El volumen no funcionó" | La ruta de la base estaba fuera del volumen | Muestras dónde estaba el archivo antes y después |
| Acceso de cada tarea | Cada tarea puede escribir en todo | Cada una escribe solo su resultado | Explicas qué error evita cada `ro` |
| Prueba de la restauración | El comando terminó bien | Leíste los artículos restaurados | Los comparas con el original dañado, que no cambió |
| Texto para la tienda | Dice que los datos están seguros | Dice cuándo copiar y cómo restaurar | Dice qué se pierde entre dos copias, y a qué no sobrevive el volumen |

## Extensiones

1. Ejecuta `restore` por segunda vez. ¿Qué dice, y cómo repites la prueba sin riesgo para `data`?
2. Lleva la copia fuera de la engine, a un archivo de tu equipo, sin un bind mount.
3. El inventario de `trial` está bien y el de `data` está dañado. Escribe los pasos que ponen el bueno en el lugar del malo. ¿Qué debe detenerse primero?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
