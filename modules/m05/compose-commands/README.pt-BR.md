# Comandos diários do Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar up, ps, logs, exec, stop e down e dizer o que cada um mantém ou remove

## Pré-requisitos

[Seu primeiro arquivo Compose](../first-compose-file/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Seis comandos cobrem a maioria dos dias. Eles diferem no que tocam:

| Comando | O que faz | O que mantém ou remove |
|---|---|---|
| `up` | Cria o que falta e inicia | Mantém um container que já está certo |
| `ps` | Lista os containers do projeto que estão rodando; `--all` inclui os parados | Não muda nada |
| `logs` | Mostra o que os serviços imprimiram | Não muda nada |
| `exec` | Roda mais um processo em um serviço ativo | Mantém o container; uma mudança feita dentro fica só nele |
| `stop` | Termina os processos | Mantém containers, logs, redes e volumes |
| `down` | Para e remove | Remove containers, logs e redes; mantém volumes e imagens |

Esses comandos trabalham com serviços, então você escreve `journal` e não o nome longo do container. Eles agem só no projeto do arquivo, e os outros projetos da máquina ficam como estão.

## Exemplos

O projeto em `practice/m05/compose-commands/example` tem um serviço. A cada início, ele acrescenta uma linha a um arquivo em um volume e imprime quantas linhas existem. Entre na pasta, onde o Compose encontra o `compose.yaml` sozinho:

```bash
cd practice/m05/compose-commands/example
docker compose up --build --detach
docker compose ps
docker compose exec journal id
docker compose exec journal cat /data/journal.txt
docker compose logs
```

Agora pare e pergunte de novo:

```bash
docker compose stop
docker compose ps
docker compose ps --all
docker compose exec journal id
```

## Resultados esperados

O primeiro `ps`, sem algumas colunas, e as respostas de `exec` e `logs`:

```text
NAME                      SERVICE   STATUS
shift-journal-journal-1   journal   Up 2 seconds

uid=10001 gid=10001 groups=10001
start
journal-1  | start 1
```

Depois do `stop`, `ps` mostra só o cabeçalho, e `ps --all` mostra o container como `Exited (0)`. O último comando falha, porque não há um processo ao qual se juntar:

```text
service "journal" is not running
```

## Erros comuns

Ler um `ps` vazio como "o projeto foi removido": use `ps --all` antes de concluir. Executar `down` para olhar os logs depois: `down` apaga os logs, então leia antes. Esquecer `--detach` e apertar Ctrl+C: o Compose para os serviços, mas não remove.

## Segurança

`down --volumes` apaga os dados do projeto sem perguntar. Antes de usar, execute `docker compose ps --all` e confira se você está no projeto certo. `exec` entra como o usuário do serviço; mantenha assim, sem `--user root`.

## Atividade guiada

O serviço está parado, e o diário dele tem uma linha. Para cada `logs` abaixo, escreva todas as linhas que você espera ver. Depois, execute os comandos:

```bash
docker compose up --detach
docker compose logs
docker compose up --detach
docker compose logs
docker compose down
docker compose logs
docker compose up --detach
docker compose logs
docker compose down --volumes
docker compose up --detach
docker compose logs
```

Qual comando apagou o log, e qual apagou o diário? Por que o segundo `up` não mudou nada? Compare com a [resposta](../answers/README.pt-BR.md#comandos-diários-do-compose), que também faz a limpeza.

## Resumo

`up` leva o projeto ao que o arquivo diz, `ps`, `logs` e `exec` permitem olhar, `stop` mantém tudo, e `down` remove os containers com os logs deles. Só `--volumes` apaga os dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu primeiro arquivo Compose](../first-compose-file/README.pt-BR.md) · [Próxima: Vários serviços](../services-and-networks/README.pt-BR.md)
