# Diagnosticar un conjunto roto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproducir un fallo entre servicios, aislar una causa y confirmar la corrección

## Prerrequisitos

[Uso de disco y limpieza](../disk-usage/README.es.md), con el puerto 8080 libre y la terminal en la carpeta principal del repositorio.

## Conceptos

[Diagnosticar una conexión](../../m04/network-diagnosis/README.es.md) siguió una conexión. En un proyecto con varios servicios, un fallo suele aparecer lejos de su causa: la API no responde porque la migración falló, y la migración falló por un nombre incorrecto. Trabaja en este orden:

1. **Reproduce.** Elige un comando que muestre el fallo y repite siempre el mismo.
2. **Lista los estados.** `docker compose ps --all` muestra todos los servicios, también los que terminaron.
3. **Ve a la primera causa.** Sigue `depends_on` desde el servicio que falla hacia atrás, hasta el primero que no está como debería.
4. **Lee sus evidencias.** Código de salida, `OOMKilled`, log, salud y puertos.
5. **Cambia una sola cosa.** Escribe qué esperas del cambio, hazlo y repite el comando del paso 1.

Si el fallo cambia, avanzaste: una causa desapareció, y la siguiente quedó a la vista. Si sigue igual, deshaz el cambio.

## Ejemplos

La carpeta de esta lección tiene Stockyard 0.2.0 con cambios hechos a toda prisa. No leas todavía su archivo Compose. Crea el archivo local de contraseña, como en M06, e inicia el proyecto:

```bash
cd stockyard-postgresql
python -c "import start; start.create_password()"
cd ../practice/m08/debugging-a-broken-stack/start
docker compose up --build --detach
```

El comando para reproducir es una llamada a la API. En PowerShell en Windows, escribe `curl.exe`. Después, lista los estados y lee el primer sospechoso:

```bash
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
docker compose logs --tail 1 migrate
```

## Resultados esperados

`up` ya termina con un error, y la llamada no encuentra a nadie:

```text
service "migrate" didn't complete successfully: exit 1
curl: (7) Failed to connect to 127.0.0.1 port 8080 after 0 ms: Couldn't connect to server
api: Created
db: Up 8 seconds (healthy)
migrate: Exited (1) 5 seconds ago
migrate-1  | psycopg.OperationalError: ... FATAL:  database "stock" does not exist
```

Léelo de atrás hacia adelante. La API está `Created`, así que nunca se ejecutó, y su log está vacío: no es la causa. Espera a `migrate`, que terminó con 1. `db`, antes de él, está sano. La primera causa está en `migrate`, y su log nombra una base de datos, `stock`, que no existe.

## Errores comunes

Empezar por el servicio que ve el usuario: a menudo es solo la última víctima. Leer todos los logs juntos: empieza por un servicio. Cambiar tres cosas y ver que funciona: no sabes cuál importaba ni qué rompiste. Borrar el volumen para "empezar limpio": destruye datos y evidencias, y este fallo volvería.

## Seguridad

Durante el diagnóstico, no quites protecciones ni publiques el puerto de la base de datos: pregunta desde dentro, con `docker compose exec`. En un sistema con usuarios reales, anota cada cambio y su hora, para poder deshacerlo.

## Actividad guiada

Ahora abre `compose.yaml`, compara los dos servicios que usan la base de datos y corrige solo la causa que encontraste. Después repite:

```bash
docker compose up --detach
curl http://127.0.0.1:8080/health
docker compose ps --all --format "{{.Service}}: {{.Status}}"
```

El proyecto tiene dos causas más, una detrás de otra. Para cada una, escribe el síntoma, la evidencia que la demuestra y el cambio más pequeño, y prueba antes de seguir. El contenedor de la API se llama `broken-stack-api-1`, si necesitas `docker inspect`. Si un servicio necesita más memoria, dale 128 MB. Deja el verificador para el final, porque su lista da las respuestas:

```bash
cd ../../../..
python practice/check.py m08/debugging-a-broken-stack
```

Con el archivo como estaba al inicio, muestra:

```text
Checking practice/m08/debugging-a-broken-stack/start/compose.yaml
problem: api: container port 8080 is not published
problem: migrate: environment.DB_NAME is not stockyard
problem: api: mem_limit is not 134217728
Result: 3 problem(s).
```

Compara con la [respuesta](../answers/README.es.md#diagnosticar-un-conjunto-roto), que también hace la limpieza.

## Resumen

Reproduce con un comando, lista los estados, vuelve al primer servicio que está mal y lee sus evidencias. Corrige una causa a la vez y repite el mismo comando. Un fallo distinto es un avance.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Uso de disco y limpieza](../disk-usage/README.es.md) · [Siguiente: Más allá de un equipo](../beyond-one-machine/README.es.md)
