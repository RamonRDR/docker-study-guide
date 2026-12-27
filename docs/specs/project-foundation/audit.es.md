# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 24/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- Stockyard 0.1.0 supera sus pruebas, el contrato de Compose y las ocho verificaciones del smoke de contenedores.
- El smoke señala un servidor que ignora la señal de parada.

Repositorio verificado por lectura el 25/12/2026: público, MIT, `main` en `fd0cb6c`, solo squash, eliminación automática de ramas fusionadas, secret scanning y push protection activados. El ruleset `main protection` (30489643) está activo.

Este registro no verifica: Windows, los checks obligatorios ni Codex Review. Su evidencia queda en el PR.

## Sprint 2

Sprint 1 cerrado el 25/12/2026: PR 1 con squash en `3f6b46f`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 25/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M00 se ejecutaron, y las salidas mostradas vienen de ellos. Las llamadas a la API en PowerShell se ejecutaron con PowerShell 7 en Linux.
- El verificador acepta las dos respuestas, rechaza los dos inicios y los nueve defectos plantados, y no deja contenedor, red, volumen ni imagen propios.

No verificado: Docker Desktop, WSL, macOS ni Windows PowerShell 5.1.

## Sprint 3

Sprint 2 cerrado el 25/12/2026: PR 2 con squash en `af86b89`, con los cuatro checks obligatorios aprobados en `main`.

Verificado localmente el 27/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- Los comandos de M01, M02 y M03 se ejecutaron, y las salidas mostradas vienen de ellos. PowerShell 7 analizó todos los comandos sin error, pero no los ejecutó.
- El verificador acepta las 14 respuestas nuevas y rechaza los 14 inicios y los 58 defectos plantados.
- Los dos comandos que instalan desde PyPI se ejecutaron con la red y el certificado del equipo de prueba agregados a la imagen. La forma normal se ejecuta en CI.
- `docker cp --archive` se probó con copias de los usuarios 0 y 1000 del equipo. En los dos casos, el archivo en el contenedor quedó con el usuario del contenedor, lo que difiere de la documentación. La lección lo avisa.

No verificado: Docker Desktop, WSL, macOS ni Windows PowerShell 5.1. Las observaciones sobre ellos en las lecciones vienen de la documentación.
