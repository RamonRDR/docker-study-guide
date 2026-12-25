# M00: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Por qué contenedores

1. La resuelve. La imagen lleva Python 3.12, sea cual sea la versión del equipo.
2. No la resuelve. El mismo código incorrecto da el mismo total incorrecto en todas partes.
3. Ayuda en parte, y no lo suficiente. El kernel se comparte, así que "sin ningún riesgo" es falso.
4. La resuelve. Cada base de datos tiene sus propios archivos y su propia red, siempre que publiquen puertos distintos.
5. No la resuelve. Ni un contenedor ni un volumen son una copia de seguridad.

[Volver a la lección](../why-containers/README.es.md)

## Instalar Docker con seguridad

1. Docker Desktop. El uso personal es gratuito. Comprueba la versión de Windows, la virtualización y la memoria.
2. Docker Engine desde el repositorio oficial. Comprueba si hay paquetes en conflicto y decide entre `sudo` y el grupo `docker` sabiendo lo que permite el grupo.
3. Pregunta antes a la empresa. Con más de 250 empleados, el uso profesional de Docker Desktop exige una suscripción de pago, y el equipo del trabajo tiene sus propias reglas.

La prueba es la línea `Version` dentro de Server y también la respuesta de `docker info`, que viene de la engine. `docker compose version` solo demuestra que el plugin existe.

[Volver a la lección](../installing-docker/README.es.md)

## Cliente, engine y registry

1. Solo el cliente. La versión pertenece al propio programa, así que funciona sin engine.
2. Solo el cliente, y falla: "Cannot connect to the Docker daemon at tcp://127.0.0.1:1". El cliente da el error, porque ninguna engine respondió.
3. Cliente y engine. La lista viene de las imágenes que guarda la engine.
4. Cliente y engine, y falla: "Error response from daemon: No such image: practice-python:9". La engine da el error. No se consultó el registry, por `--pull never`.

[Volver a la lección](../client-and-engine/README.es.md)

## Tu primer contenedor

- `two` imprime `2` y termina con el código 0. El programa hizo su trabajo.
- `zero` imprime un `ZeroDivisionError` y termina con el código 1. Python se detuvo por el error, y el contenedor se detuvo con él.
- `pause` no imprime nada. Durante los 20 segundos, `docker ps` lo muestra como `Up`. Después termina la espera, y también el contenedor, con el código 0.

La causa siempre es la misma, el proceso principal terminó. El código dice si terminó bien.

[Volver a la lección](../first-container/README.es.md)

## El proyecto Stockyard

Las líneas que faltan son `COPY app ./app` y `USER 10001:10001`. La solución comentada es [este Dockerfile](../../../practice/m00/the-stockyard-project/answer/Dockerfile).

- Sin `COPY`, la imagen se construye, pero no tiene el programa. El contenedor se detendría enseguida con "No module named 'app'".
- Sin `USER`, la imagen se construye y `docker run` inicia la API normalmente, y ese es el peligro: el programa se ejecuta como root, y nada te avisa.

`USER` va después de `RUN mkdir`, porque crear una carpeta en la raíz del sistema exige root. El verificador acepta `COPY` en cualquier posición de la etapa final; la solución muestra el orden habitual.

[Volver a la lección](../the-stockyard-project/README.es.md)

## Ejecutar Stockyard

La línea era `"${STOCKYARD_PORT:-8080}:8000"`. La correcta es:

```yaml
- "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

- El último número es el puerto del contenedor. Nada escucha en el 8000, así que la llamada no tiene respuesta, aunque el servicio esté sano.
- Sin una dirección al principio, Docker escucha en todas las direcciones del equipo. `127.0.0.1` lo limita a este equipo.

`${STOCKYARD_PORT:-8080}` significa: usa la variable o, si no está definida, 8080. El archivo completo está [aquí](../../../practice/m00/running-stockyard/answer/compose.yaml).

[Volver a la lección](../running-stockyard/README.es.md)

## Lo que queda atrás

El primer intento falla con "volume is in use", aunque el contenedor ya se detuvo. Un contenedor detenido conserva su conexión con el volumen. El orden correcto es:

```bash
docker rm practice-left
docker volume rm practice-notes
docker ps --all --filter name=practice-left
docker volume ls --filter name=practice-notes
```

La prueba está en los dos últimos comandos: los dos muestran solo el encabezado. La imagen `practice-python:3.12` se queda, porque los próximos módulos la usan.

[Volver a la lección](../daily-cleanup/README.es.md)
