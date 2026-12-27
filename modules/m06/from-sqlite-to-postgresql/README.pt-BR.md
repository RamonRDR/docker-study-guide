# Do SQLite para o PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar quando um serviço de banco separado compensa o custo

## Pré-requisitos

[Validar um arquivo Compose](../../m05/validating-compose/README.pt-BR.md), com a imagem `practice-python:3.12` disponível e o terminal na pasta principal do repositório.

## Conceitos

O Stockyard 0.1.0 guarda o estoque no SQLite. O SQLite não é um serviço: é uma biblioteca que trabalha dentro do programa e grava em um arquivo. Não há nada para iniciar, nem senha, nem rede. Para um programa em uma máquina, isso é uma vantagem.

Os limites aparecem quando o projeto cresce. Só uma conexão pode gravar por vez, e todo programa precisa alcançar o mesmo arquivo, o que funciona mal [por uma rede](https://www.sqlite.org/whentouse.html). O PostgreSQL é um servidor: programas em qualquer máquina enviam pedidos a ele, e ele coordena vários escritores ao mesmo tempo.

O servidor tem um preço. Isto é o que muda no Stockyard 0.2.0, na pasta `stockyard-postgresql`:

| Pergunta | SQLite | PostgreSQL |
|---|---|---|
| O que roda? | Só a API | A API e mais um container |
| Como se chega aos dados? | Um caminho no volume da API | Um nome, uma porta, um usuário e uma senha |
| O que pode falhar? | O disco | Também a rede, a senha e a ordem de início |
| Quem cria as tabelas? | A API, quando conecta | Uma etapa separada, antes da API |

## Exemplos

Veja o limite de um escritor. O primeiro container grava um item e leva 20 segundos para confirmar. Execute o segundo comando antes desse tempo acabar. Ele conta os itens e depois tenta gravar, com 1 segundo de paciência:

```bash
docker volume create sqlite-stock
docker run --detach --name sqlite-writer --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3, time; c = sqlite3.connect('/tmp/stock.db'); c.execute('CREATE TABLE IF NOT EXISTS items (sku, quantity)'); c.execute('INSERT INTO items VALUES (?, ?)', ('BOLT-M8', 12)); time.sleep(20); c.commit()"
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=1); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

## Resultados esperados

A leitura funciona e mostra só dados confirmados. A gravação, não. A primeira e a última linha são:

```text
(0,)
sqlite3.OperationalError: database is locked
```

## Erros comuns

Mudar para o PostgreSQL porque ele é "mais profissional": sem um problema para resolver, você só fica com o preço. Esperar que ele deixe rápida uma consulta lenta. Colocar um arquivo SQLite em um volume compartilhado por muitos containers da API, para crescer sem mudar de banco.

## Segurança

O SQLite não tem usuários: quem lê o arquivo lê tudo. O PostgreSQL pede uma senha, mas também escuta na rede, então há mais uma coisa para proteger. As próximas aulas fazem as duas coisas: nenhuma porta aberta e uma senha em arquivo.

## Atividade guiada

`docker wait` garante que o escritor terminou. Inicie-o de novo e, em seguida, tente gravar com 30 segundos de paciência. Antes de executar, preveja: quanto tempo o segundo comando leva, que número ele mostra, e ele grava o item?

```bash
docker wait sqlite-writer
docker start sqlite-writer
docker run --rm --user 10001 --cap-drop ALL --mount type=volume,src=sqlite-stock,dst=/tmp practice-python:3.12 python -c "import sqlite3; c = sqlite3.connect('/tmp/stock.db', timeout=30); print(c.execute('SELECT count(*) FROM items').fetchone()); c.execute('INSERT INTO items VALUES (?, ?)', ('NUT-M8', 30)); c.commit(); print('stored')"
```

Depois, escolha SQLite ou PostgreSQL para cada caso, e diga o motivo e o preço:

1. Um programa para o balcão de uma loja, com um usuário.
2. Três cópias da API, em duas máquinas, que recebem pedidos o dia todo.
3. Um catálogo em uma máquina, com milhares de leituras e uma atualização por noite.

Compare com a [resposta](../answers/README.pt-BR.md#do-sqlite-para-o-postgresql), que também faz a limpeza.

## Resumo

O SQLite é um arquivo usado por um programa, e basta para muitos projetos. Um servidor de banco compensa o custo quando vários programas ou máquinas gravam nos mesmos dados. O preço é mais um serviço para iniciar, proteger, esperar e copiar em backup.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: PostgreSQL em container](../postgresql-container/README.pt-BR.md)
