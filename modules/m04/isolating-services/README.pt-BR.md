# Isolar serviços

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Colocar um banco em uma rede interna que só a API alcança

## Pré-requisitos

[Nomes de serviço e DNS](../service-names-and-dns/README.pt-BR.md), com as portas 8088 e 5433 livres e o terminal na pasta principal do repositório.

## Conceitos

A API precisa ser alcançável, e o banco deve ser alcançável só pela API. Se todos os containers estiverem em uma só rede, qualquer um deles pode tentar o banco. A solução é usar duas redes:

| Container | Rede da frente | Rede de trás |
|---|---|---|
| API | Sim, com uma porta publicada | Sim |
| Banco de dados | Não | Sim |
| Outros containers | Sim, se precisarem da API | Não |

Um container não repassa o tráfego de uma das suas redes para a outra. Assim, a API fala com os dois lados, mas ninguém a atravessa para chegar ao banco.

`docker network create --internal` torna a rede de trás mais rígida: os membros não têm rota para outras redes nem para a internet. Um banco atacado não consegue enviar os dados direto para um servidor de fora.

## Exemplos

Baixe o PostgreSQL, cerca de 120 MB, e dê a ele um nome curto:

```bash
docker pull postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
docker tag postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325 practice-postgres:17
```

Crie as redes e os dois serviços. O usuário 70 é o `postgres` nesta imagem, e os dados ficam na memória, porque é só um teste:

```bash
docker network create iso-front
docker network create --internal iso-back
docker run --detach --name iso-db --network iso-back --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker build --tag iso-api:1 stockyard
docker run --detach --name iso-api --network iso-front --publish 127.0.0.1:8088:8080 --cap-drop ALL iso-api:1
docker network connect iso-back iso-api
docker exec iso-db pg_isready --host 127.0.0.1
```

Repita o último comando até ele dizer "accepting connections". Esta versão do Stockyard ainda usa SQLite; o M06 a conecta ao PostgreSQL. Aqui você testa só se uma conexão com o banco abre: a partir da API, a partir de outro container da frente e a partir de um container novo de trás que tenta sair:

```bash
docker exec iso-api python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-front --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('iso-db', 5432), 3); print('open')"
docker run --rm --network iso-back --user 10001 --cap-drop ALL practice-python:3.12 python -c "import socket; socket.create_connection(('198.51.100.1', 80), 3); print('open')"
```

## Resultados esperados

Só a API abre a conexão. A última linha de cada comando:

```text
open
socket.gaierror: [Errno -2] Name or service not known
OSError: [Errno 101] Network is unreachable
```

Para a rede da frente, o nome `iso-db` não existe. Para a de trás, não há rota para fora: `198.51.100.1` é um endereço reservado para documentação, e o sistema recusa antes de enviar qualquer coisa. Mantenha tudo para a atividade.

## Erros comuns

Criar a rede sem `--internal` e achar que o nome `back` a isola: confira com `docker network inspect`. Colocar a API só na rede interna: a porta publicada dela deixa de funcionar. Esperar que o banco baixe algo da internet: em uma rede interna, ele não consegue.

## Segurança

O isolamento reduz quem pode tentar; ele não substitui a senha do banco. Uma API com uma falha ainda abre o caminho até ele. Uma rede interna também não esconde os serviços da máquina: a [referência do comando](https://docs.docker.com/reference/cli/docker/network/create/) diz que os containers dela podem alcançar o endereço da máquina nessa rede. Aqui a senha é falsa e está em uma variável, que `docker inspect` mostra. O M06 usa um arquivo.

## Atividade guiada

Uma pessoa da equipe quer abrir o banco com um programa da máquina e cria outro com uma porta publicada. Como isso não funciona, ela encontra um atalho:

```bash
docker run --detach --name iso-db-two --network iso-back --publish 127.0.0.1:5433:5432 --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password practice-postgres:17
docker port iso-db-two
docker network connect iso-front iso-db-two
docker port iso-db-two
```

Preveja o que cada `docker port` mostra e execute os comandos. Depois liste o que o atalho abriu: quem agora pode tentar `iso-db-two` e não podia tentar `iso-db`? `iso-db-two` consegue sair? Desfaça o atalho e proponha uma forma de executar uma consulta sem publicar uma porta. Compare com a [resposta](../answers/README.pt-BR.md#isolar-serviços).

## Resumo

Use uma rede da frente para o que recebe chamadas e uma rede interna de trás para os dados. Só a API fica nas duas. Confira o isolamento a partir dos lugares que devem falhar, não só daquele que deve funcionar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Nomes de serviço e DNS](../service-names-and-dns/README.pt-BR.md) · [Próxima: Acessar a máquina](../reaching-the-host/README.pt-BR.md)
