# Variáveis de ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar a mesma imagem para dois usos com variáveis de ambiente

## Pré-requisitos

[Revisar um Dockerfile](../../m02/reviewing-a-dockerfile/README.pt-BR.md), com o Docker rodando e o terminal na pasta principal do repositório.

## Conceitos

A loja e a sala de treinamento precisam da mesma API com dados diferentes. Construir uma imagem para cada uma daria dois pacotes para testar. É melhor construir uma vez e passar de fora o que muda, em variáveis de ambiente: nomes com um valor de texto que um processo recebe quando inicia.

O valor pode vir de dois lugares:

- `ENV` no Dockerfile dá um valor padrão a todos os containers da imagem.
- `--env` no `docker run`, ou `environment` no Compose, dá um valor a um container e vence o padrão.

Os valores ficam fixos quando o container é criado. Para mudar um deles, crie outro container. E uma variável só tem efeito se o programa ler exatamente aquele nome.

## Exemplos

A imagem do Stockyard tem o padrão `STOCKYARD_DB=/data/stockyard.db`. Construa com um nome desta aula e inicie para dois usos:

```bash
docker build --tag config-api:1 stockyard
docker run --detach --name config-shop --cap-drop ALL config-api:1
docker run --detach --name config-training --cap-drop ALL --env STOCKYARD_DB=/tmp/training.db config-api:1
```

Pergunte a cada processo qual arquivo ele usa e depois leia as variáveis de fora:

```bash
docker exec config-shop python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker exec config-training python -c "import os; print(os.environ['STOCKYARD_DB'])"
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" config-training
docker rm --force config-shop config-training
docker image rm config-api:1
```

## Resultados esperados

Uma imagem, duas configurações:

```text
/data/stockyard.db
/tmp/training.db
```

`docker inspect` lista todas as variáveis, sem entrar no container. Só as do Stockyard:

```text
STOCKYARD_DB=/tmp/training.db
STOCKYARD_HOST=0.0.0.0
STOCKYARD_PORT=8080
```

## Erros comuns

Errar a grafia de um nome: o programa não o conhece e usa o padrão, em geral sem avisar. Colocar `--env` depois do nome da imagem: ele vira parte do comando do container. Mudar `STOCKYARD_PORT` dentro do container para liberar uma porta da máquina: a porta da máquina é escolhida em `ports`.

## Segurança

Não coloque senhas nem tokens em variáveis de ambiente de uma imagem ou de um container. Você acabou de ver que `docker inspect` mostra todos os valores, e programas costumam imprimir as variáveis em relatórios de erro. O M07 apresenta uma alternativa.

## Atividade guiada

O arquivo `practice/m03/environment-variables/start/compose.yaml` deveria iniciar uma API de treinamento que guarda os dados em `/data/training.db`. Alguém definiu duas variáveis, e as duas estão erradas. Leia o bloco `environment` e preveja o que cada uma causa. Depois, execute:

```bash
python practice/check.py m03/environment-variables
```

```text
Checking practice/m03/environment-variables/start/compose.yaml
problem: api: STOCKYARD_DB is not /data/training.db
problem: api: STOCKYARD_PORT is not 8080
Result: 2 problem(s).
```

Corrija as duas linhas, sem apagar nenhuma, e execute o verificador com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#variáveis-de-ambiente).

## Resumo

Construa uma vez e configure cada container de fora. `ENV` dá o padrão, e `--env` ou `environment` o substitui em um container. Os nomes precisam ser os que o programa lê, e os valores são visíveis para quem pode usar a engine.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Tempo de build e de execução](../build-args-and-runtime/README.pt-BR.md)
