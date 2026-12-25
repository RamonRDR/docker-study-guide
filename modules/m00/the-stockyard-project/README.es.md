# El proyecto Stockyard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Localizar la API, el Dockerfile y el archivo Compose de Stockyard y decir qué hace cada uno

## Prerrequisitos

[Tu primer contenedor](../first-container/README.es.md), Python 3.12 en el equipo para el verificador, y una copia de este repositorio hecha con `git clone` o descargada de GitHub como archivo ZIP. Abre la terminal en la carpeta principal del repositorio.

## Conceptos

Stockyard es el proyecto de toda la guía: una API de inventario pequeña y ficticia. Tres archivos importan ahora, todos en la carpeta `stockyard`:

- `app/server.py` es la **API**, el programa. Responde a `GET /health`, `GET /items` y `POST /items`, y guarda los artículos en un archivo SQLite.
- `Dockerfile` es la **receta de la imagen**: qué entra en el paquete y cómo se inicia el programa.
- `compose.yaml` describe **cómo ejecutarlo**: qué puerto abrir, dónde guardar los datos y qué permisos quitar.

## Ejemplos

Lee el [Dockerfile](../../../stockyard/Dockerfile) de arriba abajo. Estas son sus líneas principales:

| Línea | Qué hace |
|---|---|
| `FROM python:3.12-slim@sha256:…` | Parte de una imagen que ya tiene Python |
| `COPY app ./app` | Pone el código de la API en la imagen |
| `USER 10001:10001` | Ejecuta el programa con un usuario normal, no como root |
| `CMD ["python", "-m", "app.server"]` | Dice qué proceso se inicia |

Ahora lee [compose.yaml](../../../stockyard/compose.yaml). `build: .` apunta al Dockerfile de la misma carpeta, `ports` conecta un puerto del equipo con un puerto del contenedor, y `volumes` guarda la carpeta `/data` fuera del contenedor. Escribirás archivos así en M02 y M05. Por ahora, basta con encontrar qué decide cada uno.

## Resultados esperados

Puedes responder a partir de los archivos, sin ejecutar nada: la API escucha en el puerto 8080 dentro del contenedor, el usuario es el 10001, y los datos están en la carpeta `/data`, en el volumen llamado `data`.

## Errores comunes

Buscar el puerto solo en el código: Compose decide qué puerto del equipo se usa. Cambiar `server.py` y esperar que cambie un contenedor que ya existe: la imagen tiene una copia, así que hay que construirla otra vez. Pensar que `compose.yaml` sustituye al Dockerfile: uno ejecuta, el otro construye.

## Seguridad

Edita solo los archivos de la carpeta `start` de cada ejercicio y deja los de `stockyard` como están. Sin `--run`, el verificador solo lee tu archivo. Con `--run`, también construye una imagen, inicia un contenedor sin red y elimina los dos. Pasar el verificador no demuestra que una imagen sea segura.

## Actividad guiada

Alguien borró dos líneas de una copia del Dockerfile, `practice/m00/the-stockyard-project/start/Dockerfile`. Ejecuta el verificador y lee los dos problemas:

```bash
python practice/check.py m00/the-stockyard-project
```

```text
Checking practice/m00/the-stockyard-project/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY app ./app
Result: 2 problem(s).
```

Di qué hace cada línea que falta, pon las dos en el lugar correcto y ejecuta el verificador otra vez. Con Docker en ejecución, agrega `--run` para construir la imagen y probarla. Compara con la [respuesta](../answers/README.es.md#el-proyecto-stockyard).

## Resumen

La API es el programa, el Dockerfile dice cómo empaquetarlo, y el archivo Compose dice cómo ejecutarlo. Para responder a una pregunta sobre un proyecto en contenedores, pregunta primero cuál de los tres decide.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primer contenedor](../first-container/README.es.md) · [Siguiente: Ejecutar Stockyard](../running-stockyard/README.es.md)
