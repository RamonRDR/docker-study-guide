# M01: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Imagem e container

Os comandos imprimem `1`, `2`, `1` e `3`.

- O primeiro container cria o arquivo e conta um.
- `docker start` usa o mesmo container, então o arquivo continua na camada dele e a conta dá dois.
- `count-b` é um container novo. A camada dele está vazia, então ele começa em um.
- De volta ao `count-a`, a conta segue para três. O que `count-b` fez não tem efeito ali.

Um terceiro container imprimiria `1`, porque a imagem nunca recebeu o arquivo. Limpe com:

```bash
docker rm count-a count-b
```

[Voltar para a aula](../image-and-container/README.pt-BR.md)

## Ciclo de vida do container

1. `docker create`: `created`. Nada roda ainda.
2. O primeiro `docker start`: `running`.
3. O segundo `docker start`: continua `running`, sem erro. O container já está no estado que você pediu, e nenhum segundo processo inicia.
4. `docker wait`: `exited`. Ele imprime `0`, porque o programa terminou bem.
5. `docker stop`: continua `exited`, sem erro. O código de saída continua 0, porque não havia nada para parar.
6. `docker start --attach`: `running` por 8 segundos, imprime `done` e depois `exited`.
7. `docker logs`: não muda o estado. Mostra `done` duas vezes, porque o mesmo container rodou duas vezes e guarda um só log.
8. `docker rm`: nenhum estado. O container, a camada e o log dele desapareceram.
9. O último `docker start`: o único erro, "No such container: cycle".

[Voltar para a aula](../container-lifecycle/README.pt-BR.md)

## Primeiro e segundo plano

O primeiro `docker logs` não mostra nada, e o segundo mostra os três últimos pedidos. O programa sempre funcionou. Quando a saída não vai para um terminal, o Python guarda o texto na memória e escreve em blocos grandes, então a engine não recebeu nada até o fim.

Falta o `-u`, que faz o Python escrever na hora. A variável `PYTHONUNBUFFERED=1` faz o mesmo, e o Dockerfile do Stockyard a define. Remova o container e use o comando corrigido:

```bash
docker rm orders-quiet
docker run --detach --name orders-quiet --user 10001 --cap-drop ALL practice-python:3.12 python -u -c "import time; [(print('order', n), time.sleep(1)) for n in range(1, 31)]"
docker logs orders-quiet
docker wait orders-quiet
docker rm orders-quiet
```

O relatório e a versão são tarefas curtas cujo resultado você quer ver: primeiro plano, com `--rm`. A API é um serviço: segundo plano, com um nome, e `docker logs` quando precisar.

[Voltar para a aula](../foreground-and-detached/README.pt-BR.md)

## Olhar por dentro

As perguntas 1 e 3 são sobre o registro da engine, então `inspect` responde. As perguntas 2 e 4 são sobre o que existe e acontece dentro, então precisam de `exec`:

```bash
docker inspect --format "{{.State.StartedAt}}" shelf-web
docker exec shelf-web python --version
docker inspect --format "{{.Config.WorkingDir}}" shelf-web
docker exec shelf-web python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/').status)"
docker diff shelf-web
```

As respostas são a sua hora de início, `Python 3.12.16`, `/srv` e `200`, e `docker diff` não imprime nada. Depois do comando que grava um arquivo, ele imprime:

```text
C /tmp
A /tmp/fix.txt
```

Esse container agora é diferente de todos os outros da mesma imagem. Remova-o; a parada leva cerca de 10 segundos:

```bash
docker stop shelf-web
docker rm shelf-web
```

[Voltar para a aula](../exec-and-inspect/README.pt-BR.md)

## Camadas da imagem

A imagem não mostra o arquivo, mas tem o tamanho dele. `ls` lista só `prepare.py`, `show.py` e `stock.txt`, e o histórico tem os 50 MB na etapa anterior ao `rm`:

