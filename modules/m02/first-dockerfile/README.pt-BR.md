# Seu primeiro Dockerfile

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um Dockerfile que executa um programa Python e construir uma imagem com ele

## Pré-requisitos

[Registries e limites de download](../../m01/registries-and-pulls/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Seu programa precisa de uma versão do Python, dos arquivos dele e de um comando. Um Dockerfile registra essas necessidades, uma instrução por linha, para que qualquer pessoa construa o mesmo tipo de imagem sem uma lista de passos manuais.

| Instrução | O que faz |
|---|---|
| `FROM` | Escolhe a imagem de partida |
| `WORKDIR` | Cria uma pasta, se necessário, e trabalha a partir dela |
| `COPY` | Copia arquivos da sua máquina para a imagem |
| `RUN` | Executa um comando durante o build e salva o resultado |
| `USER` | Escolhe o usuário para o que vem depois e para o container |
| `CMD` | Registra o comando que o container executa ao iniciar |

A diferença mais importante é o momento. `RUN` acontece uma vez, enquanto a imagem é construída. `CMD` acontece toda vez que um container inicia, e nunca durante o build.

## Exemplos

A pasta `practice/m02/first-dockerfile/example` tem um programa pequeno, `stock.py`, e este Dockerfile:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY stock.py .
USER 10001:10001
CMD ["python", "stock.py"]
```

`docker build` lê a pasta no fim do comando e dá à imagem o nome que vem depois de `--tag`. O valor `10001:10001` indica um usuário e um grupo por número; eles não precisam existir na imagem.

```bash
docker build --tag first-dockerfile:1 practice/m02/first-dockerfile/example
docker run --rm --cap-drop ALL first-dockerfile:1
docker run --rm --cap-drop ALL first-dockerfile:1 id
```

## Resultados esperados

O build mostra um passo numerado para cada instrução que muda arquivos. O primeiro container imprime o relatório:

```text
BOLT-M8 12
NUT-M8 45
total 57
```

O segundo executa `id` no lugar do `CMD` e mostra que a imagem escolheu o usuário, sem `--user` no comando:

```text
uid=10001 gid=10001 groups=10001
```

## Erros comuns

"failed to read dockerfile: open Dockerfile: no such file or directory": a pasta no fim do comando não é a que tem o Dockerfile. Esquecer essa pasta, que muitas vezes é um ponto, com o sentido de "aqui". Editar o programa e executar a imagem antiga: a imagem guarda os arquivos do último build, então construa de novo.

## Segurança

Sem `USER`, o programa roda como root no container. Um build também executa no seu engine os comandos do Dockerfile, então leia o Dockerfile de um desconhecido antes de construir.

## Atividade guiada

`low_stock.py` imprime os itens que precisam de um novo pedido. Em `practice/m02/first-dockerfile/start/Dockerfile`, só a linha `FROM` está pronta. Rode primeiro o verificador:

```bash
python practice/check.py m02/first-dockerfile
```

```text
Checking practice/m02/first-dockerfile/start/Dockerfile
problem: the final stage runs as root
problem: the final CMD is not in exec form
problem: missing instruction: WORKDIR /srv
problem: missing instruction: COPY low_stock.py .
Result: 4 problem(s).
```

Leia o programa e escreva o que ele vai imprimir. Depois, escreva as quatro instruções que faltam, rode o verificador com `--run` e construa e execute a imagem como `low-stock:1`. O que aconteceria se `COPY` viesse antes de `WORKDIR`? Compare com a [resposta](../answers/README.pt-BR.md#seu-primeiro-dockerfile).

## Resumo

Um Dockerfile é uma receita escrita: uma base, uma pasta, os arquivos, um usuário comum e um comando. `RUN` atua durante o build, e `CMD` atua quando o container inicia.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Contexto de build e .dockerignore](../build-context/README.pt-BR.md)
