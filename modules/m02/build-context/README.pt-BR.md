# Contexto de build e .dockerignore

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Controlar quais arquivos chegam ao build e provar que um arquivo privado fica de fora

## Pré-requisitos

[Seu primeiro Dockerfile](../first-dockerfile/README.pt-BR.md).

## Conceitos

A pasta no fim de `docker build` é o contexto do build: o conjunto de arquivos que o build pode usar. `COPY` não encontra nada fora dele. É por isso que um Dockerfile não consegue copiar um arquivo da pasta de cima.

`COPY . .` copia o contexto inteiro. É curto, mas também leva o histórico do Git, configurações locais e arquivos privados que ninguém queria compartilhar.

O arquivo `.dockerignore`, na pasta principal do contexto, lista o que fica de fora. Duas coisas surpreendem quem conhece o `.gitignore`:

- Um nome sem pasta só vale no topo do contexto. Para valer em qualquer profundidade, escreva `**/` antes dele.
- A ordem importa: a última linha que corresponde a um arquivo decide, e uma linha que começa com `!` deixa um arquivo entrar de novo.

## Exemplos

A pasta da prática tem um arquivo com preços de fornecedores, que é privado, e um `.dockerignore` que tenta deixá-lo de fora:

```text
# Keep the supplier prices out of the image.
prices.csv
```

O programa `stock.py` lista os arquivos que chegaram à imagem:

```bash
docker build --tag context-leak:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-leak:1
```

## Resultados esperados

```text
.dockerignore
Dockerfile
private/prices.csv
stock.py
```

O arquivo privado está na imagem. Ele fica na pasta `private`, e a linha `prices.csv` só corresponde a um arquivo no topo do contexto. O build não avisou, porque para o Docker não há nada errado.

## Erros comuns

Confiar no `.dockerignore` sem olhar a imagem: liste os arquivos, como este programa faz. Colocar o arquivo ao lado de um Dockerfile que não está no topo do contexto: o Docker lê o que está no topo do contexto. Ver "not found" para um arquivo que existe na sua máquina: ele está fora do contexto, ou o `.dockerignore` o recusou.

## Segurança

O `.gitignore` não protege uma imagem: um arquivo que o Git ignora, como `.env`, ainda entra com `COPY . .`. Se um arquivo privado chegou a uma imagem que você já compartilhou, removê-lo em uma versão nova não basta. Considere o conteúdo conhecido e troque as senhas que estavam nele.

## Atividade guiada

Corrija `practice/m02/build-context/start/.dockerignore`. Em vez de citar o que recusar, o que é fácil de esquecer, recuse tudo e deixe entrar só o que a imagem precisa. O verificador diz o que espera:

```bash
python practice/check.py m02/build-context
```

```text
Checking practice/m02/build-context/start/.dockerignore
problem: missing instruction: *
problem: missing instruction: !stock.py
Result: 2 problem(s).
```

Não mude o Dockerfile. Construa a pasta de novo como `context-clean:1` e prove que o arquivo privado ficou de fora. Depois, preveja: o que acontece se as duas linhas trocarem de lugar? E se um novo arquivo privado aparecer na pasta amanhã? Compare com a [resposta](../answers/README.pt-BR.md#contexto-de-build-e-dockerignore).

## Resumo

O contexto é tudo o que um build pode usar, e o `.dockerignore` o limita. Uma lista do que pode entrar é mais segura do que uma lista do que não pode. A prova está nos arquivos da imagem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu primeiro Dockerfile](../first-dockerfile/README.pt-BR.md) · [Próxima: Usar o cache do build](../layer-cache/README.pt-BR.md)
