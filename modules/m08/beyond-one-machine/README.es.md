# Más allá de un equipo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir cuándo basta Compose y enumerar lo que aún exige un entorno de producción

## Prerrequisitos

[Diagnosticar un conjunto roto](../debugging-a-broken-stack/README.es.md), con la terminal en la carpeta principal del repositorio.

## Conceptos

Compose administra los contenedores de una engine, normalmente en un equipo. Eso basta para desarrollo, para pruebas y para muchos sistemas pequeños en producción. La propia página de Docker sobre [Compose en producción](https://docs.docker.com/compose/how-tos/production/) empieza con un solo servidor.

Un equipo basta cuando las tres respuestas son sí:

- ¿Un equipo soporta la hora de mayor actividad, con margen?
- ¿Los usuarios aceptan una interrupción corta en cada actualización?
- Si se pierde el equipo, ¿pueden las personas a cargo crear otro y restaurar la copia de seguridad en un tiempo aceptable?

Cuando una respuesta es no, necesitas un orquestador: una herramienta que distribuye contenedores entre varios equipos, reemplaza los que fallan y los actualiza poco a poco. Kubernetes es el más conocido, y los proveedores de nube venden servicios más simples. Cuestan más equipos, más conocimiento y más cosas que pueden fallar.

La producción exige más de lo que tiene el proyecto de esta guía, con o sin orquestador:

| Necesidad | Por qué |
|---|---|
| HTTPS y autenticación | Stockyard responde a cualquiera que llegue a su puerto, sin cifrado |
| Imágenes de un registry, por digest | El servidor debe ejecutar lo que se probó, no construirlo otra vez |
| Un gestor de secretos | Un archivo en el disco no registra quién lo leyó |
| Copias de seguridad en otro equipo, con restauración probada | Un volumen se pierde con su equipo |
| Métricas, logs centrales y alertas | Alguien debe enterarse del fallo antes que los usuarios |
| Actualizaciones del sistema y de las imágenes | Las correcciones deben llegar en una fecha conocida |

## Ejemplos

Mide la interrupción de una actualización. El proyecto tiene la API y un cliente que la llama cinco veces por segundo e imprime una línea solo cuando cambia el resultado. `--force-recreate` reemplaza el contenedor, como lo haría una versión nueva:

```bash
cd practice/m08/beyond-one-machine/example
docker compose up --build --detach
docker compose up --detach --force-recreate api
docker compose logs client
```

## Resultados esperados

Tus tiempos serán distintos:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
```

Compose detiene el contenedor antiguo y después inicia el nuevo. En el intervalo, nadie responde. Esta API se inicia muy rápido; una más grande puede tardar muchos segundos.

## Errores comunes

Elegir Kubernetes porque lo usan las empresas grandes: responde antes las tres preguntas. Llamar "alta disponibilidad" a dos copias en un equipo: comparten el mismo disco y el mismo cable de energía. Construir la imagen en el servidor: el build puede fallar ahí o dar un resultado distinto. Tratar `restart: unless-stopped` como monitoreo: inicia el servicio otra vez y no avisa a nadie.

## Seguridad

No lleves el proyecto de esta guía a internet cambiando `127.0.0.1` por `0.0.0.0`: no tiene autenticación ni HTTPS. En producción, solo un punto de entrada preparado recibe el tráfico público, y nadie llega a la engine ni a la base de datos desde fuera.

## Actividad guiada

`--scale` crea una segunda copia de la API, y el cliente encuentra las dos por el mismo nombre. Predice si el cliente nota cada evento: la parada de una copia y una actualización de las dos. Espera unos cinco segundos después de cada comando que inicia algo:

```bash
docker compose up --detach --no-recreate --scale api=2
docker stop beyond-api-2
docker compose logs client
docker compose up --detach --no-recreate --scale api=2
docker compose up --detach --force-recreate --scale api=2 api
docker compose logs client
```

Después decide, para cada caso, si basta Compose en un equipo y nombra lo primero de la tabla que falta:

1. Un inventario de una tienda, usado de 9:00 a 18:00. La copia de seguridad está en el mismo disco.
2. Una API de pagos en varios países, a toda hora. Una parada de un minuto cuesta dinero.
3. Un informe interno que se ejecuta cada noche. La semana pasada falló durante cinco días, y nadie lo notó.

Compara con la [respuesta](../answers/README.es.md#más-allá-de-un-equipo), que también hace la limpieza.

## Resumen

Compose en un equipo es una buena opción cuando la carga cabe, las interrupciones cortas son aceptables y la restauración está probada. Un orquestador resuelve la pérdida de un equipo y las actualizaciones sin interrupción, a un precio. HTTPS, secretos, copias de seguridad, métricas y actualizaciones hacen falta en los dos casos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Diagnosticar un conjunto roto](../debugging-a-broken-stack/README.es.md)
