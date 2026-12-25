# Execução segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

A prática roda localmente, com dados fictícios. As portas são publicadas só em `127.0.0.1`. Os containers rodam com um usuário comum, sem capacidades extras, `privileged`, rede da máquina ou socket da engine. Um bind mount nunca sai da pasta da aula. Os comandos de limpeza dizem o nome do que removem, e nenhuma aula pede uma limpeza geral sem antes mostrar o que ela apaga. O CI executa só o código fixo versionado neste repositório, nunca código de aluno, e não deixa container, rede ou volume para trás.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
