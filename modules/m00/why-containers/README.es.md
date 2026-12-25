# Por qué contenedores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué problemas resuelve un contenedor, cuáles no y en qué se diferencia de una máquina virtual

## Prerrequisitos

Ejecutar comandos en una terminal y leer Python sencillo. No hace falta instalar nada para esta lección.

## Conceptos

Un programa depende de más que su código: una versión del lenguaje, bibliotecas, archivos del sistema y configuración. Cuando dos equipos difieren en uno de estos puntos, el mismo código puede funcionar en uno y fallar en el otro.

Un contenedor es un proceso que se ejecuta con su propia vista del sistema: sus propios archivos, su propia red y su propia lista de procesos. Los archivos vienen de una imagen, un paquete que puedes copiar a otro equipo sin cambios.

Una máquina virtual va más allá: ejecuta un sistema operativo completo, con su propio kernel, la parte central que controla la memoria, los procesos y los dispositivos. Los contenedores de una misma engine comparten un solo kernel.

| Pregunta | Contenedor | Máquina virtual |
|---|---|---|
| ¿Qué se inicia? | Un proceso | Un sistema operativo |
| ¿Qué kernel? | El de la engine, compartido | El suyo |
| ¿Qué tan fuerte es el aislamiento? | Menor, porque el kernel se comparte | Mayor |

Un contenedor no corrige un error en el código, no hace copias de seguridad de los datos, no acelera un programa y no es una barrera de seguridad completa.

## Ejemplos

Instalarás Docker en la próxima lección. Por ahora, lee estos comandos. Los dos primeros preguntan cuál es el sistema y el kernel dentro de un contenedor, y el último pregunta el kernel del equipo Linux que ejecuta la engine. Las opciones antes del nombre de la imagen se explican en la tercera lección.

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 head -n 1 /etc/os-release
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 uname -r
uname -r
```

## Resultados esperados

En el equipo Linux usado para escribir esta lección:

```text
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
6.18.44-fc-v5705
6.18.44-fc-v5705
```

Los archivos son de Debian, porque la imagen se basa en él. El kernel es el mismo dentro y fuera, porque solo hay uno. En Windows y macOS, Docker Desktop ejecuta una pequeña máquina virtual Linux, y los contenedores comparten el kernel de esa máquina.

## Errores comunes

Llamar máquina virtual pequeña a un contenedor: no tiene kernel propio. Esperar que los datos escritos dentro de un contenedor sigan después de eliminarlo: eso exige un volumen, tema de otro módulo. Usar un contenedor para ocultar que falta un número de versión: la imagen también debe decir qué versión usa.

## Seguridad

No ejecutes código en el que no confías solo porque está en un contenedor. Un fallo en el kernel compartido, o un contenedor iniciado con demasiados permisos, puede alcanzar el equipo.

## Actividad guiada

Para cada situación, responde: ¿un contenedor la resuelve, ayuda en parte o no la resuelve? Escribe una frase que explique por qué.

1. La API necesita Python 3.12, y una compañera solo tiene Python 3.9.
2. La API suma dos cantidades y da un total incorrecto.
3. Quieres abrir un programa sospechoso sin ningún riesgo.
4. Dos proyectos necesitan versiones distintas de la misma base de datos en un equipo.
5. El disco falló, y los datos del inventario se perdieron.

Compara con la [respuesta](../answers/README.es.md#por-qué-contenedores).

## Resumen

Un contenedor es un proceso con archivos, red y lista de procesos propios, creado a partir de una imagen. Hace que el entorno viaje con el programa. Como comparte el kernel, es más ligero que una máquina virtual y aísla menos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Instalar Docker con seguridad](../installing-docker/README.es.md)
