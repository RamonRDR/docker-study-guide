# Publicar portas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar uma porta só na máquina local e diferenciar isso de EXPOSE

## Pré-requisitos

[Backup e restauração de volumes](../../m03/backup-and-restore/README.pt-BR.md), com o Docker rodando, as portas 8085 a 8087 livres e o terminal na pasta principal do repositório.

## Conceitos

Um container tem a própria rede, com as próprias portas. Um programa que escuta na porta 8080 ali não ocupa a porta 8080 da sua máquina, e uma chamada à sua máquina não chega até ele. Publicar uma porta é pedir à engine que entregue as conexões de uma porta da máquina a uma porta do container.

O endereço no início de `--publish` decide quem pode chamar:

| O que você escreve | Quem alcança o container pela máquina |
|---|---|
| `--publish 127.0.0.1:8085:8080` | Só programas desta máquina |
| `--publish 8085:8080` | Também outras máquinas que alcançam qualquer endereço desta |
| `EXPOSE 8080` no Dockerfile | Ninguém: não publica nada |

`EXPOSE` é uma anotação na imagem para pessoas e ferramentas: "o programa usa esta porta". Ela não abre a porta, e uma porta pode ser publicada sem ela.

## Exemplos

O Dockerfile do Stockyard tem `EXPOSE 8080`. Inicie a mesma imagem duas vezes, sem e com uma porta publicada:

```bash
docker build --tag publish-api:1 stockyard
docker run --detach --name publish-none --cap-drop ALL publish-api:1
docker run --detach --name publish-local --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
docker ps --filter name=publish- --format "{{.Names}}: {{.Ports}}"
docker port publish-local
```

Chame a porta publicada. Se a chamada falhar logo depois do início, espere um segundo e repita, porque o programa ainda está iniciando. No Bash:

```bash
curl http://127.0.0.1:8085/health
```

No PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8085/health
```

## Resultados esperados

As listas e a resposta no Bash:

```text
publish-local: 127.0.0.1:8085->8080/tcp
publish-none: 8080/tcp
8080/tcp -> 127.0.0.1:8085
{"status": "ok"}
```

`8080/tcp` sozinho vem de `EXPOSE`. Só a linha com um endereço e uma seta é uma porta publicada, e `docker port` lista só essas.

## Erros comuns

Trocar os números: a porta da máquina vem primeiro e a do container vem por último. Adicionar `EXPOSE` para "abrir" uma porta. Tentar publicar uma porta de um container que já existe: isso é definido na criação, então crie outro.

## Segurança

Escreva sempre `127.0.0.1`, exceto quando outras máquinas realmente precisam chamar. A opção `--publish-all` também usa todos os endereços da máquina. No Linux, as regras do `ufw` não barram uma porta publicada, como explica a [página sobre firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/). Versões da engine anteriores à 28.0.0 também tinham uma falha: máquinas da mesma rede local podiam alcançar portas publicadas em `127.0.0.1`. A [página sobre portas](https://docs.docker.com/engine/network/port-publishing/) tem a regra atual.

## Atividade guiada

A imagem `practice-python:3.12` não tem `EXPOSE`. Com `publish-local` ainda rodando, preveja para cada comando: o container inicia? E uma chamada à porta dele na máquina recebe resposta?

```bash
docker run --detach --name publish-silent --publish 127.0.0.1:8086:8000 --user 10001 --cap-drop ALL practice-python:3.12 python -m http.server 8000 --directory /srv
docker run --detach --name publish-wrong --cap-drop ALL --publish 127.0.0.1:8087:9000 publish-api:1
docker run --detach --name publish-twin --cap-drop ALL --publish 127.0.0.1:8085:8080 publish-api:1
```

Execute, observe com `docker ps --all --filter name=publish-` e chame as portas 8086 e 8087. O que cada resultado prova? Compare com a [resposta](../answers/README.pt-BR.md#publicar-portas), que também faz a limpeza.

## Resumo

`--publish ENDEREÇO:MÁQUINA:CONTAINER` liga uma porta da máquina a uma porta do container. `127.0.0.1` a mantém nesta máquina. `EXPOSE` só documenta, e a engine não verifica se um programa escuta na porta que você publica.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: O que localhost significa](../localhost-in-containers/README.pt-BR.md)
