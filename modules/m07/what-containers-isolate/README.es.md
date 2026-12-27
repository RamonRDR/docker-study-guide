# Qué aíslan los contenedores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar los límites del aislamiento de los contenedores y por qué el acceso a la engine da tanto poder

## Prerrequisitos

[Un entorno reproducible](../../m06/reproducible-environment/README.es.md), con la imagen `practice-python:3.12` disponible.

## Conceptos

Un contenedor es un proceso normal del equipo Linux, con una vista limitada. El kernel crea esa vista con namespaces: cada uno separa un tipo de cosa, como la lista de procesos o la red. Lo que no tiene un namespace propio se comparte.

| Separado en cada contenedor | Compartido de forma predeterminada |
|---|---|
| Los archivos de la imagen y la capa de escritura | El kernel, y cualquier fallo en él |
| La lista de procesos | Memoria y CPU, hasta que definas un límite |
| La red | El reloj |
| El nombre del host | Los números de los usuarios: 0 dentro es 0 fuera |

Entonces, el aislamiento tiene dos puntos débiles. Uno es el kernel. El otro es la engine, que se ejecuta como root y hace lo que le piden. Quien puede darle órdenes puede iniciar un contenedor que ve todos los archivos del equipo, como root. No hace falta ninguna contraseña. Por eso, el acceso a la engine vale tanto como el acceso al equipo.

Dos opciones cambian parte de esto: los [namespaces de usuario](https://docs.docker.com/engine/security/userns-remap/), que dan otros números de usuario a los contenedores, y el [modo rootless](https://docs.docker.com/engine/security/rootless/), en el que la propia engine se ejecuta sin root. Ninguna es la opción predeterminada de Docker Engine en diciembre de 2026.

## Ejemplos

Inicia dos contenedores que solo duermen durante cinco minutos:

```bash
docker run --detach --name isolate-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
docker run --detach --name isolate-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(300)"
```

Linux muestra los namespaces de un proceso en `/proc/self/ns`, cada uno con un número. Lee cuatro de ellos en cada contenedor:

```bash
docker exec isolate-a python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
docker exec isolate-b python -c "import os; [print(os.readlink('/proc/self/ns/' + n)) for n in ('pid', 'net', 'mnt', 'user')]"
```

## Resultados esperados

Tus números son distintos. Compara los dos grupos:

```text
pid:[4026532358]
net:[4026532408]
mnt:[4026532355]
user:[4026531837]

pid:[4026532461]
net:[4026532462]
mnt:[4026532458]
user:[4026531837]
```

Los procesos, la red y los archivos montados tienen números distintos, así que están separados. Los usuarios tienen el mismo número, así que los dos contenedores los comparten, también con el equipo.

## Errores comunes

Decir "está en un contenedor, así que es seguro": pregunta qué se comparte y qué se conectó. Creer que Docker Desktop elimina el problema: su máquina virtual separa los contenedores de Windows o macOS, pero ellos siguen compartiendo el kernel de esa máquina, y las carpetas que compartes siguen siendo accesibles. Pensar que un socket montado como solo lectura es inofensivo: el archivo no se puede reemplazar, pero la engine sigue aceptando toda orden que llega por él.

## Seguridad

La engine recibe sus órdenes por un archivo, el socket. Nunca lo montes en un contenedor, nunca inicies un contenedor en modo privilegiado para resolver un error y nunca publiques la engine en un puerto de red. La [página sobre la seguridad de la engine](https://docs.docker.com/engine/security/) dice que solo usuarios de confianza deben controlarla.

## Actividad guiada

Antes de ejecutar estos comandos, escribe para cada par si los dos contenedores dan la misma respuesta, casi la misma o una distinta:

```bash
docker exec isolate-a hostname
docker exec isolate-b hostname
docker exec isolate-a cat /proc/uptime
docker exec isolate-b cat /proc/uptime
docker exec isolate-a head -n 1 /proc/meminfo
docker exec isolate-b head -n 1 /proc/meminfo
docker rm --force isolate-a isolate-b
```

Después, decide, en una o dos frases, qué responderías a cada solicitud:

1. Una persona del equipo quiere entrar en el grupo `docker` de un servidor compartido, "solo para leer logs".
2. Una herramienta de monitoreo pide el socket de la engine, "como solo lectura".
3. Necesitas ejecutar el programa de una persona desconocida, y "solo" usa la CPU.

Compara con la [respuesta](../answers/README.es.md#qué-aíslan-los-contenedores).

## Resumen

Los namespaces separan los archivos, los procesos y la red. El kernel, el reloj, los recursos sin límite y los números de los usuarios se comparten. Quien controla la engine controla el equipo, así que da ese acceso como darías el de root.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Ejecutar sin root](../running-without-root/README.es.md)
