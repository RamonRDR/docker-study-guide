# Datos que desaparecen

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mostrar qué datos se pierden al eliminar un contenedor y cuáles sobreviven a una parada

## Prerrequisitos

[Tiempo de build y de ejecución](../build-args-and-runtime/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

Las capas de una imagen nunca cambian. Cuando se crea un contenedor, Docker agrega encima una capa vacía propia, la capa de escritura. Todo archivo que el programa crea o cambia va allí, salvo que montes otra cosa en esa ruta.

Esa capa vive exactamente lo mismo que el contenedor:

| Qué ocurre | La capa de escritura |
|---|---|
| El programa termina, o `docker stop` | Se queda |
| `docker start` o `docker restart` | Se usa otra vez |
| `docker rm`, o el final de un contenedor con `--rm` | Se borra |
| Otro contenedor de la misma imagen | Tiene la suya, que empieza vacía |

Esto importa porque reemplazar contenedores es normal. Una nueva versión de la imagen, otra variable u otro puerto exige un contenedor nuevo, y la capa antigua no va con él.

## Ejemplos

Este programa agrega un pedido a un archivo y dice cuántos tiene el archivo. Crea el contenedor, inicia el mismo contenedor de nuevo y lista lo que cambió en sus archivos:

```bash
docker run --name orders-old --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
docker start --attach orders-old
docker diff orders-old
```

Conserva el contenedor para la actividad.

## Resultados esperados

El segundo inicio encuentra el archivo del primero:

```text
orders: 1
orders: 2
```

`docker diff` confirma dónde está el archivo, en la capa de este contenedor:

```text
C /tmp
A /tmp/orders.txt
```

## Errores comunes

Probar solo con `docker restart` y concluir que los datos están seguros: la pérdida aparece cuando se reemplaza el contenedor. Usar `--rm` en un contenedor cuyos archivos quieres leer después. Buscar en la imagen un archivo que escribió el contenedor: la imagen no cambió.

## Seguridad

`docker rm` no pregunta por los datos. Antes de eliminar un contenedor que trabajó un tiempo, ejecuta `docker diff`. Si hay un archivo que necesitas, `docker cp` lo copia fuera, incluso de un contenedor detenido.

## Actividad guiada

Los pedidos de `orders-old` existen solo en su capa de escritura, y el equipo necesita el contenedor de nuevo con la variable `SHOP=north`. Una variable se fija cuando se crea el contenedor, así que hay que reemplazar `orders-old`. El camino obvio es este. Predice el número que imprime y ejecútalo:

```bash
docker run --name orders-new --user 10001 --cap-drop ALL --env SHOP=north practice-python:3.12 python -c "f = open('/tmp/orders.txt', 'a+'); f.write('order\n'); f.seek(0); print('orders:', len(f.readlines()))"
```

Todavía no se perdió nada, porque `orders-old` sigue existiendo. Elimina solo `orders-new` y escribe los pasos que lo crean de nuevo con los pedidos anteriores dentro. Necesitas `docker create`, `docker cp` y `docker start`. ¿Qué comando habría hecho definitiva la pérdida? Compara con la [respuesta](../answers/README.es.md#datos-que-desaparecen).

## Resumen

Los archivos escritos dentro de un contenedor sobreviven a una parada y a un nuevo inicio, y desaparecen con el contenedor. Como los contenedores se reemplazan a menudo, los datos importantes necesitan un lugar fuera de ellos. La próxima lección muestra ese lugar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tiempo de build y de ejecución](../build-args-and-runtime/README.es.md) · [Siguiente: Volúmenes con nombre](../named-volumes/README.es.md)
