# Secretos durante el build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar un secreto de build y demostrar que no está en ninguna capa ni en el historial

## Prerrequisitos

[Reducir privilegios](../dropping-privileges/README.es.md), Python 3.12 en el equipo y la terminal en la carpeta principal del repositorio.

## Conceptos

A veces un build necesita un token, por ejemplo para descargar de un servidor privado de paquetes. El programa en ejecución no lo necesita. El problema es que un build recuerda casi todo:

| Cómo entra el token | Dónde se queda |
|---|---|
| `ARG` y `--build-arg` | En el historial de la imagen |
| `COPY` y un `rm` después | En la capa del `COPY` |
| `RUN --mount=type=secret` | En ninguna parte, si el comando no lo escribe |

Un [secreto de build](https://docs.docker.com/build/building/secrets/) es un archivo prestado a un `RUN`. El comando lo lee en `/run/secrets/` más su `id`, y el archivo no se guarda con la capa. Tú dices de dónde viene con `--secret id=…,src=…`. Es distinto del secreto de Compose de M06, que un contenedor recibe cuando se ejecuta.

## Ejemplos

`fetch_prices.py` hace el papel de una descarga privada: se niega a trabajar sin un token y nunca usa la red. En el ejemplo, el token es un `ARG`. El token es ficticio:

```bash
docker build --build-arg FEED_TOKEN=not-a-real-token-shelf-42 --tag feed-arg:1 practice/m07/build-secrets/example
docker history --no-trunc --format "{{.CreatedBy}}" feed-arg:1
```

El historial cubre solo las instrucciones. Para buscar en todo, guarda la imagen como archivo y entrégaselo a [search.py](../../../practice/m07/build-secrets/search.py), un programa corto de esta lección que abre la configuración y cada capa:

```bash
docker image save --output practice/m07/build-secrets/feed-arg.tar feed-arg:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-arg.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-arg.tar
```

## Resultados esperados

Dos líneas del historial y el resultado de la búsqueda:

```text
RUN |1 FEED_TOKEN=not-a-real-token-shelf-42 /bin/sh -c python fetch_prices.py # buildkit
ARG FEED_TOKEN=not-a-real-token-shelf-42
found in a settings file
places with the text: 1
```

El historial forma parte del archivo de configuración de la imagen. Todos los que reciben la imagen reciben el token.

## Errores comunes

Usar un secreto y escribirlo en un archivo, como en `cat /run/secrets/feed_token > config.txt`: la copia entra en la capa. Imprimirlo: aparece en el log del build. Olvidar `--secret` en el build: el archivo no existe, y el comando debe fallar con un error claro. Cambiar el valor y esperar una nueva ejecución: el [valor no participa en la caché](https://docs.docker.com/build/cache/invalidation/), así que se reutiliza el paso anterior.

## Seguridad

El archivo `feed_token.txt` está en este repositorio solo porque es ficticio. Un token real queda fuera de Git y fuera del contexto de build, con `.gitignore` y `.dockerignore`. Si un token real entró en una imagen que otra persona recibió, primero reemplaza el token y después repara el Dockerfile. Un comando con `--build-arg` o un token escrito en la terminal también queda en el historial del shell.

## Actividad guiada

Una persona del equipo quitó el `ARG` y dice que `practice/m07/build-secrets/start/Dockerfile` está limpio: "el archivo se borra, y el historial no muestra el token". Predice cuál de las dos afirmaciones es verdadera y qué encuentra la búsqueda. Después compruébalo:

```bash
docker build --tag feed-copy:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-copy:1 ls /srv
docker history --no-trunc --format "{{.CreatedBy}}" feed-copy:1
docker image save --output practice/m07/build-secrets/feed-copy.tar feed-copy:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-copy.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-copy.tar
python practice/check.py m07/build-secrets
```

El verificador dice:

```text
Checking practice/m07/build-secrets/start/Dockerfile
problem: missing instruction: RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
problem: remove this instruction: COPY feed_token.txt ./
problem: remove this instruction: RUN python fetch_prices.py feed_token.txt && rm feed_token.txt
Result: 3 problem(s).
```

Repara el Dockerfile, haz el build como `feed-secret:1` con la opción `--secret` y demuestra con la búsqueda que el token no está ahí. Compara con la [respuesta](../answers/README.es.md#secretos-durante-el-build).

## Resumen

`ARG` deja un token en el historial, y `COPY` lo deja en una capa, incluso después de `rm`. Un secreto montado lo presta a un comando. Un historial limpio no basta como prueba, así que busca también en las capas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reducir privilegios](../dropping-privileges/README.es.md) · [Siguiente: Actualizar imágenes fijadas](../updating-images/README.es.md)
