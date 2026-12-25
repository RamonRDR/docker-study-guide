# O projeto Stockyard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Localizar a API, o Dockerfile e o arquivo Compose do Stockyard e dizer o que cada um faz

## Pré-requisitos

[Seu primeiro container](../first-container/README.pt-BR.md), Python 3.12 na máquina para o verificador, e uma cópia deste repositório feita com `git clone` ou baixada do GitHub como arquivo ZIP. Abra o terminal na pasta principal do repositório.

## Conceitos

O Stockyard é o projeto do guia inteiro: uma API de estoque pequena e fictícia. Três arquivos importam agora, todos na pasta `stockyard`:

- `app/server.py` é a **API**, o programa. Ela responde a `GET /health`, `GET /items` e `POST /items`, e guarda os itens em um arquivo SQLite.
- `Dockerfile` é a **receita da imagem**: o que entra no pacote e como o programa inicia.
- `compose.yaml` descreve **como executar**: qual porta abrir, onde guardar os dados e quais permissões retirar.

## Exemplos

Leia o [Dockerfile](../../../stockyard/Dockerfile) de cima para baixo. Estas são as linhas principais:

| Linha | O que faz |
|---|---|
| `FROM python:3.12-slim@sha256:…` | Parte de uma imagem que já tem Python |
| `COPY app ./app` | Coloca o código da API na imagem |
| `USER 10001:10001` | Executa o programa com um usuário comum, não como root |
| `CMD ["python", "-m", "app.server"]` | Diz qual processo inicia |

Agora leia o [compose.yaml](../../../stockyard/compose.yaml). `build: .` aponta para o Dockerfile da mesma pasta, `ports` liga uma porta da máquina a uma porta do container, e `volumes` guarda a pasta `/data` fora do container. Você vai escrever arquivos assim no M02 e no M05. Por enquanto, basta encontrar o que cada um decide.

## Resultados esperados

Você consegue responder pelos arquivos, sem executar nada: a API escuta na porta 8080 dentro do container, o usuário é o 10001, e os dados ficam na pasta `/data`, no volume chamado `data`.

## Erros comuns

Procurar a porta só no código: o Compose decide qual porta da máquina é usada. Mudar o `server.py` e esperar que um container que já existe mude: a imagem tem uma cópia, então ela precisa ser construída de novo. Pensar que o `compose.yaml` substitui o Dockerfile: um executa, o outro constrói.

## Segurança

Edite só os arquivos da pasta `start` de cada exercício e deixe os da pasta `stockyard` como estão. Sem `--run`, o verificador só lê o seu arquivo. Com `--run`, ele também constrói uma imagem, inicia um container sem rede e remove os dois. Passar no verificador não prova que uma imagem é segura.

## Atividade guiada

Alguém apagou duas linhas de uma cópia do Dockerfile, `practice/m00/the-stockyard-project/start/Dockerfile`. Execute o verificador e leia os dois problemas:

```bash
python practice/check.py m00/the-stockyard-project
```

```text
Checking practice/m00/the-stockyard-project/start/Dockerfile
problem: the final stage runs as root
problem: missing instruction: COPY app ./app
Result: 2 problem(s).
```

Diga o que faz cada linha que falta, coloque as duas no lugar certo e execute o verificador de novo. Com o Docker rodando, acrescente `--run` para construir a imagem e testar. Compare com a [resposta](../answers/README.pt-BR.md#o-projeto-stockyard).

## Resumo

A API é o programa, o Dockerfile diz como empacotar, e o arquivo Compose diz como executar. Para responder a uma pergunta sobre um projeto em containers, pergunte primeiro qual dos três decide.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu primeiro container](../first-container/README.pt-BR.md) · [Próxima: Executar o Stockyard](../running-stockyard/README.pt-BR.md)
