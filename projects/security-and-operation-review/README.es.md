# Security & Operation Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar un conjunto por riesgo y defender un plan de actualización, copias y límites

## Nivel

Senior. Reserva de 3 a 4 horas, y al menos una de ellas para la escritura.

## Prerrequisitos

[Revisión de seguridad de contenedores](../../modules/m07/security-review/README.es.md) y [Más allá de un equipo](../../modules/m08/beyond-one-machine/README.es.md). También usas [Actualizar imágenes fijadas](../../modules/m07/updating-images/README.es.md), [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md), [Logs útiles](../../modules/m08/useful-logs/README.es.md) y [Credenciales de la base de datos](../../modules/m06/database-credentials/README.es.md). La terminal está en la carpeta principal de la guía.

## Escenario

Una cooperativa ficticia de alimentos usa Stockyard 0.2.0 desde hace dos años, en una computadora de la tienda. Funciona, y nadie quiere tocarlo. Una nueva coordinación te pide una revisión antes de los meses de más movimiento. Lee este archivo y no lo inicies:

```yaml
# practice/m09/security-and-operation-review/start/compose.yaml
# Read this file. Do not start it.
name: stock-coop

services:
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: stockyard
      POSTGRES_DB: stockyard
      POSTGRES_PASSWORD: not-a-real-password-coop-7
    ports:
      - "5432:5432"
    volumes:
      - data:/var/lib/postgresql/data
    restart: always

  migrate:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    command: ["python", "-m", "app.migrate"]
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    depends_on:
      - db
    # The database was not always ready.
    restart: always

  api:
    build: ../../../../stockyard-postgresql
    image: stock-coop-api:1
    environment:
      DB_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    ports:
      - "${STOCKYARD_PORT:-8080}:8080"
    depends_on:
      - db
    restart: always

  backup:
    image: postgres:17-alpine
    # Root, because the folder refused the file.
    user: "0:0"
    command: ["sh", "-c", "while sleep 86400; do pg_dump postgresql://stockyard:not-a-real-password-coop-7@db/stockyard > /backup/last.sql; done"]
    volumes:
      - data:/backup
    depends_on:
      - db
    restart: always

volumes:
  data:

secrets:
  db_password:
    file: ../../../../stockyard-postgresql/secrets/db_password.txt
```

Esto es lo que descubriste hablando con las personas:

1. El programa de la caja se ejecuta en la misma computadora y es el único que llama a la API.
2. Los clientes usan el Wi-Fi de la tienda, que es la misma red que la de la computadora.
3. El puerto 5432 se abrió hace dos años, por una tarde, para que alguien usara un cliente gráfico.
4. La copia de seguridad se ejecuta cada noche. Nadie la ha restaurado nunca.
5. En noviembre, el log de la API llenó el disco, y la tienda se detuvo dos horas.
6. La computadora tiene 2 GB de memoria. En octubre, un informe en el mismo equipo la usó toda, y el sistema cerró la base de datos a la fuerza.
7. Las imágenes se descargaron hace 14 meses.
8. La tienda está cerrada de 20:00 a 7:00. Perder un día de cambios molesta. Perder más significa contar todo otra vez, lo que lleva dos días.

## Requisitos

La revisión, en un texto tuyo:

1. Lista los hallazgos en orden de riesgo. Cada uno dice quién puede alcanzarlo o qué lo provoca, qué pierde la cooperativa y la reparación. Usa los hechos.
2. Escribe un plan de 250 palabras como máximo para los próximos tres meses: actualizaciones, copia de seguridad con restauración probada y límites. Cada punto tiene una fecha o una frecuencia, y una persona que responde por él.
3. Di qué riesgos aceptas, y qué hecho te haría cambiar de opinión.

El `compose.yaml` reparado:

