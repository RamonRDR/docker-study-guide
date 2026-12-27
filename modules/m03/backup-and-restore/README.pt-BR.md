# Backup e restauração de volumes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer o backup de um volume, restaurá-lo em outro e conferir os dados

## Pré-requisitos

[Containers só de leitura e tmpfs](../tmpfs-and-read-only/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

Um volume tem só uma cópia dos dados, dentro da engine. Um backup é outra cópia, em outro lugar, que você sabe restaurar. Um arquivo que ninguém restaurou é só uma esperança.

O método usa um container temporário para cada direção:

1. Pare o programa que grava no volume. Um banco de dados copiado no meio de uma gravação pode ficar corrompido.
2. Um container monta o volume com `readonly` e junta os arquivos dele em um arquivo tar. `docker cp` leva esse arquivo para a máquina.
3. Outro container recebe o arquivo tar e o extrai em um volume novo.
4. Você lê os dados do volume novo e compara com o original.

`docker cp` também funciona com um container parado e evita montar uma pasta da máquina para gravação.

## Exemplos

Crie um volume com um estoque fictício. Nenhum serviço está usando o volume:

```bash
docker build --tag backup-api:1 stockyard
docker volume create backup-stock
docker run --rm --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data backup-api:1 python -c "from app.server import connect; c = connect('/data/stockyard.db'); c.executemany('INSERT INTO items VALUES (?, ?)', [('BOLT-M8', 12), ('NUT-M8', 30)]); c.commit()"
```

Faça o backup. `-c` cria, `-v` lista os arquivos, `-f` dá o nome do arquivo tar, e `-C /data .` significa "tudo o que está em `/data`":

```bash
docker run --name backup-maker --cap-drop ALL --mount type=volume,src=backup-stock,dst=/data,readonly backup-api:1 tar -cvf /tmp/stock.tar -C /data .
docker cp backup-maker:/tmp/stock.tar modules/m03/backup-and-restore/stock.tar
docker rm backup-maker
```

Restaure em um volume novo. `docker create` prepara o container sem iniciar, para que o arquivo possa entrar antes. Depois, leia os dados:

```bash
docker volume create backup-restored
docker create --name backup-reader --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 tar -xvf /tmp/stock.tar -C /data
docker cp modules/m03/backup-and-restore/stock.tar backup-reader:/tmp/stock.tar
docker start --attach backup-reader
docker rm backup-reader
docker run --rm --cap-drop ALL --mount type=volume,src=backup-restored,dst=/data backup-api:1 python -c "from app.server import connect; print(connect('/data/stockyard.db').execute('SELECT * FROM items').fetchall())"
```

## Resultados esperados

Os dois comandos tar listam o mesmo conteúdo, e o último comando prova a restauração:

```text
./
./stockyard.db
[('BOLT-M8', 12), ('NUT-M8', 30)]
```

## Erros comuns

Confiar no código de saída do tar: ele diz que um arquivo foi gravado, não que ele tem os seus dados. Restaurar por cima do volume original: se o backup estiver ruim, você perde os dois; use um volume novo. Deixar o único backup no mesmo disco do volume.

## Segurança

Um backup tem os mesmos dados do volume, sem a proteção dele: quem lê o arquivo lê tudo. Aqui os dados são fictícios. Não faça commit do arquivo tar e apague-o no fim. Para um servidor de banco de dados, como o PostgreSQL, use a ferramenta de backup dele em vez de copiar os arquivos.

## Atividade guiada

Este é o comando de backup que uma pessoa da equipe executa toda sexta-feira. Ele tem um pequeno erro. Antes de executar, preveja o código de saída e o que o arquivo tar vai conter:

```bash
docker run --name backup-friday --cap-drop ALL --mount type=volume,src=backup-stok,dst=/data,readonly backup-api:1 tar -cvf /tmp/friday.tar -C /data .
docker inspect --format "{{.State.ExitCode}}" backup-friday
docker rm backup-friday
```

Qual passo do método encontraria o problema, e o que ele mostraria? Escreva uma verificação que faça o backup parar quando o volume não existe. No fim, remova pelo nome o que esta aula criou. Compare com a [resposta](../answers/README.pt-BR.md#backup-e-restauração-de-volumes).

## Resumo

Pare quem grava, copie o volume para um arquivo tar, leve-o para fora da engine, restaure em um volume novo e compare os dados. A restauração é a parte que prova o backup.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Containers só de leitura e tmpfs](../tmpfs-and-read-only/README.pt-BR.md)
