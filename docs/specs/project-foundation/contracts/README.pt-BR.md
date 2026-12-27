# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versão 0.1.0. Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias, com 100 registros no total. Os campos de cada registro são definidos no Sprint 5.

## Stockyard

O [Stockyard](../../../../stockyard/app/server.py) 0.1.0 escuta na porta 8080 e oferece `GET /health`, `GET /items` e `POST /items`. Um `POST` com o mesmo `sku` substitui a quantidade. Itens inválidos devolvem 422, caminhos desconhecidos, 404, e corpos acima de 4096 bytes, 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` e `STOCKYARD_DB` configuram o processo. No Compose, `STOCKYARD_PORT` escolhe só a porta na máquina local. Os próximos sprints ampliam este contrato por versão.

## Prática

Cada exercício é uma pasta `practice/mNN/slug-da-aula` com `start`, `answer` e `exercise.json`: o tipo de arquivo (`dockerfile`, `compose` ou `lines`, para arquivos como `.dockerignore`), os problemas esperados no início e os defeitos plantados, cada um com os problemas exatos que deve causar. [`practice/check.py`](../../../../practice/check.py) confere o arquivo do aluno, e [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) prova o verificador no CI. Campos opcionais dizem quais linhas são obrigatórias, proibidas ou ordenadas, se o build usa a pasta do exercício e qual saída, `tmpfs` ou variáveis são esperados.

## Learning Hub

O consumidor, o lock e os casos negativos chegam no Sprint 7.
