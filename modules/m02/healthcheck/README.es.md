# Comprobaciones de salud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir una comprobación que distingue un proceso en ejecución de un servicio que responde

## Prerrequisitos

[Señales y PID 1](../signals-and-pid-one/README.es.md).

## Conceptos

`running` significa solo que el proceso principal existe. Un servicio puede estar en ejecución y no responder: quizás todavía está cargando, o bloqueado. Una comprobación de salud es un comando que el engine ejecuta dentro del contenedor, cada cierto tiempo, para preguntarle al propio servicio.

El código de salida del comando es la respuesta: 0 es sano, y 1 es no sano. Las opciones definen el ritmo:

| Opción | Significado | Valor inicial |
|---|---|---|
| `--interval` | Tiempo entre dos comprobaciones | 30 segundos |
| `--timeout` | Tiempo límite de una comprobación | 30 segundos |
| `--start-period` | Tiempo para iniciar, en el que los fallos no cuentan | 0 |
| `--retries` | Fallos seguidos hasta `unhealthy` | 3 |

El estado pasa de `starting` a `healthy` o `unhealthy`. Docker Engine solo lo muestra: no reinicia un contenedor no sano. Otras herramientas usan la información, como Compose, que puede esperar a un servicio sano.

## Ejemplos

La práctica tiene un servicio pequeño en el puerto 9000. La comprobación en su Dockerfile es:

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
```

Ejecuta el servicio y también un contenedor de la misma imagen en el que el servicio nunca inicia, porque solo duerme:

```bash
docker build --tag health-weak:1 practice/m02/healthcheck/start
docker run --detach --name service-weak --cap-drop ALL health-weak:1
docker run --detach --name asleep-weak --cap-drop ALL health-weak:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-weak:1 --format "{{.Names}}: {{.Status}}"
```

Repite el último comando después de unos 15 segundos.

## Resultados esperados

Al principio, los dos muestran `(health: starting)`. Después:

```text
asleep-weak: Up 15 seconds (healthy)
service-weak: Up 15 seconds (healthy)
```

El segundo contenedor no atiende a nadie y está "sano". La comprobación solo pregunta si Python existe, así que nunca puede fallar. Es peor que no tener comprobación, porque las personas confían en ella.

## Errores comunes

Usar `curl` en la comprobación: la imagen `slim` no lo tiene, así que siempre falla; Python puede hacer la petición. Preguntar en el puerto publicado de tu equipo: la comprobación se ejecuta dentro del contenedor, así que usa `127.0.0.1` y el puerto interno. Hacer que la comprobación dependa de otros servicios: si la base de datos cae, todos tus contenedores quedan no sanos a la vez.

## Seguridad

Docker guarda la salida de las últimas comprobaciones, y `docker inspect` la muestra. No imprimas ahí contraseñas ni datos de clientes. La dirección de la comprobación responde a cualquiera que alcance el servicio, así que debe decir solo "ok", sin versiones ni detalles internos.

## Actividad guiada

Lee `check.py`, que ya existe en la carpeta: ¿cuándo termina con 0 y cuándo con 1? Después, haz que el Dockerfile lo use:

```bash
python practice/check.py m02/healthcheck
```

```text
Checking practice/m02/healthcheck/start/Dockerfile
problem: missing instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
problem: remove this instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
Result: 2 problem(s).
```

Construye `health-real:1` y repite el experimento con los nombres `service-real` y `asleep-real`. Predice los dos estados y en cuántos segundos, más o menos, cambia el segundo. ¿El intervalo de 2 segundos es bueno para producción? Compara con la [respuesta](../answers/README.es.md#comprobaciones-de-salud).

## Resumen

Una buena comprobación de salud pide una respuesta al servicio y puede fallar. Pruébala con un servicio que no funciona. El engine solo informa el estado; decidir qué hacer es tarea de una persona o de otra herramienta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Señales y PID 1](../signals-and-pid-one/README.es.md) · [Siguiente: Revisar un Dockerfile](../reviewing-a-dockerfile/README.es.md)
