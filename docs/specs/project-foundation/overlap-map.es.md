# Mapa de superposición

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

Ninguna guía publicada de Learning Hub enseña Docker, pero algunas enseñan las ideas de las que depende. Este mapa define qué añade cada módulo. Los enlaces apuntan a releases publicadas y son lectura opcional.

| Módulo | Ya se enseña en | Qué hay allí | Qué añade esta guía |
|---|---|---|---|
| M00 | [Terminal: reproducibility](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m06/reproducibility/README.es.md) | Entornos reproducibles sin contenedores | Qué añade un contenedor y su coste |
| M01, M02 | [Terminal: processes](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/processes/README.es.md), [Terminal: stopping](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/stop-process/README.es.md), [Terminal: exit status](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m00/exit-status/README.es.md) | Procesos, señales y código de salida en la shell | Las mismas ideas para PID 1 y la vida de un contenedor |
| M03 | [Terminal: environment](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.es.md), [Terminal: permissions](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/permissions/README.es.md), [SQL: backup](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.es.md) | Variables de entorno, permisos de archivos y copia de bases de datos | Variables, permisos y copias entre imagen, contenedor y volumen |
| M04 | [Terminal: network diagnosis](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/network-diagnostics/README.es.md), [HTTP: DNS and TLS](https://github.com/RamonRDR/http-api-study-guide/blob/v1.1.0/modules/m00/dns-tcp-tls-overview/README.es.md) | DNS, puertos y diagnóstico en un equipo | Nombres, puertos y aislamiento entre contenedores |
| M05 | [FastAPI: settings](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m03/settings/README.es.md), [Git: YAML](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.es.md) | Configuración de la aplicación y sintaxis YAML | Cómo resuelve Compose los archivos, las variables y el orden de inicio |
| M06 | [SQL: PostgreSQL](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.es.md), [FastAPI: migrations](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.es.md), [Testing: integration level](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.es.md) | PostgreSQL instalado en el equipo, migraciones con Alembic y la elección del nivel de prueba | La API y la base como servicios, con una base desechable para pruebas. Nada nuevo de SQL ni FastAPI |
| M07 | [FastAPI: secrets](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m06/secrets-and-hardening/README.es.md), [SQL: connection secrets](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/connection-secrets/README.es.md) | Secretos y protección dentro de una aplicación y de una base de datos | Secretos en capas y builds, privilegios y actualización de imágenes |
| M08 | [Terminal: troubleshooting](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.es.md), [Git: runners](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/05-runners-and-execution-environments/README.es.md) | Un método de diagnóstico y dónde se ejecutan los jobs de CI | Evidencias de estados, logs, salud y límites de contenedores. CI no se enseña |

## Reglas para autores

- Explica solo el mínimo que necesita la lección, con otras palabras y ejemplos de Stockyard.
- Nunca copies texto, código ni ejercicios de otra guía.
- Enlaza la otra guía como profundización opcional, nunca como paso obligatorio.
- Si una lección no tiene nada que añadir a este mapa, propone un cambio antes de escribirla.
