# Varios servicios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir dos servicios, su red y su volumen en un archivo

## Prerrequisitos

[Comandos diarios de Compose](../compose-commands/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

En M04 creaste una red y conectaste contenedores a ella a mano. En Compose, lo describes en el archivo, y el nombre de cada servicio es también su nombre en la red.

- Si el archivo no tiene `networks`, Compose crea una, llamada `default`, y pone en ella todos los servicios. Todos pueden hablar.
- Si un servicio tiene su propia lista `networks`, entra solo en esas redes. Dos servicios necesitan al menos una en común.

Las redes y los volúmenes aparecen dos veces, con dos sentidos. Al final del archivo, declaras que existen. Dentro de un servicio, dices que ese servicio los usa y, para un volumen, también dónde.

Los servicios en la misma red no necesitan `ports` para hablar. `ports` solo abre un camino desde el equipo.

## Ejemplos

Este proyecto tiene la API de Stockyard y un pequeño programa, `report`, que pide el inventario a la API cada pocos segundos. Sin las opciones de seguridad, que son las mismas de las otras lecciones, el archivo dice:

```yaml
services:
  api:
    build: ../../../../stockyard
    image: stock-pair-api:1
    volumes:
      - data:/data

  report:
    build: ../report
    image: stock-pair-report:1

volumes:
  data:
```

El programa usa la dirección `http://api:8080/items`. Inicia los dos, espera unos cinco segundos y lee el log de un servicio:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml up --build --detach --wait
docker compose --file practice/m05/services-and-networks/example/compose.yaml ps
docker compose --file practice/m05/services-and-networks/example/compose.yaml logs report
docker network ls --filter name=stock-pair
docker volume ls --filter name=stock-pair
```

Después, elimina lo que creó el proyecto:

```bash
docker compose --file practice/m05/services-and-networks/example/compose.yaml down --volumes
docker image rm stock-pair-api:1 stock-pair-report:1
```

## Resultados esperados

Sin algunas columnas:

```text
SERVICE   STATUS                   PORTS
api       Up 5 seconds (healthy)   8080/tcp
report    Up 5 seconds

report-1  | no answer: <urlopen error [Errno 111] Connection refused>
report-1  | items: 0
report-1  | items: 0

NAME                 DRIVER    SCOPE
stock-pair_default   bridge    local

DRIVER    VOLUME NAME
local     stock-pair_data
```

La primera línea del log puede faltar. Aparece cuando `report` pregunta antes de que la API esté lista, y este programa lo intenta otra vez. La próxima lección trata de esto. Ningún puerto del equipo está en uso: `8080/tcp` es solo la información de `EXPOSE`.

## Errores comunes

Usar `localhost` para llegar a otro servicio: dentro de `report`, es el propio `report`; usa el nombre `api`. Agregar `networks` a solo uno de los servicios: ese servicio sale de la red `default`, y los nombres dejan de funcionar. Usar el puerto del equipo entre servicios: usan el puerto del contenedor, aquí 8080.

## Seguridad

Publica solo los servicios que una persona o un programa del equipo debe llamar. Un servicio que usan solo otros servicios no debe tener `ports`. Cuando un servicio no necesita hablar con otro, las redes separadas lo dicen en el archivo.

## Actividad guiada

En `practice/m05/services-and-networks/start/compose.yaml`, los dos programas son correctos, pero el informe nunca recibe el inventario y la API nunca queda sana. Dibuja los dos servicios, sus redes y el volumen. Marca lo que está mal y predice el mensaje en el log de `report`. Después, ejecuta:

```bash
python practice/check.py m05/services-and-networks
```

```text
Checking practice/m05/services-and-networks/start/compose.yaml
problem: report: this service must not publish a port
problem: api: no volume at /data
problem: report: networks are office, not stock
Result: 3 problem(s).
```

Corrige el archivo y ejecuta el verificador con `--run`: inicia los dos servicios y llama a la API desde dentro de `report`. Compara con la [respuesta](../answers/README.es.md#varios-servicios).

## Resumen

Un archivo describe los servicios, las redes que los unen y los volúmenes que guardan sus datos. Los servicios se encuentran por su nombre cuando comparten una red, y `ports` es solo para el equipo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comandos diarios de Compose](../compose-commands/README.es.md) · [Siguiente: Orden de inicio y disponibilidad](../startup-order/README.es.md)
