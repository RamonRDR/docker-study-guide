# Políticas de reinicio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir una política de reinicio y explicar por qué puede ocultar un defecto

## Prerrequisitos

[Límites de memoria y CPU](../resource-limits/README.es.md), con el puerto 8080 libre y la terminal en la carpeta principal del repositorio.

## Conceptos

Cuando el proceso principal termina, el contenedor se detiene y sigue detenido. Una política de reinicio, `--restart` en el comando o `restart` en Compose, le dice a la engine cuándo iniciar otra vez el mismo contenedor:

| Política | Después del código de salida 0 | Después de un error | Después de que la engine se reinicia |
|---|---|---|---|
| `no`, el predeterminado | Detenido | Detenido | Detenido |
| `on-failure:3` | Detenido | Lo intenta como máximo 3 veces más | Detenido |
| `unless-stopped` | Se inicia | Se inicia | Se inicia, salvo que ya estuviera detenido |
| `always` | Se inicia | Se inicia | Se inicia, aunque lo hubieras detenido |

La última columna viene de la [documentación](https://docs.docker.com/engine/containers/start-containers-automatically/), leída en diciembre de 2026. En todas las políticas, `docker stop` se respeta mientras la engine está en ejecución.

Elige según el tipo de trabajo. Un servicio debe estar siempre ahí: `unless-stopped`. Una tarea termina, así que usa `on-failure` con un límite, o ninguna política.

Un reinicio resuelve un fallo que pasa, como una red que se cayó por un momento. No corrige un defecto. Lo oculta: la lista dice `Up`, mientras el servicio se cae cada pocos segundos y sus clientes ven errores.

## Ejemplos

Los dos programas necesitan un archivo que no existe. El primero falla de inmediato, y el segundo después de 4 segundos. Inícialos y espera unos diez segundos:

```bash
docker run --detach --name again-task --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/srv/stock.csv')"
docker run --detach --name again-service --restart unless-stopped --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(4); open('/srv/stock.csv')"
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{.Name}} restarts: {{.RestartCount}}" again-task again-service
docker logs --tail 1 again-service
```

Detén el segundo y mira que la engine lo respeta:

```bash
docker stop again-service
docker ps --all --filter name=again- --format "{{.Names}}: {{.Status}}"
docker rm again-task again-service
```

## Resultados esperados

La lista, los contadores y el motivo:

```text
again-service: Up 2 seconds
again-task: Exited (1) 10 seconds ago
/again-task restarts: 3
/again-service restarts: 2
FileNotFoundError: [Errno 2] No such file or directory: '/srv/stock.csv'
```

`again-task` se rindió después de 3 nuevos intentos, y su estado muestra el problema. `again-service` parece estar bien en la lista; solo el contador y el log muestran el defecto. A veces verás `Restarting`: la engine espera antes de cada intento, primero 0,1 segundos y luego el doble cada vez, hasta un minuto.

## Errores comunes

Esperar que un reinicio use una imagen o una configuración nueva: es el mismo contenedor. Esperar que ayude a un servicio `unhealthy`: la engine solo actúa cuando el proceso termina. Usar `always` en una tarea: se ejecuta otra vez sin fin. Leer solo las últimas líneas del log: el primer fallo puede ser el que explica los demás.

## Seguridad

Cada intento repite lo que el programa hace al inicio. Antes de agregar una política, pregunta si repetir es seguro: enviar un correo o cobrar a un cliente dos veces no lo es. Mira `RestartCount` con frecuencia, porque un servicio que se reinicia todo el día es un fallo que nadie informó.

## Actividad guiada

En `practice/m08/restart-policies/start/compose.yaml`, `prepare` es una tarea que crea la base de datos, y `api` es Stockyard. Alguien escribió `restart: always` en los dos "para que sea estable". Predice qué mostrará `ps` para cada uno. Después, inicia el proyecto y espera unos diez segundos:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml up --build --detach
docker compose --file practice/m08/restart-policies/start/compose.yaml ps --all --format "{{.Service}}: {{.Status}}"
docker compose --file practice/m08/restart-policies/start/compose.yaml logs --tail 2
```

Si una línea dice `Up`, repite el segundo comando hasta que las dos digan `Restarting`. Los dos servicios se reinician una y otra vez por motivos distintos. Explica cada uno con su código de salida y su log. Elimina el proyecto y usa el verificador:

```bash
docker compose --file practice/m08/restart-policies/start/compose.yaml down --volumes
python practice/check.py m08/restart-policies
```

```text
Checking practice/m08/restart-policies/start/compose.yaml
problem: api: does not wait for prepare (service_completed_successfully)
problem: prepare: restart is not on-failure:3
problem: api: restart is not unless-stopped
problem: api: STOCKYARD_PORT is not 8080
Result: 4 problem(s).
```

Corrige el archivo y ejecuta el verificador con `--run`. ¿Cuál de las cuatro líneas era el defecto que la política ocultaba? Compara con la [respuesta](../answers/README.es.md#políticas-de-reinicio).

## Resumen

Usa `unless-stopped` para servicios y `on-failure` con un límite para tareas. Un reinicio ayuda con un fallo que pasa y oculta uno que permanece. `RestartCount` y el log muestran la diferencia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Límites de memoria y CPU](../resource-limits/README.es.md) · [Siguiente: Uso de disco y limpieza](../disk-usage/README.es.md)
