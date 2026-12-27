# Salud y reinicio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Cómo informa un contenedor si está sano, y qué hace la engine cuando termina.

## `HEALTHCHECK`

Registra en la imagen un comando que la engine ejecuta de vez en cuando para preguntar al servicio si responde.

**Sintaxis**

```text
HEALTHCHECK [--interval=TIME] [--timeout=TIME] [--start-period=TIME] [--retries=N] CMD ["PROGRAM", "ARG"]
```

**Ejemplo**

```dockerfile
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=5 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8080/health', timeout=2)"]
```

**Nota:** La comprobación debe llamar al servicio, no solo probar que un programa existe. Docker Engine muestra `unhealthy`, pero no reinicia el contenedor por eso.

**Lección:** [Comprobaciones de salud](../../modules/m02/healthcheck/README.es.md) · [Documentación](https://docs.docker.com/reference/dockerfile/#healthcheck)

## `docker run --health-cmd`

Agrega una comprobación de salud a un contenedor, o reemplaza la de la imagen. Ayuda con una imagen que no construiste.

**Sintaxis**

```text
docker run --health-cmd "COMMAND" [--health-interval TIME] [--health-retries N] IMAGE
```

**Ejemplo**

```bash
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1" --health-interval 2s practice-postgres:17
```

**Nota:** El comando se ejecuta dentro del contenedor, así que solo puede usar los programas de la imagen y el puerto interno. Sin `--health-interval`, el primer resultado tarda 30 segundos.

**Lección:** [PostgreSQL en un contenedor](../../modules/m06/postgresql-container/README.es.md) · [Documentación](https://docs.docker.com/reference/cli/docker/container/run/)

## `healthcheck`

La clave de Compose para una comprobación de salud. `service_healthy` en `depends_on` necesita una aquí o en la imagen.

**Sintaxis**

```text
healthcheck:
  test: ["CMD", "PROGRAM", "ARG"]
  interval: TIME
  timeout: TIME
  retries: N
  start_period: TIME
```

**Ejemplo**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
```

**Nota:** La lista debe empezar con `CMD`, o con `CMD-SHELL` para una línea de shell. Si la comprobación falla en el período de inicio, no cuenta como fallo.

**Lección:** [Orden de inicio y disponibilidad](../../modules/m05/startup-order/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/workload-spec/#healthcheck)

## `docker run --restart`

Indica a la engine si debe iniciar de nuevo el contenedor cuando el proceso termina.

**Sintaxis**

```text
docker run --restart no|on-failure[:N]|always|unless-stopped IMAGE [COMMAND]
```

**Ejemplo**

```bash
docker run --detach --name retry-demo --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('trying'); raise SystemExit(1)"
```

**Nota:** El valor predeterminado es `no`. Un reinicio puede ocultar un defecto: lee los logs y la cuenta en `docker inspect --format "{{.RestartCount}}"`. No se puede usar junto con `--rm`.

**Lección:** [Políticas de reinicio](../../modules/m08/restart-policies/README.es.md) · [Documentación](https://docs.docker.com/engine/containers/start-containers-automatically/)

## `restart`

La clave de Compose para la política de reinicio de un servicio. `unless-stopped` sirve para un servicio, y `on-failure:N` para una tarea que puede fallar por un momento.

**Sintaxis**

```text
restart: "no"|on-failure[:N]|always|unless-stopped
```

**Ejemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    restart: unless-stopped
```

**Nota:** Un cambio en esta clave necesita `docker compose up`, no `restart`, porque pertenece al contenedor. Con `always`, una tarea que termina bien vuelve a empezar sin fin.

**Lección:** [Políticas de reinicio](../../modules/m08/restart-policies/README.es.md) · [Documentación](https://docs.docker.com/reference/compose-file/services/#restart)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Claves de servicio de Compose](../compose-service-keys/README.es.md) · [Siguiente: Opciones de seguridad](../security-options/README.es.md)
