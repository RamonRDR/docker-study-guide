# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Conferido localmente em 24/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- O validador da fundação, o validador do currículo e os testes unitários passam, só com a biblioteca padrão.
- O Stockyard 0.1.0 passa nos testes, no contrato do Compose e nas oito verificações do smoke de containers.
- O smoke acusa um servidor que ignora o sinal de parada.

Este registro não verifica: Windows, as configurações do repositório, os checks obrigatórios e o Codex Review. A evidência deles fica no PR.
