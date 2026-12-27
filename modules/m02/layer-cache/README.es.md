# Usar la caché del build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar las instrucciones para que un cambio de código no reinstale las dependencias

## Prerrequisitos

[Contexto de build y .dockerignore](../build-context/README.es.md).

## Conceptos

Instalar paquetes puede tardar minutos, y cambias tu código muchas veces al día. La caché del build evita repetir la parte lenta, pero solo si el Dockerfile tiene el orden correcto.

Para cada instrucción, el constructor comprueba si ya tiene el resultado. Lo reutiliza cuando no cambió nada de lo que la instrucción depende:

- Para `COPY`, el contenido de los archivos copiados.
- Para `RUN`, el texto del comando. El constructor no mira lo que hace el comando.
- Para todas, los pasos anteriores. Cuando un paso debe ejecutarse de nuevo, también se ejecutan todos los que siguen.

Por eso, pon primero lo que cambia pocas veces y al final lo que cambia a menudo.

## Ejemplos

En `practice/m02/layer-cache/start`, `install.py` hace el papel de una instalación lenta: espera cinco segundos. El Dockerfile copia todo y después instala:

```dockerfile
WORKDIR /srv
COPY . .
RUN python install.py
```

Construye la carpeta dos veces, sin cambiar nada. `--progress plain` imprime cada paso como texto:

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

## Resultados esperados

El primer build espera la instalación. El segundo termina casi al instante y muestra, entre otras líneas:

```text
[2/4] WORKDIR /srv
CACHED
[3/4] COPY . .
CACHED
[4/4] RUN python install.py
CACHED
```

Ahora abre `app.py` en esa carpeta, agrega la línea `# one more line` al final y construye de nuevo. Solo cambió un comentario, pero `COPY . .` ve un archivo diferente, y la instalación se ejecuta de nuevo:

```text
[3/4] COPY . .
DONE 0.0s
[4/4] RUN python install.py
DONE 5.2s
```

## Errores comunes

Esperar que `RUN pip install` busque versiones nuevas por sí solo: el texto no cambió, así que se reutiliza el resultado anterior. Usar `--no-cache` en todos los builds porque "la caché está mal": eso vuelve lentos todos los builds; úsalo una vez, cuando quieras todo nuevo, y corrige el orden. Cambiar el orden del Dockerfile sin pensar en lo que lee cada paso: un paso debe venir después de los archivos que necesita.

## Seguridad

Un paso reutilizado también conserva paquetes antiguos del sistema, sin las correcciones de seguridad posteriores. Repite el build con `--pull --no-cache` de vez en cuando, a propósito, y prueba el resultado. Con un digest en `FROM`, una base más nueva solo llega cuando cambias el digest.

## Actividad guiada

Averigua qué archivos lee `install.py`. Después, corrige `practice/m02/layer-cache/start/Dockerfile` para que un cambio en `app.py` no repita la instalación. El verificador dice:

```bash
python practice/check.py m02/layer-cache
```

```text
Checking practice/m02/layer-cache/start/Dockerfile
problem: missing instruction: COPY install.py dependencies.txt ./
problem: missing instruction: COPY app.py ./
problem: remove this instruction: COPY . .
Result: 3 problem(s).
```

Construye la carpeta corregida como `cache-fixed:1`. Antes de cada uno de los dos builds siguientes, escribe qué pasos quedarán `CACHED`: primero, después de un nuevo comentario en `app.py`; luego, después de la línea `scales 3.1` en `dependencies.txt`. Compara con la [respuesta](../answers/README.es.md#usar-la-caché-del-build).

## Resumen

El constructor solo reutiliza un paso si sus entradas y todos los pasos anteriores son iguales. Copia la lista de dependencias, instala y copia el código al final.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contexto de build y .dockerignore](../build-context/README.es.md) · [Siguiente: Instalar dependencias de Python](../python-dependencies/README.es.md)
