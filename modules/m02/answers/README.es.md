# M02: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Tu primer Dockerfile

Las cuatro instrucciones, después de la línea `FROM`:

```dockerfile
WORKDIR /srv
COPY low_stock.py .
USER 10001:10001
CMD ["python", "low_stock.py"]
```

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
docker run --rm --cap-drop ALL low-stock:1
docker image rm first-dockerfile:1 low-stock:1
```

El contenedor imprime los dos artículos por debajo de 20:

```text
order BOLT-M8
order WASHER-M8
```

Con `COPY` antes, el archivo iría a la carpeta de trabajo de la imagen base, que es `/`. Después, `WORKDIR` pasaría a `/srv`, y Python no encontraría `low_stock.py` allí. Una instrucción solo afecta a las que vienen después. El archivo completo está [aquí](../../../practice/m02/first-dockerfile/answer/Dockerfile).

[Volver a la lección](../first-dockerfile/README.es.md)

## Contexto de build y .dockerignore

El [archivo](../../../practice/m02/build-context/answer/.dockerignore) corregido:

```text
# Refuse everything, then let in only what the image needs.
*
!stock.py
```

```bash
docker build --tag context-clean:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-clean:1
docker image rm context-leak:1 context-clean:1
```

El contenedor imprime solo `stock.py`. El Dockerfile tampoco está en la imagen: el build puede leerlo, pero `COPY` no puede llevarlo.

Si las líneas cambian de lugar, `*` será la última que coincide con `stock.py`; el programa queda fuera, y el contenedor falla porque Python no lo encuentra. Si mañana aparece un nuevo archivo privado, queda fuera sin ningún cambio, porque la lista dice solo lo que puede entrar. Con una lista de rechazos, alguien tendría que acordarse de agregarlo.

[Volver a la lección](../build-context/README.es.md)

## Usar la caché del build

`install.py` solo lee `dependencies.txt`. El orden corregido:

```dockerfile
WORKDIR /srv
COPY install.py dependencies.txt ./
RUN python install.py
COPY app.py ./
USER 10001:10001
CMD ["python", "app.py"]
```

```bash
docker build --progress plain --tag cache-fixed:1 practice/m02/layer-cache/start
```

| Cambio | `COPY install.py …` | `RUN python install.py` | `COPY app.py ./` |
|---|---|---|---|
| Comentario en `app.py` | `CACHED` | `CACHED` | Se ejecuta |
| Línea en `dependencies.txt` | Se ejecuta | Se ejecuta, 5 segundos | Se ejecuta |

En el segundo cambio, `app.py` es el mismo, pero su paso viene después de uno que se ejecutó de nuevo. Eso es correcto: la instalación se repite exactamente cuando cambia la lista. El archivo completo está [aquí](../../../practice/m02/layer-cache/answer/Dockerfile). Para terminar, deshaz tus cambios en `app.py` y `dependencies.txt` y elimina las imágenes:

```bash
docker image rm cache-start:1 cache-fixed:1
```

[Volver a la lección](../layer-cache/README.es.md)

## Instalar dependencias de Python

La parte corregida, en el [archivo completo](../../../practice/m02/python-dependencies/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY report.py ./
```

```bash
docker build --tag pip-lock:1 practice/m02/python-dependencies/start
docker run --rm --cap-drop ALL pip-lock:1
```

```text
| sku     |   quantity |
|---------|------------|
| BOLT-M8 |         12 |
| NUT-M8  |         45 |
```

Con el hash cambiado, el build falla y no se crea ninguna imagen. pip muestra lo que esperaba y lo que recibió, resumido aquí:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
    Expected sha256 00b0622e567335c8…
         Got        f0b0622e567335c8…
