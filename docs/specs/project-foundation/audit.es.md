# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 24/12/2026 en Linux, con Docker Engine 29.10.2 y Compose 5.8.1:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- Stockyard 0.1.0 supera sus pruebas, el contrato de Compose y las ocho verificaciones del smoke de contenedores.
- El smoke señala un servidor que ignora la señal de parada.

Este registro no verifica: Windows, la configuración del repositorio, los checks obligatorios ni Codex Review. Su evidencia queda en el PR.
