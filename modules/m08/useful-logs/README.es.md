# Logs útiles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar logs a la salida estándar, filtrarlos y limitar su tamaño

## Prerrequisitos

[Códigos de salida y estados](../exit-codes-and-states/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

`docker logs` muestra solo lo que el proceso principal escribe en su salida estándar y en su salida de error. Un programa que escribe en un archivo dentro del contenedor queda mudo para Docker, y el archivo se borra con el contenedor. Por eso, un programa en un contenedor escribe su log en la salida estándar y deja el almacenamiento a la engine.

Una línea útil responde tres preguntas: cuándo, con qué gravedad y sobre qué. La engine ya registra la hora. El programa agrega un nivel, como `INFO` o `WARNING`, y el identificador del pedido o de la petición.

La parte de la engine que guarda las líneas se llama driver de log. En diciembre de 2026, la documentación describe dos para uso local:

| Driver | Tamaño sin opciones |
|---|---|
| [`json-file`](https://docs.docker.com/engine/logging/drivers/json-file/), el predeterminado | Sin límite: un contenedor con mucha actividad puede llenar el disco |
| [`local`](https://docs.docker.com/engine/logging/drivers/local/) | 5 archivos de 20 MB, comprimidos cuando se llenan |

En ambos, `max-size` limita cada archivo y `max-file` limita cuántos existen. Cuando el último se llena, se borra el más antiguo.

## Ejemplos

La carpeta `practice/m08/useful-logs/orders` tiene un programa que registra un pedido por segundo. Construye la imagen, iníciala, espera unos diez segundos y filtra el log:

```bash
docker build --tag log-orders:1 practice/m08/useful-logs/orders
docker run --detach --name log-orders --cap-drop ALL log-orders:1
docker logs --since 3s log-orders
docker logs --timestamps --tail 2 log-orders
docker stop log-orders
```

`--since` elige por tiempo, y es lo que necesitas cuando sabes la hora del fallo. También acepta una fecha y hora completas, y `--until` define el final. Ahora mira cómo funciona el límite, con archivos muy pequeños, solo para la demostración:

```bash
docker run --detach --name log-small --log-opt max-size=1k --log-opt max-file=2 --user 10001 --cap-drop ALL practice-python:3.12 python -c "[print('order', n) for n in range(1, 201)]"
docker logs log-small
docker rm log-orders log-small
```

## Resultados esperados

Los filtros, con tus números y horas:

```text
INFO order 3 stored
INFO order 4 stored
WARNING order 5 waits: BOLT-M8 is out of stock
2026-12-27T04:48:21.861653055Z INFO order 4 stored
2026-12-27T04:48:22.861793467Z WARNING order 5 waits: BOLT-M8 is out of stock
```

`log-small` imprimió 200 líneas, y solo quedó el final. La primera y la última línea de lo que queda, en el equipo de esta lección:

```text
order 183
order 200
```

## Errores comunes

Definir `max-file` sin `max-size` en `json-file`: un archivo sin límite nunca se llena, así que nada se borra. Cambiar las opciones y reiniciar el mismo contenedor: se fijan al crearlo. Leer el log completo de un servicio con mucha actividad: empieza con `--since` o `--tail`. Buscar el log de un contenedor eliminado: también se borró.

## Seguridad

No escribas contraseñas, tokens ni datos personales en un log: muchas personas y herramientas lo leen. Limitar el tamaño también borra evidencias, así que un servicio importante necesita una copia de su log en otro lugar, tema de [Más allá de un equipo](../beyond-one-machine/README.es.md).

## Actividad guiada

Una persona del equipo inició el mismo programa con Compose. Inícialo, espera unos seis segundos y pide el log:

```bash
docker compose --file practice/m08/useful-logs/start/compose.yaml up --build --detach
docker compose --file practice/m08/useful-logs/start/compose.yaml ps
docker compose --file practice/m08/useful-logs/start/compose.yaml logs
```

El servicio está en ejecución y el log está vacío. Lee `compose.yaml` y `orders.py`, descubre dónde están las líneas y léelas con `docker compose exec`. ¿Qué pasaría con ellas después de `docker compose down`? Después, ejecuta el verificador:

```bash
python practice/check.py m08/useful-logs
```

```text
Checking practice/m08/useful-logs/start/compose.yaml
problem: orders: remove the variable LOG_FILE
problem: orders: logging.driver is not json-file
problem: orders: logging.options.max-size is not 1m
problem: orders: logging.options.max-file is not 3
Result: 4 problem(s).
```

Corrige el archivo. La clave `logging` de un servicio tiene un `driver` y un bloque `options`, y los valores de las opciones son textos entre comillas. ¿Cuánto disco puede ocupar ahora el log? Ejecuta el verificador con `--run`, inicia el proyecto de nuevo y encuentra solo las advertencias. Compara con la [respuesta](../answers/README.es.md#logs-útiles).

## Resumen

Escribe el log en la salida estándar, con un nivel y un identificador. Filtra con `--since`, `--until` y `--tail`. Dale a cada servicio un tamaño máximo, porque el driver predeterminado no tiene ninguno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Códigos de salida y estados](../exit-codes-and-states/README.es.md) · [Siguiente: Límites de memoria y CPU](../resource-limits/README.es.md)
