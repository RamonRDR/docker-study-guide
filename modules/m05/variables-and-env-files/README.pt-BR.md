# Variáveis e arquivos .env

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Prever o valor final de uma variável e manter valores privados fora do Git

## Pré-requisitos

[Ordem de início e prontidão](../startup-order/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Duas coisas diferentes são chamadas de variáveis no Compose, e a maioria das surpresas vem de misturar as duas.

- **Preencher o arquivo.** Antes de qualquer coisa, o Compose substitui cada `${NAME}` no arquivo Compose. Ele procura primeiro no seu terminal, depois no arquivo `.env` ao lado do `compose.yaml` e, por fim, usa o padrão depois de `:-`.
- **Preencher o container.** O programa recebe só o que o serviço dá a ele, por `environment` ou pelos arquivos em `env_file`, mais o `ENV` da imagem.

Portanto, um nome no `.env` não entra no container sozinho. Quando o mesmo nome chega ao container por vários caminhos, vence o primeiro desta lista:

1. `docker compose run --env`, para uma execução.
2. `environment` no serviço.
3. `env_file` no serviço.
4. `ENV` no Dockerfile.

`${NAME:?message}` não tem padrão: o Compose para e mostra a mensagem se o valor faltar. Use para valores que ninguém deve adivinhar. A página do Docker sobre [precedência](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/) tem todos os casos.

## Exemplos

O programa em `practice/m05/variables-and-env-files/example` imprime quatro configurações. Elas vêm destes quatro arquivos, resumidos:

```text
Dockerfile     ENV WAREHOUSE=north LOW_STOCK=10 LABEL_COLOR=gray
settings.env   LOW_STOCK=20
               LABEL_COLOR=blue
.env.example   WAREHOUSE=south
               LABEL_COLOR=green
               SUPPLIER_TOKEN=fake-token-1234
compose.yaml   env_file: settings.env
               LABEL_COLOR: ${LABEL_COLOR:-white}
               SUPPLIER_TOKEN: ${SUPPLIER_TOKEN:?copy .env.example to .env}
```

`.env.example` vai para o Git e mostra quais nomes são necessários. Cada pessoa copia para `.env`, que fica na máquina. `config --quiet` só confere o arquivo, então execute antes e depois da cópia:

```bash
cd practice/m05/variables-and-env-files/example
docker compose config --quiet
cp .env.example .env
docker compose config --quiet
docker compose build --quiet
docker compose run --rm show
git check-ignore --verbose .env
```

## Resultados esperados

O primeiro comando para com esta mensagem e, depois da cópia, não mostra nada:

```text
error while interpolating services.show.environment.SUPPLIER_TOKEN: required variable SUPPLIER_TOKEN is missing a value: copy .env.example to .env
```

O programa mostra:

```text
WAREHOUSE=north
LOW_STOCK=20
LABEL_COLOR=green
SUPPLIER_TOKEN: 15 characters
```

`LOW_STOCK` vem de `env_file`, que vence a imagem. `LABEL_COLOR` vem do `.env`, por meio de `environment`, que vence `env_file`. `WAREHOUSE` continua `north`: o `.env` diz `south`, mas nenhuma linha do arquivo Compose usa esse valor.

O último comando diz qual linha do `.gitignore` mantém o `.env` fora do Git.

## Erros comuns

Colocar um valor no `.env` e esperar que o programa o veja: cite também em `environment`. Esquecer uma variável definida no terminal horas antes: ela vence o `.env`, sem aviso. Criar o `.gitignore` depois do primeiro commit: o Git continua acompanhando um arquivo que já conhece.

## Segurança

O `.env` mantém um valor fora do Git, mas não é um cofre. O valor pode ser lido no arquivo, no `docker inspect` e na saída de `docker compose config`. `docker compose config --environment` mostra também todas as variáveis do seu terminal, então não cole essas saídas em uma issue. Se uma senha real já esteve em um commit, troque a senha: apagar o arquivo não a remove do histórico.

## Atividade guiada

Escreva as quatro linhas que você espera em cada caso. O caso 1 define uma variável no terminal e dá outra a uma única execução. No Bash:

```bash
export LABEL_COLOR=red
docker compose run --rm --env LOW_STOCK=5 show
unset LABEL_COLOR
```

No PowerShell:

```powershell
$env:LABEL_COLOR = "red"
docker compose run --rm --env LOW_STOCK=5 show
Remove-Item Env:LABEL_COLOR
```

Para o caso 2, apague a linha `LABEL_COLOR=green` do seu `.env`. A cor agora é `blue`, `gray` ou `white`? Execute:

```bash
docker compose run --rm show
```

Para o caso 3, faça o programa mostrar `WAREHOUSE=south` com uma linha nova no `compose.yaml`, sem escrever `south` ali. Compare com a [resposta](../answers/README.pt-BR.md#variáveis-e-arquivos-env).

## Resumo

O terminal e o `.env` preenchem o arquivo Compose; `environment` e `env_file` preenchem o container. Para prever um valor, primeiro resolva `${NAME}` e depois aplique a ordem. Faça commit do `.env.example`, nunca do `.env`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ordem de início e prontidão](../startup-order/README.pt-BR.md) · [Próxima: Overrides e perfis](../overrides-and-profiles/README.pt-BR.md)
