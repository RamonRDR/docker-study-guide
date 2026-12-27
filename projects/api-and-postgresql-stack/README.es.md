# API & PostgreSQL Stack

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproducir una API con su base de datos desde un clon limpio con Compose

## Nivel

Mid-level. Reserva de 2 a 3 horas.

## Prerrequisitos

[Un entorno reproducible](../../modules/m06/reproducible-environment/README.es.md). También usas las otras lecciones de M06, [Orden de inicio y disponibilidad](../../modules/m05/startup-order/README.es.md), [Límites de memoria y CPU](../../modules/m08/resource-limits/README.es.md) y [Políticas de reinicio](../../modules/m08/restart-policies/README.es.md). La terminal está en la carpeta principal de la guía, y el puerto 8080 está libre.

## Escenario

Una cadena ficticia de tiendas de pintura abre una sucursal y quiere su propio Stockyard 0.2.0. El código está listo, en `stockyard-postgresql`. La sucursal tiene sus propias reglas para nombres, límites y parada, así que el archivo Compose del proyecto no sirve. Una persona recién contratada debe poder clonar el repositorio y tener la API con su base de datos en un comando.

Tú escribes el archivo Compose. No cambias el código, el Dockerfile ni las migraciones.

## Requisitos

1. Tres servicios: `db`, `migrate` y `api`. Todos tienen un sistema de archivos de solo lectura, ninguna capability y ningún privilegio nuevo.
2. La base de datos se llama `branch_stock` y su usuario es `branch_app`. La migración y la API usan esos nombres.
3. La contraseña viene solo del archivo `stockyard-postgresql/secrets/db_password.txt`. Dentro de los contenedores, el secreto se llama `branch_password`.
4. Dos redes: `storage`, que es interna, para los tres servicios, y `counter`, solo para la API.
5. Solo la API publica un puerto: 8080, en `127.0.0.1`, con `STOCKYARD_PORT` para elegir el puerto del equipo.
6. Los datos están en el volumen `pgdata` y sobreviven al reemplazo del contenedor de la base de datos.
7. La migración espera hasta que la base de datos esté lista. La API espera a la base de datos y al final de la migración.
8. La base de datos puede usar 256 MB y tiene 30 segundos para detenerse. La API puede usar 128 MB. Los dos vuelven después de un fallo y cuando el equipo se inicia de nuevo, a menos que alguien los haya detenido.

## Cómo empezar

Esto es todo lo que recibes:

```yaml
# practice/m09/api-and-postgresql-stack/start/compose.yaml
name: branch-stock

# TODO: the settings that every service needs.

services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"

  migrate:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]

  api:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
```

Lee primero `app/database.py` y haz una lista de las variables que lee, con sus valores por defecto. Un valor por defecto que olvidas cambiar no da ningún aviso, y es el error más probable en este proyecto.

Escribe un servicio a la vez e inicia solo ese: `db` hasta que esté sano, después `migrate`, después `api`. El archivo de la contraseña debe existir antes. Esta línea reutiliza la función de `start.py` y nunca reemplaza un archivo que existe:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml config --quiet
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml up --build --detach --wait db
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml ps --all
```

Si cambias `POSTGRES_DB` o `POSTGRES_USER` después del primer inicio, el volumen conserva los nombres viejos. Mientras los datos sean solo tuyos, empieza otra vez con `down --volumes`.

## Comprueba tu trabajo

```bash
python practice/check.py m09/api-and-postgresql-stack
python practice/check.py m09/api-and-postgresql-stack --run
```

El archivo casi vacío tiene 34 problemas. Léelos como una lista de trabajo: desaparecen en grupos, por ejemplo tres a la vez con un bloque compartido. Con `--run`, el verificador inicia el proyecto con un nombre propio, guarda un artículo, reemplaza el contenedor de la base de datos, lee el artículo y cuenta las migraciones.

El verificador ve que `db` tiene una comprobación de salud, pero no si pregunta lo correcto. Tampoco parte de un clon limpio de verdad: tu equipo puede tener una imagen o un volumen viejo. Haz esa prueba por tu cuenta, en otra carpeta con un clon nuevo. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Nombres y contraseña | Queda un nombre por defecto, o la contraseña está en el archivo | Todos los valores coinciden, y la contraseña está solo en su archivo | Los valores comunes a dos servicios están escritos una vez |
| Orden | Funciona en el segundo intento | Funciona en el primero, con condiciones | Explicas qué evita cada condición |
| Exposición | La base de datos está en `counter` o tiene un puerto | Solo se llega a la API | Intentaste llegar a la base de datos desde el equipo y muestras el resultado |
| Clon limpio | Funciona en tu equipo | Funciona en un clon nuevo, con los pasos escritos | Cada error de un paso que falta dice qué hacer |

## Extensiones

1. Borra el archivo de la contraseña e inicia el proyecto. ¿Qué mensaje ve una persona recién contratada, y qué pondrías en su lugar?
2. `branch_app` crea las tablas y también atiende las solicitudes. ¿Qué podría hacer un fallo de la API con ese usuario? Describe un diseño con dos usuarios.
3. La sucursal quiere PostgreSQL 18 el próximo año. ¿Por qué no basta con cambiar la imagen?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
