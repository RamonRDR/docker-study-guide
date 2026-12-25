# Ejecutar Stockyard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar Stockyard, llamar a su API desde el equipo y detenerlo

## Prerrequisitos

[El proyecto Stockyard](../the-stockyard-project/README.es.md), con Docker en ejecución y el puerto 8080 libre.

## Conceptos

Compose lee `compose.yaml` y hace en un comando lo que exigiría varios: construye la imagen, crea la red y el volumen e inicia el contenedor. El conjunto se llama proyecto, y aquí su nombre es `stockyard`.

La API escucha dentro del contenedor. Para llegar a ella desde el equipo, hay que publicar un puerto. En `127.0.0.1:8080:8080`, las partes son: la dirección del equipo que acepta conexiones, el puerto del equipo y el puerto del contenedor.

La dirección `127.0.0.1` significa "solo este equipo". Sin ella, Docker acepta conexiones de la red también.

## Ejemplos

Entra en la carpeta del proyecto e inícialo. `--detach` devuelve la terminal, y `--wait` espera hasta que la API esté sana:

```bash
cd stockyard
docker compose up --build --detach --wait
docker compose ps
```

Llama a la API. En Bash:

```bash
curl http://127.0.0.1:8080/health
curl -X POST http://127.0.0.1:8080/items -d '{"sku": "BOLT-M8", "quantity": 12}'
curl http://127.0.0.1:8080/items
```

En PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8080/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/items -Body '{"sku": "BOLT-M8", "quantity": 12}'
Invoke-RestMethod http://127.0.0.1:8080/items
```

Lee el log y detén el proyecto:

```bash
docker compose logs
docker compose stop
```

## Resultados esperados

`docker compose ps` muestra el servicio sano, con el puerto publicado. Sin algunas columnas:

```text
NAME              STATUS                   PORTS
stockyard-api-1   Up 5 seconds (healthy)   127.0.0.1:8080->8080/tcp
```

Las tres llamadas en Bash responden, una por llamada:

```text
{"status": "ok"}
{"sku": "BOLT-M8", "quantity": 12}
[{"sku": "BOLT-M8", "quantity": 12}]
```

PowerShell muestra los mismos valores en una tabla. Después de `stop`, el contenedor aparece en `docker compose ps --all` como `Exited (0)`: la API recibió la señal de parada y terminó bien. `docker compose start` lo iniciaría de nuevo.

## Errores comunes

"port is already allocated" o "address already in use": otro programa usa el puerto 8080. Elige otro puerto con la variable `STOCKYARD_PORT` y llama a ese puerto. "no configuration file provided": la terminal no está en la carpeta `stockyard`. El servicio está sano, pero la llamada desde el equipo falla: la comprobación de salud se ejecuta dentro del contenedor, así que mira el puerto publicado.

## Seguridad

Mantén `127.0.0.1` en el puerto publicado. En Linux, un puerto publicado puede saltarse las reglas de los firewalls comunes, así que "el firewall lo bloquea" no es una protección. Stockyard no tiene login: usa solo datos ficticios.

## Actividad guiada

En `practice/m00/running-stockyard/start/compose.yaml`, la línea debajo de `ports` tiene dos defectos. El servicio queda sano, pero la API no responde en el equipo, y el puerto está abierto a la red. Desde la carpeta principal del repositorio, ejecuta:

```bash
python practice/check.py m00/running-stockyard
```

```text
Checking practice/m00/running-stockyard/start/compose.yaml
problem: api: port published beyond this machine
problem: api: container port 8080 is not published
Result: 2 problem(s).
```

Corrige la línea y ejecuta el verificador con `--run`: inicia el proyecto con otro nombre y en un puerto libre, llama a la API y elimina todo. Compara con la [respuesta](../answers/README.es.md#ejecutar-stockyard).

## Resumen

`docker compose up` construye e inicia, `ps` y `logs` muestran qué ocurrió, y `stop` termina el proceso y conserva el contenedor. El puerto publicado une el equipo con el contenedor, y `127.0.0.1` lo mantiene en este equipo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El proyecto Stockyard](../the-stockyard-project/README.es.md) · [Siguiente: Lo que queda atrás](../daily-cleanup/README.es.md)
