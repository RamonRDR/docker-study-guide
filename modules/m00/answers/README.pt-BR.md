# M00: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Por que containers

1. Resolve. A imagem leva o Python 3.12, qualquer que seja a versão da máquina.
2. Não resolve. O mesmo código errado dá o mesmo total errado em qualquer lugar.
3. Ajuda em parte, e não o bastante. O kernel é compartilhado, então "sem nenhum risco" é falso.
4. Resolve. Cada banco tem arquivos e rede próprios, desde que publiquem portas diferentes.
5. Não resolve. Nem um container nem um volume são um backup.

[Voltar para a aula](../why-containers/README.pt-BR.md)

## Instalar o Docker com segurança

1. Docker Desktop. O uso pessoal é gratuito. Confira a versão do Windows, a virtualização e a memória.
2. Docker Engine pelo repositório oficial. Confira se há pacotes em conflito e decida entre `sudo` e o grupo `docker` sabendo o que o grupo permite.
3. Pergunte antes à empresa. Com mais de 250 funcionários, o uso profissional do Docker Desktop exige uma assinatura paga, e o computador do trabalho tem regras próprias.

A prova é a linha `Version` dentro de Server e também a resposta de `docker info`, que vem da engine. `docker compose version` prova só que o plugin existe.

[Voltar para a aula](../installing-docker/README.pt-BR.md)

## Cliente, engine e registry

1. Só o cliente. A versão pertence ao próprio programa, então funciona sem engine.
2. Só o cliente, e falha: "Cannot connect to the Docker daemon at tcp://127.0.0.1:1". O cliente dá o erro, porque nenhuma engine respondeu.
3. Cliente e engine. A lista vem das imagens que a engine guarda.
4. Cliente e engine, e falha: "Error response from daemon: No such image: practice-python:9". A engine dá o erro. O registry não foi consultado, por causa de `--pull never`.

[Voltar para a aula](../client-and-engine/README.pt-BR.md)

## Seu primeiro container

- `two` imprime `2` e termina com o código 0. O programa fez o trabalho.
- `zero` imprime um `ZeroDivisionError` e termina com o código 1. O Python parou por causa do erro, e o container parou junto.
- `pause` não imprime nada. Durante os 20 segundos, `docker ps` mostra o container como `Up`. Depois a espera acaba, e o container também, com o código 0.

A causa é sempre a mesma, o processo principal terminou. O código diz se ele terminou bem.

[Voltar para a aula](../first-container/README.pt-BR.md)

## O projeto Stockyard

As linhas que faltam são `COPY app ./app` e `USER 10001:10001`. A solução comentada é [este Dockerfile](../../../practice/m00/the-stockyard-project/answer/Dockerfile).

- Sem `COPY`, a imagem é construída, mas não tem o programa. O container pararia na hora com "No module named 'app'".
- Sem `USER`, a imagem é construída e `docker run` inicia a API normalmente, e esse é o perigo: o programa roda como root, e nada avisa você.

`USER` vem depois de `RUN mkdir`, porque criar uma pasta na raiz do sistema exige root. O verificador aceita `COPY` em qualquer posição do estágio final; a solução mostra a ordem usual.

[Voltar para a aula](../the-stockyard-project/README.pt-BR.md)

## Executar o Stockyard

A linha era `"${STOCKYARD_PORT:-8080}:8000"`. A correta é:

```yaml
- "127.0.0.1:${STOCKYARD_PORT:-8080}:8080"
```

- O último número é a porta do container. Nada escuta na 8000, então a chamada fica sem resposta, mesmo com o serviço saudável.
- Sem um endereço no início, o Docker escuta em todos os endereços da máquina. `127.0.0.1` limita a esta máquina.

`${STOCKYARD_PORT:-8080}` significa: use a variável ou, se ela não estiver definida, 8080. O arquivo completo está [aqui](../../../practice/m00/running-stockyard/answer/compose.yaml).

[Voltar para a aula](../running-stockyard/README.pt-BR.md)

## O que fica para trás

A primeira tentativa falha com "volume is in use", embora o container já tenha parado. Um container parado mantém a ligação com o volume. A ordem certa é:

```bash
docker rm practice-left
docker volume rm practice-notes
docker ps --all --filter name=practice-left
docker volume ls --filter name=practice-notes
```

A prova está nos dois últimos comandos: os dois mostram só o cabeçalho. A imagem `practice-python:3.12` fica, porque os próximos módulos a usam.

[Voltar para a aula](../daily-cleanup/README.pt-BR.md)
