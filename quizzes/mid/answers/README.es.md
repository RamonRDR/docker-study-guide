# Quiz Mid-level: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** b) Ninguno, porque ninguna instrucción copia el archivo que cambió

La caché mira los archivos que toma cada `COPY`, no el contexto completo. `tests` está en el contexto, pero ninguna instrucción la copia, así que se reutilizan todos los pasos. Con `COPY . .`, el mismo cambio repetiría ese paso y todos los siguientes. El digest de `FROM` también sigue igual, así que la base no cambia.

**Lección:** [Usar la caché del build](../../../modules/m02/layer-cache/README.es.md), [Contexto de build y .dockerignore](../../../modules/m02/build-context/README.es.md)

## Pregunta 2

**Respuesta:** `picking list`

En la forma shell, Docker ejecuta `/bin/sh -c "echo picking list"`. La palabra `urgent` reemplaza el `CMD`, pero va al shell, que no la pasa a `echo`. Por eso no aparecen ni `for today` ni `urgent`. Con `ENTRYPOINT ["echo", "picking", "list"]`, la salida sería `picking list urgent`.

**Lección:** [CMD y ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.es.md)

## Pregunta 3

**Respuesta:** c) Solo el usuario 1000 puede leer el archivo, y el proceso es el usuario 10001

El modo `-rw-------` deja que solo el dueño, el número 1000, lea el archivo. El proceso tiene el número 10001, y el kernel compara números, también en un bind mount. Un montaje de solo lectura prohíbe escribir, no leer. El usuario 1000 no necesita una cuenta en la imagen. Y las capabilities retiradas no importan aquí: un usuario normal no tiene ninguna en vigor, con o sin `--cap-drop ALL`.

**Lección:** [Usuarios y permisos de archivos](../../../modules/m03/file-permissions/README.es.md), [Bind mounts para desarrollo](../../../modules/m03/bind-mounts/README.es.md)

## Pregunta 4

**Respuesta:** a) La dirección en `shop`, a `http://orders:5000`

El puerto 9000 pertenece al equipo. Entre servicios, la llamada va directo al contenedor, que escucha en 5000. "Connection refused" también muestra que el nombre se encontró, así que la red está bien. Dentro de `shop`, `127.0.0.1` es el propio `shop`. Publicar en todas las direcciones expondría el servicio y no cambiaría esta llamada.

**Lección:** [Varios servicios](../../../modules/m05/services-and-networks/README.es.md), [Diagnosticar una conexión](../../../modules/m04/network-diagnosis/README.es.md)

## Pregunta 5

**Respuesta:** Verdadero

`depends_on` actúa cuando Compose inicia los servicios. Después, nadie pausa ni reinicia `api` porque `db` falló. El programa necesita un límite de tiempo para la conexión, una respuesta clara para sus clientes y un nuevo intento más tarde.

**Lección:** [Orden de inicio y disponibilidad](../../../modules/m05/startup-order/README.es.md), [Conectar la API con la base de datos](../../../modules/m06/connecting-api-and-database/README.es.md)

## Pregunta 6

**Respuesta:** `ready none`

Cada `FROM` empieza de cero. La etapa final recibe solo lo que trae `COPY --from=build`, que es el archivo con `ready`. El `ENV` de la primera etapa se queda allí, así que el programa no encuentra `PRICE_LIST` y muestra `none`. Una variable que el programa necesita debe escribirse en la última etapa.

**Lección:** [Builds en varias etapas](../../../modules/m07/multi-stage-builds/README.es.md)

## Pregunta 7

**Respuesta:** d) Se inició de nuevo el mismo contenedor; hace falta `docker compose up --detach`

`docker compose restart` detiene e inicia el contenedor que ya existe, con la configuración que recibió al crearse. `docker compose up --detach` compara el contenedor con el archivo y crea uno nuevo. No hace falta construir, porque la imagen no cambió. El límite es una configuración del contenedor y aparece allí aunque el programa use poca memoria.

**Lección:** [Reconstruir durante el desarrollo](../../../modules/m05/rebuild-and-watch/README.es.md), [Límites de memoria y CPU](../../../modules/m08/resource-limits/README.es.md)

## Pregunta 8

**Respuesta:** a) La variable solo tiene efecto cuando la carpeta de datos está vacía

La imagen solo lee `POSTGRES_DB` cuando prepara una carpeta de datos vacía. El volumen ya tiene archivos, así que la variable se ignora sin aviso, y `depot` sigue allí con sus datos. El contenedor nuevo sí recibió la variable. Crea la base de datos con SQL o conserva el nombre anterior. Borrar el volumen también borraría un mes de datos.

**Lección:** [PostgreSQL en un contenedor](../../../modules/m06/postgresql-container/README.es.md)

## Pregunta 9

**Respuesta:** c) Aplica el archivo completo, porque el fallo no dejó nada atrás

El fallo deshizo la transacción completa: la columna y la anotación del archivo desaparecieron juntas. Así, el archivo corregido es nuevo para `migrate` y se ejecuta desde su primera sentencia. La regla de no editar una migración vale para los archivos que ya se aplicaron. La opción `--build` importa, porque los archivos SQL viajan dentro de la imagen.

**Lección:** [Migraciones y datos iniciales](../../../modules/m06/migrations-and-seed-data/README.es.md)

## Pregunta 10

**Respuesta:** b) El valor de `{{.Image}}` en el `docker inspect` de cada contenedor

`{{.Image}}` da la identidad de la imagen con la que se creó cada contenedor, calculada a partir de su contenido. La etiqueta en `docker ps` es solo un nombre y puede apuntar a otro contenido en cada servidor. `docker image ls` muestra adónde apunta la etiqueta ahora: si cambió después de crear el contenedor, este sigue usando la imagen anterior. Las fechas y los tamaños no identifican el contenido.

**Lección:** [Etiquetas y digests](../../../modules/m01/tags-and-digests/README.es.md), [Mirar por dentro](../../../modules/m01/exec-and-inspect/README.es.md)

## Pregunta 11

**Respuesta:** d) El programa llegó a su límite de CPU, así que espera su turno

Con `cpus: 0.25`, el contenedor recibe un cuarto de segundo de procesador por cada segundo, así que un trabajo que necesita 10 segundos de procesador tarda unas cuatro veces más. Espera; nadie lo termina. El 25% es el propio límite, no una señal de que el programa esté inactivo. La falta de memoria mostraría otro límite y, al final, el código 137.

**Lección:** [Límites de memoria y CPU](../../../modules/m08/resource-limits/README.es.md)

## Pregunta 12

**Respuesta:** Falso

Una comprobación de salud demuestra solo lo que pregunta su comando. `pg_isready` pregunta si el servidor acepta conexiones, y un servidor vacío las acepta. Las tablas vienen de la migración, así que la API espera a ese servicio con `service_completed_successfully`, y no solo a `db`.

**Lección:** [Migraciones y datos iniciales](../../../modules/m06/migrations-and-seed-data/README.es.md), [Comprobaciones de salud](../../../modules/m02/healthcheck/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
