# Revisar un Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar defectos de orden, versión, usuario y comando en un Dockerfile y justificar cada corrección

## Prerrequisitos

[Comprobaciones de salud](../healthcheck/README.es.md).

## Conceptos

Un Dockerfile que se construye no está terminado. Revísalo en el orden de su vida, con una pregunta para cada punto:

| Punto | Pregunta | Señal de defecto |
|---|---|---|
| Base | ¿Será la misma imagen el próximo mes? | Sin digest, o `latest` |
| Archivos | ¿Entra solo lo necesario? | `COPY . .` sin un `.dockerignore` cuidadoso |
| Orden | ¿Un cambio de código repite trabajo lento? | Código copiado antes del paso lento |
| Usuario | ¿Quién ejecuta el programa? | Sin `USER`, o root al final |
| Comando | ¿El programa recibe la señal de parada? | `CMD` como texto simple |
| Salud | ¿La comprobación puede fallar? | Una comprobación que no pregunta al servicio |

Un buen comentario de revisión tiene tres partes: la línea, la consecuencia y la corrección. "Mala práctica" no es una consecuencia. "`docker stop` espera 10 segundos y mata el programa" sí lo es.

## Ejemplos

Algunos defectos solo aparecen cuando el contenedor se ejecuta. Este servicio se construyó con el archivo que vas a revisar:

```bash
docker build --tag supplier-service:1 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-1 --cap-drop ALL supplier-service:1
docker exec review-1 id
docker inspect --format "{{.Path}} {{json .Args}}" review-1
docker stop review-1
docker inspect --format "{{.State.ExitCode}}" review-1
docker rm review-1
```

## Resultados esperados

El build funciona y da una advertencia, `JSONArgsRecommended`, sobre el `CMD`. El contenedor también funciona e incluso queda sano. Pero:

```text
uid=0(root) gid=0(root) groups=0(root)
/bin/sh ["-c","python service.py"]
137
```

El programa se ejecuta como root, hay un shell en el comando, y la parada tardó 10 segundos y terminó a la fuerza. El constructor avisó sobre uno de los defectos; los demás necesitan una persona que lea.

## Errores comunes

Aprobar porque "se construye y responde": el ejemplo hacía las dos cosas. Pedir cambios de gusto junto con defectos reales: quien lo escribió no sabe qué importa. Resolver "permission denied" con root: en su lugar, averigua qué archivo necesita qué dueño; M03 muestra cómo.

## Seguridad

Lee con especial cuidado las líneas `RUN` que descargan algo: ¿de dónde, con qué comprobación y ejecutado por quién? Una línea que envía un archivo de internet directo a un shell le da a un desconocido el control del build.

## Actividad guiada

Revisa `practice/m02/reviewing-a-dockerfile/start/Dockerfile`. Primero, sin el verificador, escribe un comentario para cada defecto, con la línea, la consecuencia y la corrección. Son cuatro temas: el orden, la versión fijada, el usuario y el comando. Después, mira si los encontraste todos:

```bash
python practice/check.py m02/reviewing-a-dockerfile
```

```text
Checking practice/m02/reviewing-a-dockerfile/start/Dockerfile
problem: FROM without tag and digest: python:3.12-slim
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: remove this instruction: USER root
problem: wrong order: RUN python load.py must come before COPY service.py ./
Result: 5 problem(s).
```

Corrige el archivo hasta que el verificador lo acepte con `--run`. Después, explica por qué `USER 10001:10001` no puede ir simplemente al principio, antes de `RUN python load.py`. Compara con la [respuesta](../answers/README.es.md#revisar-un-dockerfile).

## Resumen

Revisa la base, los archivos, el orden, el usuario, el comando y la comprobación de salud. Explica cada comentario por su consecuencia y prueba el contenedor: algunos defectos no aparecen en el build.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comprobaciones de salud](../healthcheck/README.es.md)