```

El comando anterior instalaría sin quejarse. Esa es la diferencia: el lock convierte un cambio silencioso en un error que puedes investigar. `pip-lock:1` todavía apunta a la imagen buena, porque un build que falla no mueve la etiqueta. Elimínala con:

```bash
docker image rm pip-lock:1
```

[Volver a la lección](../python-dependencies/README.es.md)

## CMD y ENTRYPOINT

El primer contenedor imprime `[ SAMPLE ]`. El segundo falla, porque `NUT-M8` reemplazó el comando entero y Docker buscó un programa con ese nombre:

```text
exec: "NUT-M8": executable file not found in $PATH
```

El programa es siempre el mismo, así que va en `ENTRYPOINT`. Solo cambia el código, así que la muestra va en `CMD`:

```dockerfile
ENTRYPOINT ["python", "label.py"]
CMD ["SAMPLE"]
```

```bash
docker build --tag shelf-label:2 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL shelf-label:2
docker image rm which-command:1 shelf-label:1 shelf-label:2
```

```text
[ NUT-M8 ]
[ WASHER-M8 ]
[ SAMPLE ]
```

El archivo completo está [aquí](../../../practice/m02/cmd-and-entrypoint/answer/Dockerfile).

[Volver a la lección](../cmd-and-entrypoint/README.es.md)

## Señales y PID 1

El [script](../../../practice/m02/signals-and-pid-one/answer/start.sh) corregido cambia una línea:

```text
exec python worker.py
```

```bash
docker build --tag stock-worker:2 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-2 --cap-drop ALL stock-worker:2
docker exec worker-2 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-2
docker inspect --format "{{.State.ExitCode}}" worker-2
docker logs worker-2
docker rm worker-2
docker image rm stock-worker:1 stock-worker:2
```

El PID 1 es Python, la parada tarda menos de un segundo, el código de salida es 0, y aparece el último mensaje:

```text
['python', 'worker.py', '']
0
preparing
worker started
worker saved its work and stopped
```

La línea `echo "finished"` nunca aparecería. Después de `exec`, el shell ya no existe, así que nadie lee la línea siguiente del script.

[Volver a la lección](../signals-and-pid-one/README.es.md)

## Comprobaciones de salud

`check.py` termina con 0 cuando el servicio responde en `/health`, y con 1 cuando no hay respuesta en 2 segundos o la respuesta es un error. La línea corregida está en el [archivo completo](../../../practice/m02/healthcheck/answer/Dockerfile):

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
```

```bash
docker build --tag health-real:1 practice/m02/healthcheck/start
docker run --detach --name service-real --cap-drop ALL health-real:1
docker run --detach --name asleep-real --cap-drop ALL health-real:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-real:1 --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{(index .State.Health.Log 0).Output}}" asleep-real
```

Después de unos 15 segundos, los dos últimos comandos muestran:

```text
asleep-real: Up 15 seconds (unhealthy)
service-real: Up 15 seconds (healthy)
no answer: <urlopen error [Errno 111] Connection refused>
```

El cambio necesita tres fallos seguidos, uno cada 2 segundos, después de los 2 segundos en los que no cuentan: unos 10 segundos con el tiempo de cada comprobación. El contenedor sigue `Up`: la engine no lo reinició.

Dos segundos son buenos para una lección, porque ves pronto el resultado. En producción, cada comprobación inicia un proceso nuevo, así que un intervalo mayor, como 10 a 30 segundos, suele bastar. Limpia todo:

```bash
docker stop service-weak service-real
docker rm --force service-weak asleep-weak service-real asleep-real
docker image rm health-weak:1 health-real:1
```

Los dos contenedores que duermen no tienen nada que guardar, así que `--force` sirve para ellos.

[Volver a la lección](../healthcheck/README.es.md)

## Revisar un Dockerfile

1. **Versión fijada.** `FROM python:3.12-slim` puede traer otra imagen mañana, así que dos builds del mismo commit pueden ser diferentes. Agrega el digest.
2. **Orden.** `COPY service.py ./` viene antes de `RUN python load.py`, así que cada cambio en el código carga los datos de nuevo. Copia el código después.
3. **Usuario.** `USER root` anula la línea anterior, y un fallo en el servicio daría root en el contenedor. El comentario habla de un servidor antiguo, y este servicio solo lee. Elimina la línea.
4. **Comando.** `CMD python service.py` pone un shell como PID 1. La señal no llega a Python, y la parada tarda 10 segundos y termina con 137. Usa la forma de lista.

El verificador tiene cinco líneas porque `USER root` rompe dos reglas a la vez. El archivo corregido:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY load.py suppliers.csv ./
RUN python load.py
COPY service.py ./
USER 10001:10001
EXPOSE 9000
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9000', timeout=2)"]
CMD ["python", "service.py"]
```

`load.py` crea `suppliers.db` en `/srv`, una carpeta que `WORKDIR` creó para root. Con el usuario normal ya activo, el build se detiene con "unable to open database file". Root hace el trabajo del build, y el usuario normal ejecuta el servicio. Prueba y limpia:

```bash
docker build --tag supplier-service:2 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-2 --cap-drop ALL supplier-service:2
docker exec review-2 id
docker exec review-2 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9000').read().decode())"
docker stop review-2
docker inspect --format "{{.State.ExitCode}}" review-2
docker rm review-2
docker image rm supplier-service:1 supplier-service:2
```

Ahora el usuario es 10001, el servicio responde `2 suppliers`, la parada tarda menos de un segundo, y el código de salida es 0. El archivo completo está [aquí](../../../practice/m02/reviewing-a-dockerfile/answer/Dockerfile).

[Volver a la lección](../reviewing-a-dockerfile/README.es.md)
