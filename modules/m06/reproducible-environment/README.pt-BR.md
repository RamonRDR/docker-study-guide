# Um ambiente reproduzível

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Subir o projeto inteiro a partir de um clone limpo com um comando e conferi-lo

## Pré-requisitos

[Testar com um banco real](../testing-with-containers/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

Uma pessoa nova na equipe clona o repositório. Quantos passos separam o clone de uma API que responde? Cada passo manual é uma chance de esquecer um. Um ambiente reproduzível tem um comando, e os arquivos decidem o resto:

| O que precisa ser igual ou estar pronto | Quem garante |
|---|---|
| Python e PostgreSQL | Os digests das imagens |
| Os pacotes | O lock com hashes |
| O esquema e os primeiros dados | As migrações |
| A ordem | Os healthchecks e o `depends_on` |
| A senha | `start.py`, que cria uma em cada máquina |

A senha é diferente em cada máquina de propósito. Reproduzível significa que todos chegam ao mesmo comportamento, não que todos compartilham o mesmo segredo ou os mesmos dados.

[start.py](../../../stockyard-postgresql/start.py) é curto: cria o arquivo de senha se ele não existir e chama `docker compose up` com `--build` e `--wait`. Usa só a biblioteca padrão, então a máquina precisa do Docker e do Python, e de mais nada.

## Exemplos

Leve o projeto de volta ao estado de um clone limpo: sem containers, sem dados e sem senha. Depois use o comando único, e use de novo:

```bash
docker compose --file stockyard-postgresql/compose.yaml down --volumes
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
python stockyard-postgresql/start.py
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/items
```

## Resultados esperados

Sem as linhas do Compose, que mostram cada container até ele ficar `Healthy` ou `Exited`:

```text
password file: created
password file: already there
{"status":"ok"}
[{"sku":"BOLT-M8","quantity":12},{"sku":"NUT-M8","quantity":30}]
```

O segundo início não cria nada novo e não mexe nos dados. O primeiro build precisa da internet para as imagens e os pacotes, e demora mais.

## Erros comuns

Testar só na máquina que já funciona: volumes, imagens e arquivos antigos escondem o que falta. "port is already allocated": o Stockyard 0.1.0 ou outro programa usa a 8080; pare-o ou defina `STOCKYARD_PORT`. Escrever uma longa lista de passos no README, em vez de colocá-los no comando.

## Segurança

Um comando também executa tudo o que o repositório manda. Antes de iniciar um projeto que você não conhece, leia o script e o arquivo Compose: procure bind mounts fora da pasta, portas publicadas e permissões extras.

## Atividade guiada

Uma pessoa da equipe apagou a pasta do projeto e clonou de novo na mesma máquina. O Git não trouxe o arquivo de senha, porque ele é ignorado. Simule isso e preveja como `start.py` termina:

```bash
docker compose --file stockyard-postgresql/compose.yaml down
rm stockyard-postgresql/secrets/db_password.txt
python stockyard-postgresql/start.py
docker compose --file stockyard-postgresql/compose.yaml ps --all
docker compose --file stockyard-postgresql/compose.yaml logs --tail 1 migrate
```

Descubra o que sobreviveu à exclusão da pasta e explique por que a API não está rodando. Como você resolveria se os dados forem fictícios? E se os dados importarem? Compare com a [resposta](../answers/README.pt-BR.md#um-ambiente-reproduzível), que também faz a limpeza do módulo.

## Resumo

Um ambiente é reproduzível quando um clone limpo e um comando dão uma API que funciona. Digests, um lock, migrações, prontidão e uma senha gerada fazem o trabalho. Para provar, comece do zero, e lembre que os volumes vivem fora da pasta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testar com um banco real](../testing-with-containers/README.pt-BR.md)
