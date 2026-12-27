# Revisión de seguridad de contenedores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar una imagen y un archivo Compose por riesgo y ordenar las correcciones

## Prerrequisitos

[Actualizar imágenes fijadas](../updating-images/README.es.md), y la terminal en la carpeta principal del repositorio.

## Conceptos

Una revisión que enumera veinte defectos sin un orden no ayuda: quien escribió repara primero los fáciles. Ordénalos por riesgo, con dos preguntas. **¿Quién puede alcanzarlo?** Cualquier persona en la red, una persona del equipo, o solo quien ya entró en el contenedor. **¿Qué gana?** La máquina, datos privados, un servicio, o nada por sí solo.

| Prioridad | Ejemplos |
|---|---|
| 1. Entrega el equipo | Socket de la engine en un contenedor, modo privilegiado, engine en un puerto de red |
| 2. Expone datos ahora | Puerto abierto a la red, secreto en la imagen o en una variable |
| 3. Empeora otro fallo | Root, capacidades, archivos que aceptan escritura |
| 4. Crea riesgo con el tiempo | Falta de digest, falta de plan de actualización |

Después, busca cadenas. Dos defectos pequeños juntos pueden ser peores que uno grande, y romper un eslabón puede detener todo el ataque.

## Ejemplos

`practice/m07/security-review/start` tiene un pequeño servicio con notas sobre proveedores. No inicies su archivo Compose: abriría el puerto a tu red. Reúne la evidencia sin puerto publicado:

```bash
docker build --tag notes-review:1 practice/m07/security-review/start
docker run --rm --cap-drop ALL notes-review:1 id
docker run --rm --cap-drop ALL notes-review:1 ls
docker run --rm --cap-drop ALL notes-review:1 grep ADMIN_TOKEN compose.yaml
```

## Resultados esperados

```text
uid=0(root) gid=0(root) groups=0(root)
Dockerfile
compose.yaml
service.py
      ADMIN_TOKEN: not-a-real-token-notes-7
```

El servicio se ejecuta como root, y el token está dentro de la imagen: alguien lo escribió en `compose.yaml`, y `COPY . .` se llevó ese archivo. Ninguno de los dos archivos parece tan malo por sí solo. Juntos, quien recibe la imagen recibe el token.

## Errores comunes

Ordenar por lo fácil que es la reparación o por el orden de las líneas en el archivo. Tratar la lista de un verificador como la revisión completa: conoce reglas, no tus datos. Escribir "inseguro" sin decir quién puede hacer qué. Quitar un token filtrado del archivo y seguir usándolo: ya es conocido.

## Seguridad

Revisa solo proyectos tuyos o que te pidieron revisar, y reúne evidencia con datos ficticios. Cuando encuentres un secreto real, no lo pegues en la revisión: di dónde está y avisa a la persona responsable para que lo reemplace.

## Actividad guiada

Lee los tres archivos de la carpeta: `compose.yaml`, `Dockerfile` y `service.py`. Sin el verificador, escribe cada hallazgo con quién puede alcanzarlo, qué gana y la reparación. Son ocho. Busca una cadena que entrega el token a una persona en la misma red. Después mira lo que encuentra el verificador:

```bash
python practice/check.py m07/security-review
```

```text
Checking practice/m07/security-review/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: privilege escalation allowed
problem: api: no secret admin_token
problem: api: remove the variable ADMIN_TOKEN
Result: 5 problem(s).
```

Antes de reparar algo, prueba la cadena sin puerto publicado. ¿Qué imprime, y por qué?

```bash
docker run --detach --name notes-debug --cap-drop ALL --env ADMIN_TOKEN=not-a-real-token-notes-7 notes-review:1
docker exec notes-debug python -c "import urllib.request as u; print('not-a-real-token' in u.urlopen('http://127.0.0.1:8080/debug').read().decode())"
docker rm --force notes-debug
docker image rm notes-review:1
```

El verificador lee solo el archivo Compose. Pon tus hallazgos en orden y repara los tres archivos. `service.py` ya acepta `ADMIN_TOKEN_FILE`; pon un nuevo token ficticio en `admin_token.txt`, junto a `compose.yaml`, y entrégalo al servicio como secreto de Compose. Con `--run`, el verificador también prueba el usuario, los archivos de la imagen y una dirección del servicio. Compara con la [respuesta](../answers/README.es.md#revisión-de-seguridad-de-contenedores).

## Resumen

Ordena los hallazgos por quién puede alcanzarlos y qué gana, y busca cadenas entre archivos. Cierra lo que está expuesto ahora, reemplaza lo que se filtró y después reduce lo que un fallo futuro podría hacer. Un verificador ayuda, y el juicio es tuyo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Actualizar imágenes fijadas](../updating-images/README.es.md)
