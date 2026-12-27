# Quiz Junior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** b) Sigue fallando, porque el contenedor usa el kernel del servidor

Sigue fallando. La imagen trae los archivos de la distribución, y el contenedor usa el kernel del servidor. La función pediría otro equipo, o una máquina virtual, con un kernel más nuevo. No es cuestión de permisos: un contenedor sin límites encontraría el mismo kernel antiguo.

**Lección:** [Por qué contenedores](../../../modules/m00/why-containers/README.es.md)

## Pregunta 2

**Respuesta:** c) 215 MB, porque solo las capas de escritura son separadas

Los tres contenedores leen los mismos 200 MB de la imagen, que existe una sola vez. Solo las capas de escritura son separadas, así que sumas 5 MB por cada una: 215 MB. Un contenedor no es una copia completa de la imagen, por eso 615 MB es demasiado. Los archivos tampoco van a la imagen ni a una capa común, así que los tres cuentan.

**Lección:** [Imagen y contenedor](../../../modules/m01/image-and-container/README.es.md), [Capas de la imagen](../../../modules/m01/layers/README.es.md)

## Pregunta 3

**Respuesta:** Verdadero

El archivo está en la capa de escritura, que vive mientras exista el contenedor. Detener termina el proceso y no elimina nada. Lo que borra el archivo es `docker rm`, y un contenedor nuevo de la misma imagen no lo tendría. La respuesta sería otra con un `tmpfs` en `/tmp`, que se vacía en cada parada.

**Lección:** [Datos que desaparecen](../../../modules/m03/ephemeral-data/README.es.md), [Ciclo de vida del contenedor](../../../modules/m01/container-lifecycle/README.es.md)

## Pregunta 4

**Respuesta:** `order shipped today`

Lo que va después del nombre de la imagen reemplaza el `CMD` y se añade al `ENTRYPOINT`. Así, `pending` desaparece, y el contenedor ejecuta `echo order shipped today`. Sin argumentos, mostraría `order pending`.

**Lección:** [CMD y ENTRYPOINT](../../../modules/m02/cmd-and-entrypoint/README.es.md)

## Pregunta 5

**Respuesta:** a) Los dos muestran el lunes, el día en que se construyó la imagen

`RUN` actúa una vez, durante el build, y su resultado queda guardado en la imagen. `CMD` actúa en cada inicio, pero aquí solo muestra el archivo guardado, así que los dos contenedores muestran el lunes. Para ver el día actual, el propio `date` tendría que ser el comando del contenedor.

**Lección:** [Tu primer Dockerfile](../../../modules/m02/first-dockerfile/README.es.md)

## Pregunta 6

**Respuesta:** d) `http://127.0.0.1:9000`

En `127.0.0.1:9000:5000`, las partes son la dirección del equipo, el puerto del equipo y el puerto del contenedor. El navegador está en el equipo, así que usa 9000. El puerto 5000 solo existe dentro del contenedor. El nombre `desk` funciona para otros contenedores del proyecto, no para el navegador.

**Lección:** [Publicar puertos](../../../modules/m04/publishing-ports/README.es.md), [Ejecutar Stockyard](../../../modules/m00/running-stockyard/README.es.md)

## Pregunta 7

**Respuesta:** b) `docker compose down`

`docker compose down` elimina los contenedores y las redes de este proyecto y conserva las imágenes y los volúmenes con nombre. `docker compose stop` termina los procesos, pero no elimina nada. Con `--volumes`, también se borrarían los datos. `docker system prune` alcanzaría los contenedores detenidos de todos los demás proyectos del equipo.

**Lección:** [Comandos diarios de Compose](../../../modules/m05/compose-commands/README.es.md), [Lo que queda atrás](../../../modules/m00/daily-cleanup/README.es.md)

## Pregunta 8

**Respuesta:** `depot_stock`

Compose une el nombre del proyecto, `depot`, y el nombre del volumen en el archivo, `stock`, con un guion bajo. Esto mantiene separados los datos de dos proyectos, aunque los dos llamen `stock` a su volumen. El nombre del servicio no participa.

**Lección:** [Tu primer archivo Compose](../../../modules/m05/first-compose-file/README.es.md), [Volúmenes con nombre](../../../modules/m03/named-volumes/README.es.md)

## Pregunta 9

**Respuesta:** d) El archivo nuevo, porque los dos contenedores ven la misma carpeta

Un volumen con nombre es una sola carpeta que mantiene la engine, y los dos contenedores ven esa misma carpeta. El archivo aparece de inmediato, sin reiniciar. Los contenedores no reciben una copia propia: solo la capa de escritura es privada. La engine tampoco reserva el volumen para un contenedor, así que los programas deben acordar quién escribe qué.

**Lección:** [Volúmenes con nombre](../../../modules/m03/named-volumes/README.es.md)

## Pregunta 10

**Respuesta:** Falso

El cliente solo envía peticiones y muestra respuestas. Las imágenes, los contenedores, las redes y los volúmenes pertenecen a la engine, así que el comando falla con "Cannot connect to the Docker daemon". Las imágenes no se perdieron: vuelven a aparecer cuando la engine se inicia. Un comando como `docker --version` funciona sin la engine, porque solo pregunta al cliente.

**Lección:** [Cliente, engine y registry](../../../modules/m00/client-and-engine/README.es.md)

## Pregunta 11

**Respuesta:** a) Ejecutar `docker logs night-labels`, porque esa tarea informó de un error

El código 1 dice que el programa de `night-labels` informó de un error, y su mensaje está en el log, que se conserva mientras exista el contenedor. `night-import` terminó con 0, así que estar detenido es su final normal. `docker exec` necesita un contenedor en ejecución. Eliminar el contenedor borraría el log antes de que lo leas.

**Lección:** [Códigos de salida y estados](../../../modules/m08/exit-codes-and-states/README.es.md), [Primer y segundo plano](../../../modules/m01/foreground-and-detached/README.es.md)

## Pregunta 12

**Respuesta:** c) Incorrecto: es el usuario 0 en los dos lados, con una vista limitada

Los números de los usuarios son los mismos del equipo, y root es el número 0 en los dos lados. El contenedor limita lo que ese usuario ve y puede pedir, así que no controla el equipo desde el inicio. Pero, si el aislamiento falla, el programa llega con el número 0. Un usuario normal, como `USER 10001:10001`, reduce lo que puede hacer el mismo fallo.

**Lección:** [Qué aíslan los contenedores](../../../modules/m07/what-containers-isolate/README.es.md), [Ejecutar sin root](../../../modules/m07/running-without-root/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
