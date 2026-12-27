# O que localhost significa

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar por que localhost dentro de um container não é a máquina e corrigir um serviço que só escuta ali

## Pré-requisitos

[Publicar portas](../publishing-ports/README.pt-BR.md), com a porta 9100 livre e o terminal na pasta principal do repositório.

## Conceitos

`localhost` e `127.0.0.1` sempre significam "esta mesma máquina", e para um programa em um container a máquina é o container. Cada container tem o próprio `127.0.0.1`. O da sua máquina é outro, e o de cada um dos demais containers também.

Isso tem duas consequências:

- Um programa que **chama** `localhost` procura o serviço no próprio container.
- Um programa que **escuta** em `127.0.0.1` aceita só chamadas do próprio container. Uma porta publicada chega pelo outro endereço, o que o container tem na rede do Docker, e ali ninguém responde.

A solução comum é escutar em `0.0.0.0`, que significa "todos os endereços deste container". Isso não abre o serviço para a rede: essa decisão continua em `--publish`.

## Exemplos

A pasta `practice/m04/localhost-in-containers/start` tem um pequeno serviço de preços. Construa a imagem, publique a porta e aguarde a verificação de saúde:

```bash
docker build --tag local-prices:1 practice/m04/localhost-in-containers/start
docker run --detach --name local-one --cap-drop ALL --publish 127.0.0.1:9100:9100 local-prices:1
docker exec local-one python -c "import time; time.sleep(4)"
docker ps --filter name=local-one --format "{{.Status}} {{.Ports}}"
docker logs local-one
```

Chame o serviço de dentro, da máquina e de outro container. No PowerShell, use `Invoke-RestMethod` no lugar de `curl`:

```bash
docker exec local-one python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
curl http://127.0.0.1:9100/price
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9100/price').read().decode())"
```

## Resultados esperados

O container está saudável, a porta está publicada, e o log explica o que vem depois:

```text
Up 4 seconds (healthy) 127.0.0.1:9100->9100/tcp
prices listening on 127.0.0.1:9100
```

Só a primeira chamada tem resposta. As outras duas falham por motivos diferentes:

```text
BOLT-M8 0.35
curl: (56) Recv failure: Connection reset by peer
urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
```

A chamada da máquina chegou ao container, mas por um endereço em que o serviço não escuta. A chamada do outro container nunca saiu dele: ali, `127.0.0.1` é ele mesmo. O texto do primeiro erro pode ser diferente no Docker Desktop.

## Erros comuns

Confiar em `healthy`: a verificação roda dentro, onde `127.0.0.1` funciona. Trocar a porta publicada várias vezes quando o log diz `127.0.0.1`. Usar `localhost` como endereço de um banco que roda em outro container: use o nome dele, assunto das próximas aulas.

## Segurança

Os dois endereços protegem coisas diferentes. Dentro, `0.0.0.0` é normal, mas os outros containers da mesma rede passam a poder chamar o serviço. Na máquina, mantenha `127.0.0.1` em `--publish`. Se você rodar o mesmo programa sem container, `0.0.0.0` abre, sim, o serviço para a sua rede, então deixe `127.0.0.1` como padrão do código.

## Atividade guiada

Corrija `practice/m04/localhost-in-containers/start/Dockerfile`, sem mexer em `prices.py`:

```bash
python practice/check.py m04/localhost-in-containers
```

```text
Checking practice/m04/localhost-in-containers/start/Dockerfile
problem: missing instruction: ENV LISTEN_HOST=0.0.0.0
problem: remove this instruction: ENV LISTEN_HOST=127.0.0.1
Result: 2 problem(s).
```

Execute o verificador também com `--run`. Ele inicia o container sem rede, então não consegue provar a chamada da máquina. Prove você, com um container novo. Depois preveja: quais das três chamadas do exemplo funcionam agora, e outra máquina consegue chamar o serviço? Compare com a [resposta](../answers/README.pt-BR.md#o-que-localhost-significa).

## Resumo

`127.0.0.1` pertence a cada container. Um serviço que outros precisam alcançar escuta em `0.0.0.0` por dentro, e o endereço em `--publish` limita quem o alcança de fora. Uma verificação de saúde não enxerga esse problema.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Publicar portas](../publishing-ports/README.pt-BR.md) · [Próxima: Redes próprias](../user-defined-networks/README.pt-BR.md)
