# Diagnosticar uma conexão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir uma conexão que falhou por nome, rede, porta, endereço e processo

## Pré-requisitos

[Acessar a máquina](../reaching-the-host/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

"Não conecta" tem muitas causas, e mudar coisas ao acaso pode esconder a primeira e criar outra. Uma conexão passa por cinco pontos. Confira nesta ordem e pare no primeiro que falhar:

| Ponto | Pergunta | Onde olhar |
|---|---|---|
| 1. Nome | Quem chama consegue resolvê-lo? | `gethostbyname` dentro de quem chama |
| 2. Rede | Os dois estão na mesma rede? | `docker ps --all` com `{{.Networks}}` |
| 3. Porta | É a porta em que o serviço escuta? | `docker logs` do serviço |
| 4. Endereço | Ele escuta em `0.0.0.0` ou só em `127.0.0.1`? | O mesmo log |
| 5. Processo | Está vivo e responde bem? | Estado e erros no log |

A mensagem de erro já diz por onde começar:

- Um nome que não resolve: pontos 1 e 2. Um processo parado também perde o nome.
- "Connection refused": o nome e a rede funcionam. Pontos 3 e 4.
- Conectou, mas foi fechada ou deu erro: ponto 5.
- Tempo esgotado: ninguém nem recusou. Suspeite de um endereço IP de outra rede ou de um firewall.

## Exemplos

Antes de procurar um defeito, veja o que uma conexão saudável mostra. Inicie um cliente e um serviço que funciona:

```bash
docker network create trace-front
docker network create trace-back
docker build --tag trace-api:1 stockyard
docker run --detach --name trace-client --network trace-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import time; time.sleep(1800)"
docker run --detach --name trace-good --network trace-front --cap-drop ALL trace-api:1
```

Passe pelos cinco pontos, sempre perguntando a partir do cliente:

```bash
docker exec trace-client python -c "import socket; print(socket.gethostbyname('trace-good'))"
docker ps --all --filter name=trace- --format "{{.Names}}: {{.State}} {{.Networks}}"
docker logs trace-good
docker exec trace-client python -c "import socket; socket.create_connection(('trace-good', 8080), 3); print('open')"
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-good:8080/health', timeout=3).read().decode())"
```

## Resultados esperados

O nome dá um endereço, os dois estão em `trace-front`, o log mostra o endereço e a porta, a porta abre e o processo responde. O seu endereço IP pode ser outro, e o log também pode mostrar chamadas da verificação de saúde:

```text
172.18.0.3
trace-good: running trace-front
trace-client: running trace-front
stockyard listening on 0.0.0.0:8080
open
{"status": "ok"}
```

## Erros comuns

Testar pela máquina quando quem chama é um container: são lugares diferentes, então teste a partir de quem chama. Mudar duas coisas ao mesmo tempo: você não vai saber qual delas corrigiu. Parar depois da primeira correção: o próximo ponto também pode ter um defeito, e uma mensagem nova é progresso, não fracasso.

## Segurança

Não "teste" retirando proteções: publicar em todos os endereços, juntar todas as redes ou rodar como root pode fazer o erro sumir e deixar a porta aberta. Se você mudar algo só para testar, anote e desfaça.

## Atividade guiada

Uma pessoa da equipe iniciou outra cópia com pressa. O cliente precisa chamar `http://trace-stock:8080/health`:

```bash
docker run --detach --name trace-stock --network trace-back --env STOCKYARD_HOST=127.0.0.1 --env STOCKYARD_PORT=9300 --env STOCKYARD_DB=/stock/stockyard.db --cap-drop ALL trace-api:1
docker exec trace-client python -c "import urllib.request as u; print(u.urlopen('http://trace-stock:8080/health', timeout=3).read().decode())"
```

O comando tem mais de um defeito, e talvez você já veja alguns. Mesmo assim, siga as evidências: em cada passo, escreva a mensagem, o ponto da tabela, o comando que prova a causa e a menor correção. Corrija uma coisa, repita a chamada e continue até ela responder. Compare com a [resposta](../answers/README.pt-BR.md#diagnosticar-uma-conexão).

## Resumo

Siga a conexão a partir de quem chama: nome, rede, porta, endereço e processo. Cada mensagem de erro descarta os pontos anteriores. Prove uma causa, corrija uma coisa e repita a mesma chamada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Acessar a máquina](../reaching-the-host/README.pt-BR.md)
