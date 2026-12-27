# Development & Test Environments

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar ambientes de desenvolvimento e teste que não compartilham dados

## Nível

Mid-level. Reserve de 2 a 4 horas.

## Pré-requisitos

[Overrides e perfis](../../modules/m05/overrides-and-profiles/README.pt-BR.md) e [Testar com um banco real](../../modules/m06/testing-with-containers/README.pt-BR.md). Você também usa [Containers só de leitura e tmpfs](../../modules/m03/tmpfs-and-read-only/README.pt-BR.md) e [Reconstruir durante o desenvolvimento](../../modules/m05/rebuild-and-watch/README.pt-BR.md). O terminal está na pasta principal do guia, e a porta 8080 está livre.

## Cenário

Uma equipe fictícia trabalha no Stockyard 0.2.0. Na sexta-feira, alguém executou os testes, e os exemplos que outra pessoa tinha preparado para um cliente ficaram cheios de itens de teste. A equipe sabe que `--project-name` separa os ambientes, e uma pessoa esqueceu. Ela pede um ambiente que fique separado mesmo quando alguém esquece.

Hoje `compose.yaml` tem tudo, `compose.dev.yaml` está quase vazio, e `compose.test.yaml` só acrescenta um serviço. Os testes dele chamam a API de fora, como um cliente faz, e param se o banco não for novo:

```python
# practice/m09/development-and-test-environments/start/checks/check_api.py
"""Check the API from outside, as a client does. It needs a database that nobody has used."""
import json
import sys
import urllib.error
import urllib.request

URL = "http://api:8080/items"
SEED = [{"sku": "BOLT-M8", "quantity": 12}, {"sku": "NUT-M8", "quantity": 30}]


def call(item=None):
    body = None if item is None else json.dumps(item).encode("utf-8")
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except urllib.error.HTTPError as error:
        return error.code, None


if call() != (200, SEED):
    sys.exit("stopped: this database is not new, so it may be somebody's work")
new = {"sku": "HOOK-3", "quantity": 4}
checks = {
    "a new item is stored": call(new)[0] == 201 and new in call()[1],
    "a negative quantity is refused": call({"sku": "HOOK-3", "quantity": -1})[0] == 422,
    "the refused item changed nothing": new in call()[1],
}
for name, passed in checks.items():
    print("%s: %s" % ("ok" if passed else "FAILED", name))
sys.exit(not all(checks.values()))
```

## Requisitos

1. `compose.yaml` tem só o que os dois ambientes compartilham. Sozinho, não publica nenhuma porta, não declara nenhum volume e não tem nome.
2. `compose.dev.yaml` chama o projeto de `stock-dev`. Ele acrescenta a porta 8080 da API em `127.0.0.1`, a rede `front` para a API e o volume `data` para o banco.
3. No desenvolvimento, uma mudança em `stockyard-postgresql/app` cria uma imagem nova com `docker compose watch`. O container continua só de leitura.
4. `compose.test.yaml` chama o projeto de `stock-test`. Ele não publica nada, e todos os serviços dele estão só em `back`.
5. Nos testes, os arquivos do banco ficam na memória: um `tmpfs` com as opções `uid=70,gid=70,mode=0700,size=256m`, nesta ordem.
6. O serviço `tests` espera uma API saudável e só inicia com `docker compose run`.
7. Os dois ambientes podem rodar ao mesmo tempo, e parar os testes não muda nada no desenvolvimento.

## Como começar

Os arquivos Compose estão em `practice/m09/development-and-test-environments/start`. Antes de editar, faça uma tabela com três colunas: os dois, só desenvolvimento, só testes. Coloque nela cada porta, rede, volume e nome de `compose.yaml`. A tabela é quase a solução.

Crie o arquivo da senha e veja o que o Compose entende para cada ambiente. `config` não inicia nada:

```bash
python -c "import sys; sys.path.insert(0, 'stockyard-postgresql'); import start; start.create_password()"
cd practice/m09/development-and-test-environments/start
docker compose --file compose.yaml --file compose.dev.yaml config
docker compose --file compose.yaml --file compose.test.yaml config
```

Compare a primeira linha e o final dos dois resultados. Qual volume os testes usariam hoje? Um nome pode estar em qualquer um dos arquivos, e o último arquivo vence.

## Confira seu trabalho

A partir da pasta principal do guia:

```bash
python practice/check.py m09/development-and-test-environments
python practice/check.py m09/development-and-test-environments --run
```

O verificador lê os dois ambientes. Uma linha que começa com `[test]` é sobre `compose.yaml` com `compose.test.yaml`, e as outras são sobre o desenvolvimento. No começo, há 7. Com `--run`, ele chama a API de desenvolvimento pela porta dela e depois inicia o ambiente de teste e executa os testes.

Ele usa nomes de projeto próprios, então não prova o requisito 7, e não testa o `watch`. Faça os dois à mão: guarde um item no desenvolvimento, execute os testes, pare-os e peça o item. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Separação | Depende de uma opção que uma pessoa digita | Os arquivos dão o nome a cada ambiente | Você mostra os dois rodando, e o item que sobreviveu |
| Arquivo de base | Tem coisas que um ambiente precisa remover | Tem só o que os dois usam | Esquecer o segundo arquivo não abre nada |
| Dados dos testes | Ficam em um volume | Terminam com o container | Você explica por que os testes recusam um banco usado |
| Desenvolvimento | O código muda dentro de um container com menos proteções | `watch` cria uma imagem nova | Você compara o tempo de `rebuild` com as proteções que `sync` custaria |

## Extensões

1. Execute `tests` duas vezes sem parar o ambiente. A segunda vez falha. É um defeito dos testes?
2. O que acontece se você der os três arquivos ao Compose ao mesmo tempo? Use `config` para descobrir e diga quem deveria perceber.
3. Os arquivos são longos de digitar. Como você deixa os dois comandos curtos sem trazer o perigo de volta?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