4. La red de la tienda no alcanza nada. Solo la API tiene un puerto, en `127.0.0.1`. La API está en `front` y `back`, y los otros servicios que necesitan la base de datos están solo en `back`, que es interna.
5. Ninguna contraseña está en el archivo. La base de datos se ejecuta con el usuario `70:70`, desde la imagen con el digest que usa esta guía.
6. Cada contenedor tiene las protecciones habituales, y un log de 3 archivos de 10 MB como máximo.
7. Memoria: 512 MB para `db`, 256 MB para `api` y `verify`, 128 MB para `migrate` y `backup`.
8. Orden por condiciones: `migrate` espera una base de datos sana y se ejecuta una vez, sin política de reinicio; `api` espera a que termine. `db` y `api` usan `unless-stopped`.
9. `backup` y una tarea nueva, `verify`, usan la carpeta `keeper`, con `scale: 0`. `backup` ejecuta `backup.sh` y escribe en el volumen `backups`. `verify` ejecuta `verify.sh`, lee ese volumen sin poder cambiarlo, necesita un `tmpfs` en `/tmp` y no tiene red ni contraseña.

## Cómo empezar

Escribe los hallazgos antes de editar el archivo. Para cada línea de `compose.yaml`, haz dos preguntas: ¿quién puede usar esto, y qué pasa en el peor día? Une líneas con hechos: un puerto solo es un detalle, y un puerto junto con el Wi-Fi de los clientes es un hallazgo.

Sigue la copia de seguridad con el dedo: ¿en qué volumen escribe, con qué usuario, y qué se pierde junto con ella? Después lee los dos scripts que recibes. Este prueba una copia:

```bash
# practice/m09/security-and-operation-review/start/keeper/verify.sh
# Restore the newest file in a temporary server, without a network, and count the items.
set -eu
file="$(ls -1 /backups/*.dump | sort | tail -n 1)"
initdb --pgdata /tmp/check --username stockyard --auth trust > /dev/null
pg_ctl --pgdata /tmp/check --options "-c listen_addresses='' -k /tmp" --log /tmp/log --wait start > /dev/null
createdb --host /tmp --username stockyard stockyard
pg_restore --host /tmp --username stockyard --dbname stockyard --exit-on-error "$file"
total="$(psql --host /tmp --username stockyard --tuples-only --no-align --command "SELECT count(*) FROM items")"
pg_ctl --pgdata /tmp/check --wait stop > /dev/null
echo "restored items: $total"
```

Cuando tu archivo esté listo, crea el archivo de la contraseña y pruébalo:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml up --build --detach --wait
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm backup
docker compose --file practice/m09/security-and-operation-review/start/compose.yaml run --rm verify
```

## Comprueba tu trabajo

```bash
python practice/check.py m09/security-and-operation-review
python practice/check.py m09/security-and-operation-review --run
```

El verificador lee solo el archivo Compose. Al principio encuentra 49 problemas, sin ningún orden de riesgo: ese orden es tu trabajo. Con `--run`, hace una copia de seguridad, borra todos los artículos, restaura la copia en el servidor temporal de `verify` y los cuenta.

No puede juzgar la revisión ni el plan, y no sabe que la copia se queda en la misma computadora. Pasar no demuestra que el conjunto sea seguro. Usa la rúbrica para los textos y, si puedes, da el plan a alguien que no programa. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Orden | El orden de las líneas, o todo es urgente | La exposición y los datos van antes que las barreras dentro del contenedor | Cada posición tiene un hecho, y nombras la cadena entre hallazgos |
| Copia de seguridad | "Hay una copia" | Otro volumen, y una restauración probada | Dice cuánto se pierde, cuánto tarda la vuelta y dónde está la segunda copia |
| Límites | Números sin razón | Vienen de los 2 GB y de los dos incidentes | Explicas por qué la base de datos recibe la mayor parte |
| Actualizaciones | "Actualizar todo" | Una frecuencia, una prueba y un camino de vuelta | Separa una versión menor de una versión principal de la base de datos |
| Honestidad | Dice que el sistema ahora es seguro | Los riesgos aceptados están escritos | Dice quién decide, y qué hecho reabre la decisión |

## Extensiones

1. La coordinación quiere ver el inventario en un teléfono, desde casa. Responde en un párrafo.
2. El disco de la computadora se rompe un miércoles a las 15:00. Escribe los pasos hasta que la tienda vuelva a funcionar, con el tiempo de cada uno. ¿Qué falta hoy?
3. La coordinación tiene dinero para una sola mejora más. ¿Cuál eliges, y por qué no las otras?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
