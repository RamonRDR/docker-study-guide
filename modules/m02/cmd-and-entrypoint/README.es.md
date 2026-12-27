# CMD y ENTRYPOINT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Predecir qué comando ejecuta un contenedor según CMD, ENTRYPOINT y sus argumentos

## Prerrequisitos

[Instalar dependencias de Python](../python-dependencies/README.es.md).

## Conceptos

`ENTRYPOINT` y `CMD` son dos listas que Docker une para formar el comando del contenedor. Lo que escribes después del nombre de la imagen en `docker run` reemplaza `CMD`, nunca `ENTRYPOINT`.

| La imagen tiene | `docker run image` ejecuta | `docker run image X` ejecuta |
|---|---|---|
| Solo `CMD ["A", "B"]` | `A B` | `X` |
| `ENTRYPOINT ["E"]` y `CMD ["B"]` | `E B` | `E X` |

Usa solo `CMD` para un servicio, como una API: es fácil reemplazarlo cuando quieres mirar por dentro. Usa `ENTRYPOINT` con `CMD` para una herramienta que siempre ejecuta el mismo programa y recibe argumentos diferentes.

Los dos aceptan dos formas. La forma exec es una lista en JSON, `["python", "show.py"]`, y ejecuta el programa directamente. La forma shell es texto simple, `python show.py`, y lo ejecuta mediante `/bin/sh -c`. Prefiere la forma exec; la próxima lección muestra otro motivo.

## Ejemplos

El ejemplo imprime los argumentos que recibió. Su Dockerfile termina con:

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

```bash
docker build --tag which-command:1 practice/m02/cmd-and-entrypoint/example
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" which-command:1
docker run --rm --cap-drop ALL which-command:1
docker run --rm --cap-drop ALL which-command:1 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL which-command:1 python --version
docker run --rm --cap-drop ALL --entrypoint python which-command:1 --version
```

## Resultados esperados

```text
["python","show.py"] ["BOLT-M8"]
arguments: ['BOLT-M8']
arguments: ['NUT-M8', 'WASHER-M8']
arguments: ['python', '--version']
Python 3.12.16
```

La cuarta línea es la sorpresa: `python --version` no mostró la versión de Python. Se convirtió en dos argumentos de `show.py`. Para reemplazar el programa, usa `--entrypoint`, que va antes del nombre de la imagen y también descarta el `CMD`.

## Errores comunes

Escribir dos líneas `CMD`: solo vale la última. Usar comillas simples en la lista, `['python']`: no es JSON válido, así que Docker trata la línea como texto de shell. Usar la forma shell en `ENTRYPOINT`: el shell ignora el `CMD` y los argumentos de `docker run`.

## Seguridad

Quien puede ejecutar la imagen también puede cambiar su comando, con argumentos o con `--entrypoint`. Un `ENTRYPOINT` es una comodidad, no una protección. Lo que limita al contenedor son el usuario, los permisos y lo que conectas a él.

## Actividad guiada

`label.py` imprime una etiqueta de estante para cada código que recibe. El Dockerfile en `practice/m02/cmd-and-entrypoint/start` tiene solo este comando:

```dockerfile
CMD ["python", "label.py", "SAMPLE"]
```

Predice qué hace cada `docker run` y después prueba:

```bash
docker build --tag shelf-label:1 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:1
docker run --rm --cap-drop ALL shelf-label:1 NUT-M8
python practice/check.py m02/cmd-and-entrypoint
```

El último comando muestra:

```text
Checking practice/m02/cmd-and-entrypoint/start/Dockerfile
problem: missing instruction: ENTRYPOINT ["python", "label.py"]
problem: missing instruction: CMD ["SAMPLE"]
problem: remove this instruction: CMD ["python", "label.py", "SAMPLE"]
Result: 3 problem(s).
```

Corrige el Dockerfile para que `docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8` imprima dos etiquetas, y una ejecución sin argumentos imprima una muestra. Compara con la [respuesta](../answers/README.es.md#cmd-y-entrypoint).

## Resumen

El comando es `ENTRYPOINT` más `CMD`, y los argumentos de `docker run` reemplazan solo el `CMD`. Usa la forma exec en los dos, y `--entrypoint` cuando de verdad necesites otro programa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Instalar dependencias de Python](../python-dependencies/README.es.md) · [Siguiente: Señales y PID 1](../signals-and-pid-one/README.es.md)
