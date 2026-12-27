# Nomes de serviço e DNS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Acessar um serviço pelo nome e diagnosticar um nome que não resolve

## Pré-requisitos

[Redes próprias](../user-defined-networks/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

Programas se conectam a endereços, não a nomes. DNS é o serviço que transforma um nome em endereço. Em uma rede que você cria, a própria engine responde a essas perguntas, no endereço `127.0.0.11` de cada container. Se o nome não é de um container, ela passa a pergunta ao DNS da máquina.

Em cada rede, um container em execução atende pelo nome e pelos aliases. Um alias, dado com `--network-alias`, é um segundo nome que diz o que o serviço faz. Ele permite trocar `stock-v1` por `stock-v2` enquanto quem chama continua usando `stock`. No Compose, o nome do serviço funciona do mesmo jeito.

Um nome não resolve por um destes quatro motivos:

1. Está escrito errado.
2. Quem chama está na `bridge` padrão, que não tem nomes.
3. Os dois containers estão em redes diferentes.
4. O container que tem o nome não está rodando.

## Exemplos

Inicie a primeira versão com o alias `stock` e um cliente na mesma rede. O cliente pergunta o endereço do alias e depois o chama:

```bash
docker network create names-net
docker build --tag names-api:1 stockyard
docker run --detach --name names-v1 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker run --detach --name names-client --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

Troque a versão. O cliente não muda nem reinicia:

```bash
docker run --detach --name names-v2 --network names-net --network-alias stock --cap-drop ALL names-api:1
docker rm --force names-v1
docker exec names-client python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import urllib.request as u; print(u.urlopen('http://stock:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

As duas respostas antes da troca e as duas depois dela. Os seus endereços podem ser outros:

```text
172.18.0.2
{"status": "ok"}
172.18.0.4
{"status": "ok"}
```

O endereço mudou, e o nome não. Quem escreveu o endereço IP em uma configuração estaria agora chamando ninguém. Mantenha `names-v2` e `names-client`.

## Erros comuns

Ler "Connection refused" como problema de nome: se a conexão foi recusada, o nome já foi resolvido. Ler "Temporary failure in name resolution" como algo que passa com o tempo: em uma rede do Docker, costuma ser um dos quatro motivos. Um programa que guarda o primeiro endereço na memória: depois de uma troca, ele precisa perguntar de novo ou ser reiniciado.

## Segurança

Um nome não é uma identidade. Qualquer container da rede pode receber o alias `stock`, e, se dois o tiverem, as chamadas podem ir para qualquer um deles. Decida quem entra na rede e não trate um nome como senha.

## Atividade guiada

Inicie mais um container, `names-orders`, e depois execute quatro chamadas que falham:

```bash
docker run --detach --name names-orders --network names-net --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(open('/srv/orders.csv').read())"
docker exec names-client python -c "import socket; print(socket.gethostbyname('stok'))"
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; print(socket.gethostbyname('stock'))"
docker exec names-client python -c "import socket; print(socket.gethostbyname('names-orders'))"
docker exec names-client python -c "import socket; socket.create_connection(('stock', 9999), 3)"
```

Uma das quatro não é um problema de nome. Qual delas, e como a mensagem mostra isso? Para as outras três, escolha o motivo na lista acima e encontre um comando que o prove. Compare com a [resposta](../answers/README.pt-BR.md#nomes-de-serviço-e-dns).

## Resumo

Na sua própria rede, um container atende pelo nome e pelos aliases enquanto roda. Use um alias para a função e deixe o endereço mudar. Quando um nome falha, confira a escrita, as redes e o estado do container, nessa ordem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Redes próprias](../user-defined-networks/README.pt-BR.md) · [Próxima: Isolar serviços](../isolating-services/README.pt-BR.md)
