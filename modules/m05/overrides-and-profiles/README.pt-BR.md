# Overrides e perfis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar as configurações de desenvolvimento e teste sem copiar o arquivo inteiro

## Pré-requisitos

[Variáveis e arquivos .env](../variables-and-env-files/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Desenvolvimento e testes precisam de quase o mesmo projeto, com pequenas diferenças. Duas cópias do arquivo logo deixam de ser iguais. O Compose oferece duas formas de escrever só a diferença.

Um **override** é um segundo arquivo combinado por cima do primeiro. Se o nome dele é `compose.override.yaml`, o Compose o lê sozinho. Com `--file`, o Compose lê só os arquivos que você cita, nessa ordem. A combinação tem regras:

| O que está nos dois arquivos | Resultado |
|---|---|
| Um valor, como `image` ou `command` | O segundo arquivo vence |
| Nomes com valores, como `environment` | Juntos; para um nome igual, o segundo arquivo vence |
| Listas, como `ports` | Somadas; nada do primeiro arquivo desaparece |

Para retirar algo, escreva `!reset` antes do valor. Para trocar uma lista inteira, escreva `!override`. A [referência da combinação](https://docs.docker.com/reference/compose-file/merge/) tem os outros casos.

Um **perfil** marca um serviço como opcional. Ele está no arquivo, mas só inicia quando você pede o perfil dele ou cita o serviço.

## Exemplos

Em `practice/m05/overrides-and-profiles/example`, o `compose.yaml` tem a API sem porta publicada e um serviço opcional que guarda um item de exemplo. O override é curto:

```yaml
# Development: Compose adds this file by itself.
services:
  api:
    ports:
      - "127.0.0.1:8096:8080"
```

O serviço opcional, `sample`, tem estas linhas no `compose.yaml`:

```yaml
profiles:
  - demo
```

Compare os serviços com e sem o perfil, e a porta com e sem o override:

```bash
cd practice/m05/overrides-and-profiles/example
docker compose config --services
docker compose --profile demo config --services
docker compose up --build --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
docker compose --profile demo up sample
docker compose --file compose.yaml up --detach --wait
docker compose ps --format "{{.Service}} {{.Ports}}"
```

Remova tudo, com o perfil, e volte:

```bash
docker compose --profile demo down --volumes
docker image rm stock-modes:1
cd ../../../..
```

## Resultados esperados

A primeira lista tem só `api`, e a segunda tem `api` e `sample`. O primeiro `ps` mostra a porta do override:

```text
api 127.0.0.1:8096->8080/tcp
```

`sample` mostra `201`, a resposta da API a um item novo, e termina. Depois, `--file compose.yaml` deixa o override de fora. O Compose cria o container de novo, porque as configurações mudaram, e a porta não está mais publicada:

```text
api 8080/tcp
```

## Erros comuns

Usar `--file` só com o segundo arquivo: o Compose precisa também do primeiro, e a ordem importa. Executar `down` sem o perfil: o container de `sample` fica, porque o Compose deixa de fora os serviços de perfis que você não citou. Escrever um caminho no segundo arquivo como se ele começasse na própria pasta: os caminhos começam na pasta do primeiro arquivo.

## Segurança

Coloque as configurações seguras no primeiro arquivo e abra no segundo só o que o desenvolvimento precisa. Assim, um arquivo esquecido deixa o projeto mais fechado, não mais aberto. Os testes nunca devem tocar os dados do desenvolvimento: dê a eles outro nome de projeto com `--project-name`, para que os volumes também sejam outros.

## Atividade guiada

Em `practice/m05/overrides-and-profiles/start`, o `compose.yaml` publica uma porta e está correto. O arquivo `compose.test.yaml` deveria mudar duas coisas para os testes: nenhuma porta publicada e um banco temporário em `/tmp/test.db`. O autor dele escreveu:

```yaml
services:
  api:
    environment:
      STOCKYARD_DATABASE: /tmp/test.db
    ports: []
```

Use a tabela para prever o resultado da combinação. Depois, peça o resultado ao Compose e execute o verificador:

```bash
docker compose --file practice/m05/overrides-and-profiles/start/compose.yaml --file practice/m05/overrides-and-profiles/start/compose.test.yaml config
python practice/check.py m05/overrides-and-profiles
```

```text
Checking practice/m05/overrides-and-profiles/start/compose.test.yaml
problem: api: this service must not publish a port
problem: api: STOCKYARD_DB is not /tmp/test.db
Result: 2 problem(s).
```

Corrija só o `compose.test.yaml` e execute o verificador com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#overrides-e-perfis).

## Resumo

Escreva a parte comum uma vez. Use um override para configurações diferentes do mesmo serviço e um perfil para serviços que nem sempre são necessários. Listas são somadas, então use `!reset` ou `!override` para retirar algo, e veja o resultado com `config`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Variáveis e arquivos .env](../variables-and-env-files/README.pt-BR.md) · [Próxima: Reconstruir durante o desenvolvimento](../rebuild-and-watch/README.pt-BR.md)
