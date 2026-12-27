# Imagem e container

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diferenciar uma imagem dos seus containers e mostrar que dois containers não compartilham mudanças

## Pré-requisitos

[O que fica para trás](../../m00/daily-cleanup/README.pt-BR.md), com a imagem `practice-python:3.12` disponível e nenhum container das práticas anteriores.

## Conceitos

Uma imagem é um pacote de arquivos com algumas configurações, como o comando que deve iniciar. Ela é somente leitura: executá-la não a modifica.

Um container é criado a partir de uma imagem. Ele vê os arquivos da imagem e recebe uma camada gravável própria, um espaço privado para o que ele cria, muda ou apaga. O processo trabalha como se todos os arquivos estivessem em um só lugar.

| Pergunta | Imagem | Container |
|---|---|---|
| Tem um processo? | Não | Sim, enquanto roda |
| Os arquivos podem mudar? | Não | Sim, só na camada própria |
| Quantos existem? | Uma | Quantos você criar a partir dela |

Dois containers da mesma imagem compartilham os arquivos da imagem, mas nunca as mudanças. Remover um container apaga a camada dele e deixa a imagem como estava.

## Exemplos

O primeiro container grava uma anotação. O segundo, da mesma imagem, procura por ela:

```bash
docker run --name shelf-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "open('/tmp/note.txt', 'w').write('12 bolts')"
docker run --name shelf-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "import os; print(os.path.exists('/tmp/note.txt'))"
```

`docker diff` lista o que um container mudou em relação à imagem dele:

```bash
docker diff shelf-a
docker diff shelf-b
docker ps --all --filter name=shelf --format "{{.Names}}: {{.Image}}"
docker rm shelf-a shelf-b
```

## Resultados esperados

O segundo container imprime `False`. O primeiro `docker diff` mostra duas linhas, e o segundo não mostra nada:

```text
C /tmp
A /tmp/note.txt
```

`A` significa adicionado e `C`, modificado; `D` significaria apagado. A pasta `/tmp` mudou porque recebeu um arquivo. Os dois containers indicam a mesma imagem:

```text
shelf-b: practice-python:3.12
shelf-a: practice-python:3.12
```

## Erros comuns

Corrigir um arquivo dentro de um container e esperar que o próximo container tenha a correção: a mudança precisa entrar na imagem. Dizer "a imagem parou": imagens não rodam, então quem parou foi o container. Criar um container novo com `docker run` quando você queria o antigo com os arquivos dele: `docker start` inicia o que já existe.

## Segurança

A camada gravável desaparece com o container. Não guarde só nela dados que importam. Os volumes, no M03, guardam dados fora do container.

## Atividade guiada

Este programa acrescenta um `x` a um arquivo e imprime quantos existem. `docker start --attach` inicia de novo um container parado, com o mesmo comando, e mostra a saída dele. Antes de executar qualquer coisa, escreva o número que cada um dos quatro comandos imprime:

```bash
docker run --name count-a --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
docker run --name count-b --user 10001 --cap-drop ALL practice-python:3.12 python -c "f = open('/tmp/visits.txt', 'a+'); f.write('x'); f.seek(0); print(len(f.read()))"
docker start --attach count-a
```

Depois, remova `count-a` e `count-b` pelo nome. O que um terceiro container imprimiria? Compare com a [resposta](../answers/README.pt-BR.md#imagem-e-container).

## Resumo

Uma imagem é o pacote somente leitura, e um container é um uso dela, com uma camada gravável privada. Containers da mesma imagem não veem as mudanças uns dos outros, e `docker diff` mostra as mudanças de cada um.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Ciclo de vida do container](../container-lifecycle/README.pt-BR.md)
