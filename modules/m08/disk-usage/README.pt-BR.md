# Uso de disco e limpeza

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descobrir o que ocupa o disco e remover sem apagar dados ainda necessários

## Pré-requisitos

[Políticas de reinício](../restart-policies/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

[O que fica para trás](../../m00/daily-cleanup/README.pt-BR.md) removeu coisas pelo nome. Depois de meses de trabalho, há nomes demais. Primeiro descubra o que ocupa o disco e depois escolha a menor remoção que resolve.

`docker system df` divide o disco em imagens, containers, volumes e cache de build. A coluna `RECLAIMABLE` significa "não está em uso por um container". Ela não significa "não é necessário": os dados de um projeto parado com `down` também estão ali.

Cada comando `prune` remove tudo de um tipo que não está em uso, em todos os projetos da máquina:

| Comando | Remove | O que se perde |
|---|---|---|
| `docker builder prune` | Cache de build que nenhuma imagem usa; com `--all`, todo o cache sem uso | Tempo no próximo build |
| `docker image prune` | Imagens sem nome; com `--all`, todas as imagens sem container | Tempo para construir ou baixar |
| `docker container prune` | Todos os containers parados | Logs, códigos de saída e arquivos dentro deles |
| `docker volume prune` | Volumes sem uso e sem nome; com `--all`, também os que têm nome | **Dados**, sem volta |
| `docker network prune` | Redes sem container | Nada; o Compose cria de novo |
| `docker system prune` | Containers parados, redes, imagens sem nome e cache de build | O mesmo que nas linhas acima; volumes só com `--volumes`, e só os que não têm nome |

`--filter` limita um prune. Uma label é um nome com um valor que você põe em um objeto ao criá-lo, então um filtro por label alcança só o que você marcou. Este guia usa prune só nesta forma.

## Exemplos

Crie uma imagem, dois containers e dois volumes, todos com a label `disk.lesson=m08`. O Dockerfile da imagem tem a linha `LABEL disk.lesson=m08`:

```bash
docker build --tag disk-catalog:1 practice/m08/disk-usage/example
docker volume create --label disk.lesson=m08 disk-scratch
docker volume create --label disk.lesson=m08 --label disk.keep=yes disk-orders
docker run --name disk-catalog --label disk.lesson=m08 --cap-drop ALL disk-catalog:1
docker run --name disk-export --label disk.lesson=m08 --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/export.csv', 'wb').write(bytes(20_000_000))"
```

Olhe o conjunto e depois os objetos desta aula. `--size` mostra o que cada container escreveu na própria camada:

```bash
docker system df
docker ps --all --size --filter label=disk.lesson=m08 --format "{{.Names}}: {{.Size}}"
docker image ls --filter label=disk.lesson=m08
docker volume ls --filter label=disk.lesson=m08
```

## Resultados esperados

A primeira tabela conta tudo o que há na máquina, então a sua é diferente:

```text
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          23        2         1.403GB   1.101GB (78%)
Containers      3         0         20.02MB   20.02MB (100%)
Local Volumes   2         0         0B        0B
Build Cache     237       0         530.6MB   293.8MB
```

Os objetos desta aula, sem algumas colunas:

```text
disk-export: 20MB (virtual 154MB)
disk-catalog: 4.1kB (virtual 164MB)

IMAGE            DISK USAGE   CONTENT SIZE
disk-catalog:1        238MB         73.4MB

DRIVER    VOLUME NAME
local     disk-orders
local     disk-scratch
```

`disk-export` guarda 20 MB na camada dele, embora tenha parado. O tamanho entre parênteses inclui a imagem, que é compartilhada.

## Erros comuns

Somar os tamanhos das imagens: as camadas compartilhadas contariam muitas vezes; o total de `docker system df` as conta uma vez. Remover uma imagem e ver pouco espaço voltar: as camadas podem ser de outra imagem ou ficar no cache de build. Olhar só as imagens quando o disco está cheio: os logs sem limite não aparecem em `docker system df`.

## Segurança

Um prune não tem como desfazer. Antes de cada um, execute o comando de lista com o mesmo filtro e leia todos os nomes. Se você esquecer o filtro, o comando alcança também os outros projetos. Sem `--force`, o Docker mostra um aviso e espera a sua resposta; leia. Os volumes ficam por último, um a um, depois de um backup.

## Atividade guiada

`disk-orders` tem dados de que a loja precisa, e o resto pode ir. Copie os comandos exatamente, com os filtros, e responda `y` a cada pergunta. Antes de cada um, escreva quais objetos ele remove:

```bash
docker image prune --all --filter label=disk.lesson=m08
docker container prune --filter label=disk.lesson=m08
docker image prune --all --filter label=disk.lesson=m08
docker volume prune --filter label=disk.lesson=m08
```

Dois deles não removem nada. Quais, e por quê? O próximo comando removeria os dois volumes, então não o execute: `docker volume prune --all --filter label=disk.lesson=m08`. Escreva um filtro que mantenha `disk-orders`, usando a segunda label dele. Compare com a [resposta](../answers/README.pt-BR.md#uso-de-disco-e-limpeza).

## Resumo

Meça com `docker system df` e lembre que recuperável não é o mesmo que inútil. Comece pelo cache de build e pelas imagens, que você pode criar de novo, e deixe os volumes por último. Liste com um filtro, leia os nomes e só então faça o prune com o mesmo filtro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Políticas de reinício](../restart-policies/README.pt-BR.md) · [Próxima: Diagnosticar um conjunto quebrado](../debugging-a-broken-stack/README.pt-BR.md)
