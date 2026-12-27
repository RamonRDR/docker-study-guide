# Redes propias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar dos contenedores mediante una red creada para ellos

## Prerrequisitos

[Qué significa localhost](../localhost-in-containers/README.es.md), con la imagen `practice-python:3.12` disponible y la terminal en la carpeta principal del repositorio.

## Conceptos

Dos contenedores que trabajan juntos necesitan una red en común. La engine ya tiene una, llamada `bridge`, y todo contenedor iniciado sin `--network` entra en ella. Es un mal punto de encuentro, por dos motivos:

| Pregunta | `bridge` predeterminada | Una red que tú creas |
|---|---|---|
| ¿Quién está en ella? | Todo contenedor sin `--network`, de cualquier proyecto | Solo los que pusiste ahí |
| ¿Cómo se encuentran? | Por la dirección IP, que puede cambiar | Por el nombre del contenedor |

Dentro de una red en común, un contenedor llega a todo puerto en el que otro escucha. No hace falta publicar nada: `--publish` sirve para llamadas que vienen de fuera, como las de tu navegador.

Un contenedor puede estar en varias redes, y puede entrar en una o salir de ella mientras se ejecuta. La [página sobre redes bridge](https://docs.docker.com/engine/network/drivers/bridge/) enumera las demás diferencias.

## Ejemplos

Crea una red e inicia Stockyard en ella, sin publicar ningún puerto:

```bash
docker network create desk-net
docker build --tag desk-api:1 stockyard
docker run --detach --name desk-api --network desk-net --cap-drop ALL desk-api:1
docker network inspect --format "{{range .Containers}}{{println .Name}}{{end}}" desk-net
```

Ahora haz la misma llamada desde dos contenedores temporales. El primero está en `desk-net`; el segundo está en la red predeterminada:

```bash
docker run --rm --network desk-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

`docker network inspect` muestra `desk-api` como único miembro. Después, la primera llamada tiene respuesta, y la segunda termina con un error. Su última línea:

```text
desk-api
{"status": "ok"}
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
```

La dirección `desk-api:8080` usa el nombre del contenedor y su puerto interno. Para el segundo contenedor, ese nombre no existe. Conserva la red y la API para la actividad.

## Errores comunes

Escribir la opción después del nombre de la imagen: `--network` sería parte del comando del contenedor. Llamar al puerto publicado del equipo desde otro contenedor de la misma red: usa el puerto interno. Copiar la dirección IP de `docker inspect` a un archivo de configuración: el próximo contenedor puede recibir otra.

## Seguridad

Crea una red para cada proyecto, para que un contenedor de otro proyecto no vea tus servicios. Dentro de la red no hay puertas cerradas: cada miembro puede probar cualquier puerto de los otros. Pon ahí solo lo que necesita comunicarse.

## Actividad guiada

Un contenedor auxiliar ya está trabajando, y se inició sin `--network`. Debe llegar a la API, pero no puedes detenerlo:

```bash
docker run --detach --name desk-helper --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec desk-helper python -c "import urllib.request as u; print(u.urlopen('http://desk-api:8080/health', timeout=3).read().decode())"
```

La llamada falla. Corrígelo con un `docker network connect RED CONTENEDOR` y repite la llamada. Después responde, y prueba cada respuesta:

1. ¿En cuántas redes está `desk-helper` ahora? `docker ps` puede mostrarlo con `{{.Networks}}`.
2. ¿La llamada sigue funcionando si `desk-helper` sale de `bridge`?
3. ¿Qué pasa si ejecutas `docker network rm desk-net` ahora?

Compara con la [respuesta](../answers/README.es.md#redes-propias), que también hace la limpieza.

## Resumen

Crea una red para los contenedores que trabajan juntos e inícialos con `--network`. Se alcanzan por nombre y puerto interno, sin publicar. `docker network connect` y `disconnect` cambian un contenedor que ya está en ejecución.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué significa localhost](../localhost-in-containers/README.es.md) · [Siguiente: Nombres de servicio y DNS](../service-names-and-dns/README.es.md)
