# De SQLite a PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cuándo compensa el coste de un servicio de base de datos separado

## Prerrequisitos

[Validar un archivo Compose](../../m05/validating-compose/README.es.md), con la imagen `practice-python:3.12` disponible y la terminal en la carpeta principal del repositorio.

## Conceptos

Stockyard 0.1.0 guarda el inventario en SQLite. SQLite no es un servicio: es una biblioteca que trabaja dentro del programa y escribe en un archivo. No hay nada que iniciar, ni contraseña, ni red. Para un programa en un equipo, eso es una ventaja.

Los límites aparecen cuando el proyecto crece. Solo una conexión puede escribir a la vez, y todos los programas deben llegar al mismo archivo, lo que funciona mal [a través de una red](https://www.sqlite.org/whentouse.html). PostgreSQL es un servidor: programas en cualquier equipo le envían peticiones, y él coordina varios escritores a la vez.

El servidor tiene un precio. Esto es lo que cambia en Stockyard 0.2.0, en la carpeta `stockyard-postgresql`:

| Pregunta | SQLite | PostgreSQL |
|---|---|---|
| ¿Qué se ejecuta? | Solo la API | La API y un contenedor más |
| ¿Cómo se llega a los datos? | Una ruta en el volumen de la API | Un nombre, un puerto, un usuario y una contraseña |
| ¿Qué puede fallar? | El disco | También la red, la contraseña y el orden de inicio |
| ¿Quién crea las tablas? | La API, cuando se conecta | Un paso separado, antes de la API |

## Ejemplos

Mira el límite de un escritor. El primer contenedor guarda un artículo y tarda 20 segundos en confirmarlo. Ejecuta el segundo comando antes de que termine ese tiempo. Cuenta los artículos y después intenta escribir, con 1 segundo de paciencia:

```bash
docker volume create sqlite-stock
docker run --detach --name sqlite-writer --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3, time; c = sqlite3.connect('/tmp/stock.db'); c.execute('CREATE TABLE IF NOT EXISTS items (sku, quantity)'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); time.sleep(20); c.commit()"
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=1); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

## Resultados esperados

La lectura funciona y muestra solo datos confirmados. La escritura, no. La primera y la última línea son:

```text
(0,)
sqlite3.OperationalError: database is locked
```

## Errores comunes

Cambiar a PostgreSQL porque es "más profesional": sin un problema que resolver, solo te quedas con el precio. Esperar que haga rápida una consulta lenta. Poner un archivo SQLite en un volumen compartido por muchos contenedores de la API, para crecer sin cambiar de base de datos.

## Seguridad

SQLite no tiene usuarios: quien lee el archivo lo lee todo. PostgreSQL pide una contraseña, pero también escucha en la red, así que hay una cosa más que proteger. Las próximas lecciones hacen ambas cosas: ningún puerto abierto y una contraseña en un archivo.

## Actividad guiada

`docker wait` asegura que el escritor terminó. Inícialo de nuevo y, enseguida, intenta escribir con 30 segundos de paciencia. Antes de ejecutarlo, predice: ¿cuánto tarda el segundo comando, qué número muestra, y guarda el artículo?

```bash
docker wait sqlite-writer
docker start sqlite-writer
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=30); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

Después, elige SQLite o PostgreSQL para cada caso, y di el motivo y el precio:

1. Un programa para el mostrador de una tienda, con un usuario.
2. Tres copias de la API, en dos equipos, que reciben pedidos todo el día.
3. Un catálogo en un equipo, con miles de lecturas y una actualización por noche.

Compara con la [respuesta](../answers/README.es.md#de-sqlite-a-postgresql), que también hace la limpieza.

## Resumen

SQLite es un archivo usado por un programa, y basta para muchos proyectos. Un servidor de base de datos compensa el coste cuando varios programas o equipos escriben en los mismos datos. El precio es un servicio más que iniciar, proteger, esperar y respaldar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: PostgreSQL en un contenedor](../postgresql-container/README.es.md)
