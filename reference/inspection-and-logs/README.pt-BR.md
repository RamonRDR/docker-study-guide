# Inspeção e logs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Comandos e opções que mostram o que aconteceu, sem alterar o container.

## `docker logs`

Mostra o que o processo principal escreveu na saída padrão e na de erro. `--tail` limita as linhas, `--since` o tempo, e `--follow` continua mostrando as novas.

**Sintaxe**

```text
docker logs [OPTIONS] CONTAINER
```

**Exemplo**

```bash
docker logs --since 10m --tail 20 --timestamps orders
```

**Observação:** Um programa que grava em um arquivo dentro do container deixa este log vazio. O log se perde quando o container é removido.

**Aula:** [Logs úteis](../../modules/m08/useful-logs/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/logs/)

## `docker run --log-opt`

Define opções do log, como o tamanho máximo. No Compose, use `logging` com `driver` e `options`.

**Sintaxe**

```text
docker run --log-driver DRIVER --log-opt NAME=VALUE IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name orders-small --log-driver json-file --log-opt max-size=1m --log-opt max-file=3 --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "print('order 1')"
```

**Observação:** Com `json-file`, o padrão da engine, o log cresce sem limite se faltar `max-size`. As opções são fixadas quando o container é criado, e as linhas mais antigas são apagadas no limite.

**Aula:** [Logs úteis](../../modules/m08/useful-logs/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/logging/drivers/json-file/)

## `docker inspect`

Mostra tudo o que a engine registrou sobre um container ou outro objeto. `--format` pede um campo.

**Sintaxe**

```text
docker inspect [--format TEMPLATE] NAME [NAME...]
```

**Exemplo**

```bash
docker inspect --format "{{.State.Status}} {{.State.ExitCode}} {{.State.OOMKilled}}" orders
```

**Observação:** A saída completa inclui as variáveis de ambiente, com qualquer senha que esteja nelas. Leia antes de compartilhar.

**Aula:** [Códigos de saída e estados](../../modules/m08/exit-codes-and-states/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/inspect/)

## `docker diff`

Lista os arquivos que um container acrescentou (`A`), alterou (`C`) ou apagou (`D`) na camada gravável dele.

**Sintaxe**

```text
docker diff CONTAINER
```

**Exemplo**

```bash
docker diff orders-old
```

**Observação:** Não mostra arquivos em volumes, bind mounts ou `tmpfs`. Uma resposta vazia não prova que o programa não gravou nada.

**Aula:** [Dados que desaparecem](../../modules/m03/ephemeral-data/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/diff/)

## `docker top`

Lista os processos de um container em execução como a máquina os vê, mesmo que a imagem não tenha o `ps`.

**Sintaxe**

```text
docker top CONTAINER [PS_OPTIONS]
```

**Exemplo**

```bash
docker top shelf-web
```

**Observação:** Os números dos processos são os da máquina, então o processo principal não aparece como 1. O usuário pode aparecer como número, ou com o nome que a máquina dá a esse número.

**Aula:** [Executar sem root](../../modules/m07/running-without-root/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/top/)

## `docker system df`

Mostra quanto disco as imagens, os containers, os volumes e o cache de build usam, e quanto poderia ser liberado. `--verbose` lista cada um.

**Sintaxe**

```text
docker system df [OPTIONS]
```

**Exemplo**

```bash
docker system df --verbose
```

**Observação:** "Reclaimable" quer dizer que nenhum container usa aquilo agora, não que você não precise. Um volume de um container removido pode ter a única cópia dos dados.

**Aula:** [Uso de disco e limpeza](../../modules/m08/disk-usage/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/system/df/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Opções de segurança](../security-options/README.pt-BR.md) · [Próxima: Comandos de limpeza](../cleanup-commands/README.pt-BR.md)
