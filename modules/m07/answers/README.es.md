# M07: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Qué aíslan los contenedores

- `hostname`: distinta. Cada contenedor tiene su propio nombre, el comienzo de su ID.
- `/proc/uptime`: casi la misma. Es el tiempo desde que se inició el kernel, no desde que se inició el contenedor, y solo el instante entre los dos comandos cambia el valor.
- `/proc/meminfo`: la misma. Muestra la memoria de todo el equipo, o de la máquina virtual en Docker Desktop. M08 define un límite.

Las tres solicitudes:

1. No. El grupo no separa leer de controlar, así que daría root en un servidor que otras personas usan. Envía los logs a un lugar que la persona pueda leer.
2. No. Por el socket, la herramienta puede crear contenedores, y un fallo en ella se convierte en un fallo en el equipo. Busca una herramienta que reciba los datos de otra forma, o trátala como un programa con root y decide con las personas responsables del servidor.
3. No en un equipo importante. El programa habla con el kernel compartido todo el tiempo, y también puede usar toda la memoria y la CPU. Una máquina virtual separada, sin tus archivos, es una barrera más fuerte.

[Volver a la lección](../what-containers-isolate/README.es.md)

## Ejecutar sin root

La parte reparada, en el [archivo completo](../../../practice/m07/running-without-root/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY watcher.py ./
USER 10001:10001
CMD ["python", "watcher.py"]
```

| Contenedor | Usuario y grupo | ¿Puede cambiar el código? | Por qué |
|---|---|---|---|
| `watch-2` | 10001 y 10001 | No | Usa el `USER` de la imagen |
| `watch-3` | 0 y 0 | Sí | La opción tiene prioridad, y root es el dueño del archivo |
| `watch-4` | 20002 y 0 | No | El número no necesita cuenta; sin grupo, el grupo es 0 |
| `watch-5` | No se inicia | | El nombre no tiene cuenta en esta imagen |

El último da un error de la engine, "unable to find user keeper: no matching entries in passwd file", y deja un contenedor en el estado `created`. `watch-3` es el importante: incluso sin capacidades, root puede cambiar todos los archivos que pertenecen a root. Comprueba y limpia:

```bash
docker logs watch-3
docker top watch-3
docker logs watch-4
docker top watch-2
docker rm --force watch-2 watch-3 watch-4 watch-5
docker image rm root-watcher:1 root-watcher:2
```

[Volver a la lección](../running-without-root/README.es.md)

## Builds en varias etapas

Abajo, `python:3.12-slim@…` ocupa el lugar de la referencia completa con el digest, que es la misma en las dos etapas. El [archivo completo](../../../practice/m07/multi-stage-builds/answer/Dockerfile) la muestra:

```text
FROM python:3.12-slim@… AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY locale ./locale
RUN pybabel compile --directory locale

FROM python:3.12-slim@…
WORKDIR /srv
COPY --from=build /srv/locale ./locale
COPY label.py ./
USER 10001:10001
CMD ["python", "label.py"]
```

```bash
docker build --tag staged-labels:2 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:2
docker run --rm --cap-drop ALL staged-labels:2 python -c "import babel"
docker image ls --filter "reference=staged-labels"
docker image rm staged-labels:1 staged-labels:2
```

Las etiquetas son las mismas, y `import babel` termina con `ModuleNotFoundError`. Con Docker 29 y sin algunas columnas, los tamaños son parecidos a estos:

```text
IMAGE             DISK USAGE   CONTENT SIZE
staged-labels:1        239MB         57.7MB
staged-labels:2        178MB         43.4MB
```

La descarga pierde unos 14 MB, el tamaño comprimido de Babel. El uso de disco pierde más, unos 61 MB, porque cuenta los archivos comprimidos y los descomprimidos. Lo que queda es casi todo de la imagen base.

Con `COPY locale ./locale` en la última etapa, el build funciona, pero la imagen recibe solo el archivo de texto de tu equipo. `label.py` no encuentra el archivo convertido y se detiene con `FileNotFoundError`. Para hacer el build solo de la primera etapa, por ejemplo para mirar dentro de ella, usa `--target build`.

[Volver a la lección](../multi-stage-builds/README.es.md)

## Reducir privilegios

Las pruebas dan:

```text
10001 writes
PermissionError: [Errno 13] Permission denied: '/data/test'
port 8080 opens
```

- **Root, para escribir en `/data`: falso.** La imagen da `/data` al usuario 10001, que puede escribir. Root sin capacidades no puede, porque la carpeta no es suya.
- **`DAC_OVERRIDE`: verdadero, pero solo por la primera excepción.** Alguien eligió root, eso falló, y la persona agregó poder para ocultar el fallo. Sin root, el motivo desaparece.
- **`NET_BIND_SERVICE`: falso.** Trata de puertos por debajo de 1024, y la API usa el 8080. Para responder en el puerto 80 del equipo, publicarías `127.0.0.1:80:8080`, y el contenedor no cambiaría.

La parte reparada, en el [archivo completo](../../../practice/m07/dropping-privileges/answer/compose.yaml):

```yaml
user: "10001:10001"
read_only: true
cap_drop:
  - ALL
security_opt:
  - no-new-privileges:true
```

`user` repite lo que la imagen ya dice, para que nadie tenga que abrir el Dockerfile para saberlo. Elimina la imagen:

```bash
docker image rm exception-api:1
```

[Volver a la lección](../dropping-privileges/README.es.md)

## Secretos durante el build

Las dos afirmaciones son verdaderas, y la imagen todavía tiene el token. `ls` muestra solo `fetch_prices.py` y `prices.csv`, y el historial muestra el nombre del archivo y no su contenido. Pero la capa del `COPY` se terminó antes del `rm`, y la búsqueda dice:

```text
found in a layer
places with the text: 1
```

La parte reparada, en el [archivo completo](../../../practice/m07/build-secrets/answer/Dockerfile):

```dockerfile
COPY fetch_prices.py ./
RUN --mount=type=secret,id=feed_token python fetch_prices.py /run/secrets/feed_token
```

```bash
docker build --secret id=feed_token,src=practice/m07/build-secrets/start/feed_token.txt --tag feed-secret:1 practice/m07/build-secrets/start
docker run --rm --cap-drop ALL feed-secret:1
docker image save --output practice/m07/build-secrets/feed-secret.tar feed-secret:1
python practice/m07/build-secrets/search.py practice/m07/build-secrets/feed-secret.tar not-a-real-token-shelf-42
rm practice/m07/build-secrets/feed-secret.tar
docker image rm feed-arg:1 feed-copy:1 feed-secret:1
```

Los precios están en la imagen, y el token no:

```text
BOLT-M8,0.40
NUT-M8,0.10
places with the text: 0
```

La búsqueda busca el texto exacto. No vería un token que un comando hubiera codificado o comprimido dentro de otro archivo, así que lee también lo que escribe el comando.

[Volver a la lección](../build-secrets/README.es.md)

## Actualizar imágenes fijadas

Un buen orden. Otro puede ser correcto si sabes defenderlo:

1. **DEMO-004, ahora.** Es solo "medium", pero cualquier persona en internet lo alcanza. La corrección está en el lock de los paquetes, no en la imagen base, así que es un cambio aparte.
2. **DEMO-002, ahora.** El servicio lo usa, y el nuevo digest lo corrige.
3. **DEMO-005, junto con DEMO-002.** Solo, no justificaría un cambio, pero viene con el mismo digest.
4. **DEMO-003, con la próxima actualización.** El compilador no está en la imagen que entregas. Todavía se ejecuta en tu build, así que no lo olvides.
5. **DEMO-001, aceptar y revisar en una fecha.** Es el único "critical", pero no hay corrección, y el servicio nunca usa el paquete. Regístralo, mira de nuevo en dos semanas, por ejemplo, y comprueba si el paquete puede salir de la imagen.

El [Dockerfile](../../../practice/m07/updating-images/answer/Dockerfile) reparado cambia dos líneas, una en cada etapa. Pruébalo:

```bash
docker build --tag price-board:2 practice/m07/updating-images/start
docker run --rm --cap-drop ALL price-board:2
docker image rm price-board:2
```

```text
BOLT-M8 0.40
NUT-M8 0.10
python 3.12.16
```

Un mensaje de commit que ayuda a la próxima persona dice qué, por qué y cómo se probó:

```text
build: update the Python base image to 3.12.16

Corrects DEMO-002 and DEMO-005. Both stages use the new digest.
Tested: the image builds, and the board prints the same prices.
```

[Volver a la lección](../updating-images/README.es.md)

## Revisión de seguridad de contenedores

La cadena: el puerto está abierto a la red, `/debug` responde sin token e imprime todas las variables, y el token es una variable. Cualquier persona en la misma red lee el token con una solicitud y, después, las notas. Por eso la prueba imprimió `True`.

El orden:

1. **Puerto en todas las direcciones.** Toda la red alcanza el servicio. Publícalo en `127.0.0.1`. Una línea rompe la cadena, así que va primero.
2. **`/debug` imprime las variables.** Quien alcanza el puerto obtiene el token. Elimina la dirección de `service.py`.
3. **Token escrito en `compose.yaml`.** Quien lee el repositorio o usa la engine lo tiene. Crea un token nuevo, en un archivo de secreto fuera de Git. El antiguo es conocido para siempre.
4. **`COPY . .`.** Quien recibe la imagen tiene el archivo Compose y, mañana, también `admin_token.txt`. Copia solo `service.py`.
5. **Falta `USER`.** Solo gana con esto quien ya entró por otro fallo: root. Escribe `USER 10001:10001`.
6. **Falta `no-new-privileges`.** La misma persona podría volver a ser root por un archivo setuid.
7. **Falta `read_only`.** La misma persona podría cambiar los archivos del servicio. No escribe nada, así que cierra todo.
8. **Falta un health check.** No es un riesgo de seguridad, sino un defecto de operación. Va al final o en otro cambio.

Los puntos 5 a 7 pueden cambiar de lugar, y también el 2 y el 3. Lo que importa es que los datos expuestos vayan antes que las barreras dentro del contenedor. El digest y `cap_drop` ya estaban bien, y una buena revisión también lo dice. El [archivo Compose](../../../practice/m07/security-review/answer/compose.yaml), el [Dockerfile](../../../practice/m07/security-review/answer/Dockerfile) y el [servicio](../../../practice/m07/security-review/answer/service.py) reparados dejan el punto 8 abierto a propósito. Comprueba el resultado:

```bash
python practice/check.py m07/security-review --run
```

```text
Checking practice/m07/security-review/start/compose.yaml
Result: no problem found.
```

[Volver a la lección](../security-review/README.es.md)
