# O projeto Stockyard

[English](0005-stockyard-project.md) · [Português](0005-stockyard-project.pt-BR.md) · [Español](0005-stockyard-project.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Todos os módulos usam o Stockyard, uma API de estoque fictícia escrita para este guia. A versão 0.1.0 usa só a biblioteca padrão do Python e o SQLite, para os primeiros módulos ensinarem containers sem instalar pacotes. No M06, ele passa a usar FastAPI e PostgreSQL: a versão 0.2.0 tem uma pasta própria, `stockyard-postgresql`, e a 0.1.0 continua em `stockyard`, porque as aulas antes do M06 a usam. Ele não copia o Inventory Service do guia de FastAPI nem o Stockroom do guia de Software Testing.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
