# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versión 0.1.0. Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías, con 100 registros en total. El número de registros de cada categoría es `targetEntries` en el manifiesto. Cada categoría es un archivo en `reference`, y cada registro tiene un título único y estos campos, en este orden: qué hace, sintaxis, ejemplo, nota y enlaces a la lección y a la documentación oficial. El código es el mismo en los tres idiomas. [`tests/test_reference.py`](../../../../tests/test_reference.py) demuestra este contrato.

## Stockyard

[Stockyard](../../../../stockyard/app/server.py) 0.1.0 escucha en el puerto 8080 y ofrece `GET /health`, `GET /items` y `POST /items`. Un `POST` con el mismo `sku` reemplaza la cantidad. Los elementos inválidos devuelven 422, las rutas desconocidas 404 y los cuerpos de más de 4096 bytes 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` y `STOCKYARD_DB` configuran el proceso. En Compose, `STOCKYARD_PORT` elige solo el puerto en el equipo local.

[Stockyard](../../../../stockyard-postgresql/app/main.py) 0.2.0 ofrece las mismas tres rutas con FastAPI y PostgreSQL, y es un proyecto propio en `stockyard-postgresql`. Un artículo inválido devuelve 422, y 503 significa que la base de datos no responde. `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` y `DB_PASSWORD_FILE` configuran la conexión. El servicio `migrate` aplica cada archivo de `migrations` una vez, y `python stockyard-postgresql/start.py` inicia todo. Los próximos sprints amplían este contrato por versión.

## Práctica

Cada ejercicio es una carpeta `practice/mNN/slug-de-la-lección` con `start`, `answer` y `exercise.json`: el tipo de archivo (`dockerfile`, `compose` o `lines`, para archivos como `.dockerignore`), los problemas esperados en el inicio y los defectos plantados, cada uno con los problemas exactos que debe causar. [`practice/check.py`](../../../../practice/check.py) comprueba el archivo del estudiante, y [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) demuestra el verificador en CI. Los campos opcionales dicen qué líneas son obligatorias, prohibidas u ordenadas, si el build usa la carpeta del ejercicio y qué salida, `tmpfs` o variables se esperan. Para Compose, otros campos describen varios servicios: `services`, `volumes`, `published`, `mounts`, `networks`, `internal`, `depends`, `healthchecks`, `secrets` y `noVariables`. `files` lista los archivos que se combinan, `password` crea la contraseña local, y `probes` son comandos ejecutados dentro de un servicio, con la salida exacta. `settings` compara cualquier configuración de un servicio, como `restart` o `logging.options.max-size`. En un Dockerfile con varias etapas, `anywhere` dice qué es obligatorio, prohibido u ordenado en todo el archivo, y `buildSecret` entrega un secreto al build y comprueba que no está en el historial de la imagen. `also` comprueba un segundo archivo, como `.dockerignore`, `config` compara cualquier clave del proyecto resuelto, `variants` describe otros entornos de los mismos archivos, y `steps` son comandos de Compose ejecutados en orden, como un backup y una restauración. Un defecto puede indicar otro `file`. Con `--answer`, el verificador lee la respuesta publicada.

## Proyectos y evaluaciones

Cada proyecto es una carpeta de `projects` con su enunciado, su `solution` y un ejercicio en `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) comprueba las secciones y que el código de la página sea igual a los archivos.

Los archivos de [`assessments`](../../../../assessments/quizzes.json) son la fuente de `quizzes`, `challenges` e `interviews`. Nadie edita esas páginas a mano: `python -m scripts.assessments --write` las crea, el CI rechaza una página diferente, y `--run` demuestra los quizzes que tienen una comprobación. Cada registro tiene un ID que no cambia, una seniority, una dificultad y al menos una lección.

## Learning Hub

Un sitio usa un único commit aprobado, con un lock que guarda él mismo. El [contrato](../../../../integration/contract.json) lista los archivos de datos y las rutas congeladas, la [página de entrega](../../../learning-hub/handoff.es.md) tiene las reglas, y el [consumidor de referencia](../../../../scripts/consumer.py) las aplica. La CI comprueba que rechaza cada caso inválido.
