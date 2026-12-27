# Simulacro de entrevista Junior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (3 minutos)

Mientras estudiaba, trabajé con una pequeña API de inventario en Python. En mi equipo se ejecutaba con la versión 3.12, y un amigo tenía una más antigua, con la que fallaba. Escribí un Dockerfile con la imagen base correcta, y entonces la misma imagen se inició en los dos equipos. Lo que no resolvió fueron los datos. En mi primera versión, los artículos estaban en un archivo dentro del contenedor, y los perdí cuando reemplacé el contenedor para cambiar un puerto. Entonces pasé el archivo a un volumen con nombre. También aprendí que el volumen no es una copia de seguridad, porque sigue habiendo una sola copia.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cuenta un caso concreto, con un programa y su problema
- Explica qué dio el contenedor: la misma versión y los mismos archivos en cada equipo
- Menciona un límite, como los datos, sin tratar el contenedor como solución para todo
- Lo cuenta en menos de tres minutos

## Etapa 2: Conceptos (7 minutos)

Uno: el programa `docker` es solo el cliente y envía la petición a la engine. La engine busca la imagen entre las que ya tiene y, si falta, la descarga del registry que está en el nombre, normalmente Docker Hub. Después crea un contenedor, con su propia capa de escritura y su propia red, e inicia el proceso principal. Lo que el proceso escribe en la salida estándar llega a mi terminal. Cuando el proceso termina, el contenedor se detiene.

Dos: para los datos, un volumen con nombre, porque vive fuera del contenedor. Para los archivos temporales, un `tmpfs`, que está en memoria y desaparece al detenerlo. Para el archivo de configuración, un bind mount de solo lectura de ese único archivo, y no de toda la carpeta, porque el programa puede leer todo lo que yo monte.

Tres: sin la dirección, Docker publica el puerto en todas las direcciones del equipo, así que otras personas de la misma red pueden llamar al servicio. Con `127.0.0.1`, solo puede mi equipo. Un servicio de desarrollo muchas veces no tiene contraseña, así que lo abro a otros solo cuando de verdad hace falta.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Separa el cliente, la engine y el registry, en el orden correcto
- Relaciona la vida del contenedor con su proceso principal
- Elige un almacenamiento distinto para cada necesidad, con el motivo
- Dice quién puede llamar al servicio con y sin `127.0.0.1`

## Etapa 3: Revisión de un Dockerfile (9 minutos)

Sigo la vida de la imagen. `python:latest` puede ser otro Python el mes que viene, así que escribiría una versión con su digest, y la variante `slim`, porque este servicio no necesita un compilador.

`COPY . /srv` se lleva todo, también `.env`, que entonces llega a cualquiera que tenga la imagen. Yo copiaría solo los archivos que necesito y añadiría un `.dockerignore`. La misma línea va antes de `pip install`, así que cada cambio en el código instala todos los paquetes de nuevo. Copiaría primero `requirements.txt`, instalaría y copiaría el código después.

`ENV API_KEY` es el punto más grave: la clave se ve con `docker history` y `docker inspect`. La quitaría, se la daría al contenedor como un archivo en la ejecución y cambiaría la clave, porque la anterior ya se conoce.

`EXPOSE` es solo una anotación, y está bien. No hay `USER`, así que el programa se ejecuta como root; añadiría `USER 10001:10001`. La última línea está en la forma shell, así que el shell puede ser el PID 1 y el programa puede no recibir la señal de parada. Escribiría `CMD ["python", "returns.py"]`, y el programa también debería manejar SIGTERM. Si hoy puedo hacer una sola cosa, empiezo por la clave y por `.env`.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Encuentra al menos cuatro problemas y dice la consecuencia de cada uno
- Ve que la clave y `.env` quedan en la imagen, y que la clave debe cambiarse
- Explica el orden de `COPY` y `pip install` con la caché
- Propone las líneas corregidas, y no solo "esto es mala práctica"
- Dice qué va primero y no toca lo que está bien

## Etapa 4: El servicio no responde (7 minutos)

La primera salida dice que el contenedor está en ejecución, así que el programa no terminó. La columna de puertos muestra `7000/tcp`, sin una dirección del equipo. Eso es solo la anotación de `EXPOSE`: el puerto no se publicó. El log dice que el programa escucha en `0.0.0.0:7000`, así que dentro del contenedor todo está bien. La tercera dice que nadie acepta conexiones en el puerto 7000 del equipo, lo que coincide con la primera.

Entonces la causa es la falta de `--publish`. No puedo añadirlo a un contenedor que ya existe. Primero comprobaría con `docker diff` que no tiene un archivo que alguien necesite. Después lo eliminaría, crearía otro con `--publish 127.0.0.1:7000:7000` y repetiría el mismo `curl`.

Para evitar el problema la próxima vez, pondría el puerto en un archivo de Compose, para que nadie dependa de recordar la opción. Si el log dijera `127.0.0.1:7000`, publicar no bastaría, y yo cambiaría la dirección en la que escucha el programa.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Dice qué demuestra cada salida, antes de proponer un cambio
- Separa `EXPOSE` de un puerto publicado
- Sabe que el puerto se fija cuando se crea el contenedor
- Publica en `127.0.0.1` y repite la misma prueba al final

## Etapa 5: Tu primera semana (4 minutos)

Primero leo el README y los dos archivos, porque iniciar un proyecto ejecuta lo que ellos dicen. Busco los puertos, los volúmenes, las carpetas de mi equipo que se montan y las variables que debo completar. Después ejecuto `docker compose config --quiet`, que encuentra errores sin iniciar nada, y `docker compose up --build`. Si falla, ejecuto `docker compose ps --all` para ver qué servicio se detuvo, y leo primero el log de ese servicio. Me doy un límite de tiempo, por ejemplo media hora. Después pregunto, y llevo el comando, el mensaje y lo que ya intenté. Si faltaba un paso en el README, propongo la corrección, para que la próxima persona no pierda el mismo tiempo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Lee los archivos antes de ejecutarlos
- Tiene un orden: estado, log y solo entonces un cambio
- Pide ayuda a tiempo, con evidencias
- Deja el proyecto mejor para la próxima persona

**Lección:** [Cliente, engine y registry](../../../../modules/m00/client-and-engine/README.es.md), [Tu primer Dockerfile](../../../../modules/m02/first-dockerfile/README.es.md), [Revisar un Dockerfile](../../../../modules/m02/reviewing-a-dockerfile/README.es.md), [Volúmenes con nombre](../../../../modules/m03/named-volumes/README.es.md), [Publicar puertos](../../../../modules/m04/publishing-ports/README.es.md), [Comandos diarios de Compose](../../../../modules/m05/compose-commands/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
