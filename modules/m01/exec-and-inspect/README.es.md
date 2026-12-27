# Mirar por dentro

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar exec e inspect para responder una pregunta sobre un contenedor en ejecución sin cambiarlo

## Prerrequisitos

[Primer y segundo plano](../foreground-and-detached/README.es.md).

## Conceptos

Para responder una pregunta sobre un contenedor en ejecución, primero decide quién sabe la respuesta:

- La **engine** sabe cómo se creó el contenedor y su estado: comando, usuario, puertos, hora de inicio, código de salida. `docker inspect` lee ese registro. También funciona con contenedores detenidos y no ejecuta nada dentro de ellos.
- El **interior del contenedor** sabe cuáles son sus archivos y qué ven los programas. `docker exec` inicia un proceso más allí, junto al principal. Necesita un contenedor en ejecución.

`docker inspect` solo lee. `docker exec` hace lo que hace su comando: `ls` lee, pero un comando que escribe cambia el contenedor. Úsalo para mirar, no para reparar. Una reparación hecha allí se pierde con el contenedor, y nadie puede repetirla.

## Ejemplos

Inicia un pequeño servidor web en segundo plano. No se publica ningún puerto, así que en esta lección solo se puede llamar desde el interior del contenedor:

```bash
docker run --detach --name shelf-web --workdir /srv --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000
```

Pregunta a la engine el comando y los permisos retirados, y pregunta al interior cuál es el usuario de un proceso:

```bash
docker inspect --format "{{json .Config.Cmd}}" shelf-web
docker inspect --format "{{json .HostConfig.CapDrop}}" shelf-web
docker exec shelf-web id
docker diff shelf-web
```

Sin `--format`, `docker inspect` imprime todo en JSON. Léelo una vez para encontrar los nombres de los campos y después pide solo uno.

## Resultados esperados

```text
["python","-m","http.server","8000"]
["ALL"]
uid=10001 gid=0(root) groups=0(root)
```

El proceso iniciado por `docker exec` usa el mismo usuario que el contenedor. El grupo sigue siendo el de root, porque el comando eligió solo el usuario; M03 vuelve a esto. `docker diff` no imprime nada: mirar no cambió ningún archivo.

## Errores comunes

"container ... is not running": `docker exec` necesita el proceso principal vivo; para un contenedor detenido, usa `docker logs` y `docker inspect`. "executable file not found": las imágenes pequeñas no tienen todas las herramientas, como `curl` o `ps`; muchas veces Python puede hacer lo mismo. Pensar que `exit` en un shell abierto con `docker exec` detiene el contenedor: solo termina ese proceso adicional.

## Seguridad

La salida completa de `docker inspect` incluye las variables de entorno, donde los proyectos suelen poner contraseñas. Léela antes de pegarla en un chat o en un issue. No uses `docker exec --user 0` por costumbre: entra como root, aunque el contenedor se ejecute con un usuario normal.

## Actividad guiada

Con `shelf-web` todavía en ejecución, elige `inspect` o `exec` para cada pregunta, y escribe el comando antes de probarlo:

1. ¿Cuándo se inició el contenedor?
2. ¿Qué versión de Python tiene?
3. ¿En qué carpeta se inicia su comando?
4. ¿El servidor responde en el puerto 8000, visto desde dentro?

Demuestra con `docker diff` que no cambiaste nada. Después predice qué muestra la última línea de abajo:

```bash
docker exec shelf-web python -c "open('/tmp/fix.txt', 'w').write('x')"
docker diff shelf-web
```

Compara con la [respuesta](../answers/README.es.md#mirar-por-dentro), que también elimina el contenedor.

## Resumen

Pregunta a la engine con `docker inspect` sobre ajustes y estado. Pregunta al interior con `docker exec` sobre archivos y comportamiento, con comandos que solo leen. `docker diff` muestra si dejaste algo atrás.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Primer y segundo plano](../foreground-and-detached/README.es.md) · [Siguiente: Capas de la imagen](../layers/README.es.md)
