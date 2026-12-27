# Una imagen para FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir una imagen de FastAPI sin root a partir del lock con hashes

## Prerrequisitos

[PostgreSQL en un contenedor](../postgresql-container/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

La versión 0.1.0 usaba solo la biblioteca estándar. La versión 0.2.0 usa tres paquetes: FastAPI, el framework; Uvicorn, el servidor que recibe las peticiones HTTP y llama a la aplicación; y psycopg, que habla con PostgreSQL. Esto cambia cuatro puntos de la imagen:

- **Dos listas de paquetes.** `requirements.in` tiene los tres que las personas eligieron. `requirements.txt` es el lock que una herramienta generó a partir de él: todos los paquetes, con versión y hashes. Las personas editan el primero, y la imagen instala el segundo.
- **Ningún compilador.** `psycopg[binary]` trae un cliente de PostgreSQL ya compilado, así que la base `slim` basta.
- **El comando es el servidor.** `uvicorn app.main:app` significa el objeto `app` en el archivo `app/main.py`. Por defecto, Uvicorn [escucha en 127.0.0.1](https://github.com/encode/uvicorn/blob/master/docs/settings.md), así que el comando necesita `--host 0.0.0.0`.
- **Los archivos SQL también van.** La misma imagen inicia la API y prepara la base, así que lleva la carpeta `migrations`.

## Ejemplos

Lee el [Dockerfile](../../../stockyard-postgresql/Dockerfile) y construye la imagen. Después pregúntale por su usuario, sus archivos, sus herramientas y sus paquetes:

```bash
docker build --tag fastapi-demo:1 stockyard-postgresql
docker run --rm --cap-drop ALL fastapi-demo:1 id
docker run --rm --cap-drop ALL fastapi-demo:1 ls
docker run --rm --cap-drop ALL fastapi-demo:1 python -c "import shutil; print(shutil.which('gcc'), shutil.which('curl'))"
docker run --rm --cap-drop ALL fastapi-demo:1 pip list --no-cache-dir
```

## Resultados esperados

Un usuario normal, solo los archivos necesarios, y ningún compilador ni `curl`. Por eso la comprobación de salud usa Python:

```text
uid=10001 gid=10001 groups=10001
app
migrations
requirements.txt
None None
```

`pip list` muestra muchos más paquetes que los tres de `requirements.in`. Los demás son sus dependencias, y solo el lock fija sus versiones.

## Errores comunes

Editar `requirements.txt` a mano: los hashes dejan de coincidir; cambia `requirements.in` y genera el lock de nuevo. Usar `--reload` en el comando de la imagen: vigila los archivos para reiniciar el servidor y sirve solo para desarrollo. "Could not import module": el nombre antes de los dos puntos no es la ruta del archivo, o la carpeta no se copió.

## Seguridad

El código y los paquetes pertenecen a root, y la API se ejecuta como el usuario 10001, así que un fallo en la API no puede cambiarlos. Los hashes prueban que un paquete es el del lock, no que esté libre de vulnerabilidades: un lock también necesita actualizaciones.

## Actividad guiada

El Dockerfile en `practice/m06/fastapi-image/start` tiene tres errores. Léelo primero e intenta encontrarlos. Después predice si este build termina, y ejecútalo con el verificador:

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/start/Dockerfile stockyard-postgresql
python practice/check.py m06/fastapi-image
```

```text
Checking practice/m06/fastapi-image/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: missing instruction: COPY migrations ./migrations
problem: missing instruction: CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
problem: remove this instruction: COPY requirements.in ./
problem: remove this instruction: RUN pip install --no-cache-dir --requirement requirements.in
Result: 6 problem(s).
```

Corrige el archivo y ejecuta el verificador con `--run`. ¿Qué archivo del proyecto detuvo el primer build? ¿Cuáles de los tres errores no mostraría nunca un build? Compara con la [respuesta](../answers/README.es.md#una-imagen-para-fastapi).

## Resumen

La imagen de un proyecto FastAPI instala el lock antes del código, ejecuta Uvicorn en `0.0.0.0` con un usuario normal y lleva los archivos SQL. Las personas editan `requirements.in`, y la imagen nunca lo usa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: PostgreSQL en un contenedor](../postgresql-container/README.es.md) · [Siguiente: Conectar la API con la base de datos](../connecting-api-and-database/README.es.md)
