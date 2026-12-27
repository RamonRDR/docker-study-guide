# Development & Test Environments

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar entornos de desarrollo y de pruebas que no comparten datos

## Nivel

Mid-level. Reserva de 2 a 4 horas.

## Prerrequisitos

[Overrides y perfiles](../../modules/m05/overrides-and-profiles/README.es.md) y [Probar con una base de datos real](../../modules/m06/testing-with-containers/README.es.md). También usas [Contenedores de solo lectura y tmpfs](../../modules/m03/tmpfs-and-read-only/README.es.md) y [Reconstruir durante el desarrollo](../../modules/m05/rebuild-and-watch/README.es.md). La terminal está en la carpeta principal de la guía, y el puerto 8080 está libre.

## Escenario

Un equipo ficticio trabaja en Stockyard 0.2.0. El viernes, alguien ejecutó las pruebas, y los ejemplos que otra persona había preparado para un cliente quedaron llenos de artículos de prueba. El equipo sabe que `--project-name` separa los entornos, y una persona lo olvidó. Pide un entorno que esté separado aunque alguien olvide algo.

Hoy `compose.yaml` tiene todo, `compose.dev.yaml` está casi vacío, y `compose.test.yaml` solo agrega un servicio. Sus pruebas llaman a la API desde afuera, como hace un cliente, y se detienen si la base de datos no es nueva:

```python
# practice/m09/development-and-test-environments/start/checks/check_api.py
"""Check the API from outside, as a client does. It needs a database that nobody has used."""
import json
import sys
import urllib.error
import urllib.request

URL = "http://api:8080/items"
SEED = [{"sku": "BOLT-M8", "quantity": 12}, {"sku": "NUT-M8", "quantity": 30}]


def call(item=None):
    body = None if item is None else json.dumps(item).encode("utf-8")
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except urllib.error.HTTPError as error:
        return error.code, None


if call() != (200, SEED):
    sys.exit("stopped: this database is not new, so it may be somebody's work")
new = {"sku": "HOOK-3", "quantity": 4}
checks = {
    "a new item is stored": call(new)[0] == 201 and new in call()[1],
    "a negative quantity is refused": call({"sku": "HOOK-3", "quantity": -1})[0] == 422,
    "the refused item changed nothing": new in call()[1],
}
for name, passed in checks.items():
    print("%s: %s" % ("ok" if passed else "FAILED", name))
sys.exit(not all(checks.values()))
```

## Requisitos

1. `compose.yaml` tiene solo lo que comparten los dos entornos. Por sí solo, no publica ningún puerto, no declara ningún volumen y no tiene nombre.
2. `compose.dev.yaml` llama al proyecto `stock-dev`. Agrega el puerto 8080 de la API en `127.0.0.1`, la red `front` para la API y el volumen `data` para la base de datos.
3. En desarrollo, un cambio en `stockyard-postgresql/app` crea una imagen nueva con `docker compose watch`. El contenedor sigue siendo de solo lectura.
4. `compose.test.yaml` llama al proyecto `stock-test`. No publica nada, y todos sus servicios están solo en `back`.
5. En las pruebas, los archivos de la base de datos están en la memoria: un `tmpfs` con las opciones `uid=70,gid=70,mode=0700,size=256m`, en este orden.
6. El servicio `tests` espera una API sana y se inicia solo con `docker compose run`.
7. Los dos entornos pueden ejecutarse a la vez, y detener las pruebas no cambia nada en desarrollo.

## Cómo empezar

Los archivos Compose están en `practice/m09/development-and-test-environments/start`. Antes de editar, haz una tabla con tres columnas: los dos, solo desarrollo, solo pruebas. Pon en ella cada puerto, red, volumen y nombre de `compose.yaml`. La tabla es casi la solución.

Crea el archivo de la contraseña, y mira qué entiende Compose para cada entorno. `config` no inicia nada:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/development-and-test-environments/start
docker compose --file compose.yaml --file compose.dev.yaml config
docker compose --file compose.yaml --file compose.test.yaml config
```

Compara la primera línea y el final de los dos resultados. ¿Qué volumen usarían hoy las pruebas? Un nombre puede estar en cualquiera de los archivos, y gana el último archivo.

## Comprueba tu trabajo

Desde la carpeta principal de la guía:

```bash
python practice/check.py m09/development-and-test-environments
python practice/check.py m09/development-and-test-environments --run
```

El verificador lee los dos entornos. Una línea que empieza con `[test]` trata de `compose.yaml` con `compose.test.yaml`, y las otras tratan de desarrollo. Al principio hay 7. Con `--run`, llama a la API de desarrollo por su puerto, y después inicia el entorno de pruebas y ejecuta las pruebas.

Usa nombres de proyecto propios, así que no demuestra el requisito 7, y no prueba `watch`. Haz las dos cosas a mano: guarda un artículo en desarrollo, ejecuta las pruebas, detenlas y pide el artículo. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Separación | Depende de una opción que una persona escribe | Los archivos dan su nombre a cada entorno | Muestras los dos en ejecución, y el artículo que sobrevivió |
| Archivo base | Tiene cosas que un entorno debe quitar | Tiene solo lo que usan los dos | Olvidar el segundo archivo no abre nada |
| Datos de las pruebas | Quedan en un volumen | Terminan con el contenedor | Explicas por qué las pruebas rechazan una base de datos usada |
| Desarrollo | El código cambia dentro de un contenedor con menos protecciones | `watch` crea una imagen nueva | Comparas el tiempo de `rebuild` con las protecciones que costaría `sync` |

## Extensiones

1. Ejecuta `tests` dos veces sin detener el entorno. La segunda vez falla. ¿Es un defecto de las pruebas?
2. ¿Qué pasa si das los tres archivos a Compose a la vez? Usa `config` para descubrirlo, y di quién debería notarlo.
3. Los archivos son largos de escribir. ¿Cómo haces cortos los dos comandos sin traer de vuelta el peligro?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
