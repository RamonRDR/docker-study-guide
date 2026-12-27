# API & PostgreSQL Stack

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproduzir uma API com o banco dela a partir de um clone limpo com o Compose

## Nível

Mid-level. Reserve de 2 a 3 horas.

## Pré-requisitos

[Um ambiente reproduzível](../../modules/m06/reproducible-environment/README.pt-BR.md). Você também usa as outras lições do M06, [Ordem de início e prontidão](../../modules/m05/startup-order/README.pt-BR.md), [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md) e [Políticas de reinício](../../modules/m08/restart-policies/README.pt-BR.md). O terminal está na pasta principal do guia, e a porta 8080 está livre.

## Cenário

Uma rede fictícia de lojas de tintas abre uma filial e quer o próprio Stockyard 0.2.0. O código está pronto, em `stockyard-postgresql`. A filial tem as próprias regras para nomes, limites e parada, então o arquivo Compose do projeto não serve. Uma pessoa recém-contratada precisa conseguir clonar o repositório e ter a API com o banco em um comando.

Você escreve o arquivo Compose. Não altera o código, o Dockerfile nem as migrações.

## Requisitos

1. Três serviços: `db`, `migrate` e `api`. Todos têm sistema de arquivos só de leitura, nenhuma capability e nenhum privilégio novo.
2. O banco se chama `branch_stock` e o usuário dele é `branch_app`. A migração e a API usam esses nomes.
3. A senha vem só do arquivo `stockyard-postgresql/secrets/db_password.txt`. Dentro dos containers, o segredo se chama `branch_password`.
4. Duas redes: `storage`, que é interna, para os três serviços, e `counter`, só para a API.
5. Só a API publica uma porta: 8080, em `127.0.0.1`, com `STOCKYARD_PORT` para escolher a porta da máquina.
6. Os dados ficam no volume `pgdata` e sobrevivem à troca do container do banco.
7. A migração espera até o banco ficar pronto. A API espera o banco e o fim da migração.
8. O banco pode usar 256 MB e tem 30 segundos para parar. A API pode usar 128 MB. Os dois voltam depois de uma falha e depois que a máquina reinicia, a menos que alguém os tenha parado.

## Como começar

Isto é tudo o que você recebe:

```yaml
# practice/m09/api-and-postgresql-stack/start/compose.yaml
name: branch-stock

# TODO: the settings that every service needs.

services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    user: "70:70"

  migrate:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
    command: ["python", "-m", "app.migrate"]

  api:
    build: ../../../../stockyard-postgresql
    image: branch-stock-api:1
```

Leia primeiro `app/database.py` e liste as variáveis que ele lê, com os valores padrão. Um padrão que você esquece de mudar não dá nenhum aviso, e é o erro mais provável neste projeto.

Escreva um serviço por vez e inicie só esse: `db` até ficar saudável, depois `migrate`, depois `api`. O arquivo da senha precisa existir antes. Esta linha reaproveita a função de `start.py` e nunca substitui um arquivo que existe:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml config --quiet
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml up --build --detach --wait db
docker compose --file practice/m09/api-and-postgresql-stack/start/compose.yaml ps --all
```

Se você mudar `POSTGRES_DB` ou `POSTGRES_USER` depois do primeiro início, o volume mantém os nomes antigos. Enquanto os dados são só seus, recomece com `down --volumes`.

## Confira seu trabalho

```bash
python practice/check.py m09/api-and-postgresql-stack
python practice/check.py m09/api-and-postgresql-stack --run
```

O arquivo quase vazio tem 34 problemas. Leia-os como uma lista de trabalho: eles somem em grupos, por exemplo três de uma vez com um bloco compartilhado. Com `--run`, o verificador inicia o projeto com um nome próprio, guarda um item, troca o container do banco, lê o item e conta as migrações.

O verificador vê que `db` tem um healthcheck, mas não se ele pergunta a coisa certa. Também não parte de um clone limpo de verdade: sua máquina pode ter uma imagem ou um volume antigo. Faça esse teste por conta própria, em outra pasta com um clone novo. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Nomes e senha | Sobra um nome padrão, ou a senha está no arquivo | Todos os valores concordam, e a senha está só no arquivo dela | Os valores comuns a dois serviços estão escritos uma vez |
| Ordem | Funciona na segunda tentativa | Funciona na primeira, com condições | Você explica o que cada condição evita |
| Exposição | O banco está em `counter` ou tem uma porta | Só a API é acessível | Você tentou chegar ao banco pela máquina e mostra o resultado |
| Clone limpo | Funciona na sua máquina | Funciona em um clone novo, com os passos escritos | Cada erro de um passo que falta diz o que fazer |

## Extensões

1. Apague o arquivo da senha e inicie o projeto. Qual mensagem uma pessoa recém-contratada vê, e o que você colocaria no lugar?
2. `branch_app` cria as tabelas e também atende as requisições. O que uma falha na API poderia fazer com esse usuário? Descreva um desenho com dois usuários.
3. A filial quer o PostgreSQL 18 no ano que vem. Por que não basta trocar a imagem?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
