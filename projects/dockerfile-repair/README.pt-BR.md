# Dockerfile Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar e corrigir todos os defeitos plantados em um Dockerfile

## Nível

Junior. Reserve de 1 a 2 horas.

## Pré-requisitos

[Revisar um Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.pt-BR.md). Você também usa [CMD e ENTRYPOINT](../../modules/m02/cmd-and-entrypoint/README.pt-BR.md), [Healthcheck](../../modules/m02/healthcheck/README.pt-BR.md) e [Usuários e permissões de arquivos](../../modules/m03/file-permissions/README.pt-BR.md). O terminal está na pasta principal do guia.

## Cenário

Uma empresa fictícia de entregas de bicicleta tem um painel que conta as entregas de cada zona. Três pessoas mudaram o Dockerfile dele ao longo de um ano, cada uma para resolver o problema do dia. O build termina, com dois avisos que ninguém lê. O painel fica `unhealthy` e responde na porta errada.

```dockerfile
# practice/m09/dockerfile-repair/start/Dockerfile
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
ENV MAP_TOKEN=not-a-real-token-map-3
RUN cd /srv
COPY . .
RUN python make_zones.py
RUN mkdir /state && chmod 777 /state
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["curl", "--fail", "http://127.0.0.1:8060/up"]
ENTRYPOINT python board.py
CMD ["--port", "8060"]
```

Há oito defeitos, um para cada motivo de mudar algo. Alguns você vê de imediato, e outros só fazem sentido quando você lê duas linhas juntas.

## Requisitos

1. Escreva um comentário de revisão para cada defeito: a linha, a consequência e a correção. Faça isso antes de usar o verificador.
2. O programa, os dados e a verificação dele ficam em `/srv`. Só `make_zones.py` e `zones.txt` vêm antes do passo que prepara as zonas, e `board.py` e `check.py` vêm depois dele.
3. Os arquivos que o painel não usa ficam fora da imagem.
4. O usuário e o grupo 10001 executam o painel. São donos de `/state`, onde o painel grava, e de mais nada.
5. Sem argumentos, o painel escuta na porta 8060. Uma pessoa pode escolher outra porta depois do nome da imagem, sem escrever o comando inteiro.
6. O healthcheck usa `check.py`, com o mesmo ritmo de hoje.
7. O painel para de forma limpa.
8. Nenhuma instrução coloca um token na imagem.

## Como começar

Leia o Dockerfile e `board.py` em `practice/m09/dockerfile-repair/start` e anote o que você prevê: a pasta de trabalho, o usuário, a porta e o processo principal. Depois pergunte ao container:

```bash
docker build --tag courier-board:1 practice/m09/dockerfile-repair/start
docker run --detach --name board-1 --cap-drop ALL courier-board:1
docker logs board-1
docker exec board-1 pwd
docker exec board-1 id
docker exec board-1 ls -A
docker exec board-1 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
```

Espere cerca de 20 segundos antes de pedir o resultado do healthcheck:

```bash
docker inspect --format "{{(index .State.Health.Log 0).Output}}" board-1
docker rm --force board-1
```

Cada resposta que surpreende você é evidência para um comentário. Corrija um defeito por vez, gere a imagem de novo e veja qual resposta mudou.

## Confira seu trabalho

Use o verificador só quando seus oito comentários estiverem prontos, porque as mensagens dele dão as respostas:

```bash
python practice/check.py m09/dockerfile-repair
python practice/check.py m09/dockerfile-repair --run
```

No começo, ele mostra 14 linhas para os oito defeitos: muitos pedem que uma instrução saia e outra entre. Com `--run`, ele gera a imagem, espera um painel saudável, confere o usuário e o para.

Ele não consegue ler seus comentários e não testa outra porta nem uma entrega. Teste isso por conta própria e compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Defeitos encontrados | Menos de seis antes do verificador | Sete ou oito | Oito, e quais deles escondem outro |
| Comentários | "Má prática" | Linha, consequência e correção | A consequência vem de uma observação no container |
| Permissões | `chmod 777`, ou o usuário é dono do código | Só `/state` pertence ao usuário | Você mostra que uma entrega é gravada e que o código não pode mudar |
| Comando | Funciona só com a porta padrão | Outra porta funciona depois do nome da imagem | Você explica o que o shell fez com `--port 8060` |

## Extensões

1. Execute a imagem corrigida com `--port 8061`. O painel responde, e o container fica `unhealthy`. Por quê, e o que você mudaria?
2. Alguém da equipe diz que o token não é problema, porque "é só uma variável, não um arquivo". Mostre dois lugares em que ele aparece.
3. Qual dos oito defeitos você ainda aceitaria se o painel tivesse que sair em cinco minutos?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