```text
8.19kB    RUN /bin/sh -c rm supplier.bin # buildkit
50.1MB    RUN /bin/sh -c python prepare.py # buildkit
```

A etapa corrigida cria e apaga o arquivo antes de a camada ser salva:

```dockerfile
RUN python prepare.py && rm supplier.bin
```

`&&` executa o segundo comando só se o primeiro funcionou. Construa, compare e remova as duas imagens:

```bash
docker build --tag layers-light:1 practice/m01/layers/start
docker image ls --filter "reference=layers-*"
docker image rm layers-heavy:1 layers-light:1
```

Com o Docker 29, sem algumas colunas:

```text
IMAGE            DISK USAGE   CONTENT SIZE
layers-heavy:1        278MB         93.3MB
layers-light:1        178MB         43.3MB
```

O tamanho do conteúdo é o que viaja em um download, comprimido: 50 MB a menos. O uso de disco conta também os arquivos descompactados para uso, então ali a diferença é o dobro. O arquivo completo está [aqui](../../../practice/m01/layers/answer/Dockerfile).

[Voltar para a aula](../layers/README.pt-BR.md)

## Tags e digests

`tag-new` imprime `True`, porque a tag já apontava para a segunda imagem. `tag-old` imprime `False`: um container mantém a imagem com que foi criado, mesmo que a tag mude depois. O último comando mostra o mesmo nome com duas identidades. O seu segundo valor é diferente, e aqui eles estão encurtados:

```text
tag-demo:stable sha256:df5f432ededef71d…
tag-demo:stable sha256:574b7ad4c2768d67…
```

Então "usa `tag-demo:stable`" não basta para saber o que está rodando. A referência que sempre dá a primeira imagem tem o digest dela: `python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76`. Limpe:

```bash
docker rm tag-old tag-change tag-new
docker image rm tag-demo:stable
```

[Voltar para a aula](../tags-and-digests/README.pt-BR.md)

## Escolher uma imagem de base

Sobre `python:latest`:

- **Origem:** boa, é uma imagem oficial.
- **Suporte:** desconhecido só pelo arquivo. Ninguém sabe dizer qual Python é sem consultar o registry naquele dia.
- **Compatibilidade:** boa hoje, com glibc, mas uma versão nova do Python pode quebrar uma biblioteca sem nenhuma mudança no seu código.
- **Tamanho:** ruim. É a variante completa, centenas de MB para um programa que não precisa de nenhuma das ferramentas dela.

O compilador também não serve para nada: o programa não tem o que compilar, e a variante completa já inclui um. O arquivo corrigido começa com:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```

A linha `RUN` sai, e o resto fica. O arquivo completo está [aqui](../../../practice/m01/choosing-base-images/answer/Dockerfile). O container imprime:

```text
BOLT-M8, shelf 4
Python 3.12
C library: glibc
```

[Voltar para a aula](../choosing-base-images/README.pt-BR.md)

## Registries e limites de download

1. `docker.io`, `library`, `postgres`, `17-alpine`. É uma imagem oficial.
2. `docker.io`, `pyth0n`, `python`, `3.12-slim`. Confira esta primeiro: o dono está escrito com um zero e não é `library`. O resto do nome parece certo, e esse é o truque.
3. `registry.example.com`, `stockyard`, `labels`, `1.0`. O ponto mostra que a primeira parte é um registry.
4. `localhost:5000`, sem namespace, `labels`, `latest`. Aqui `5000` é a porta do registry, não uma tag. `library` só é completado para o Docker Hub.

O último comando falha com "No such image: stockyard/labels:latest". Nenhum dos dois comandos escreveu uma tag, então o Docker usou `latest`. O segundo `docker tag` também não tinha tag e criou `latest`; o primeiro criou só `1.0`. Remova os dois nomes; a imagem fica, porque `practice-python:3.12` ainda aponta para ela:

```bash
docker image rm stockyard/labels:1.0 localhost:5000/labels
```

[Voltar para a aula](../registries-and-pulls/README.pt-BR.md)
