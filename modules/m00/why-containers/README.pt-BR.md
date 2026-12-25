# Por que containers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar quais problemas um container resolve, quais não resolve e como ele difere de uma máquina virtual

## Pré-requisitos

Executar comandos em um terminal e ler Python simples. Nada precisa ser instalado para esta aula.

## Conceitos

Um programa depende de mais do que o código: uma versão da linguagem, bibliotecas, arquivos do sistema e configurações. Quando duas máquinas diferem em um desses pontos, o mesmo código pode funcionar em uma e falhar na outra.

Um container é um processo que roda com uma visão própria do sistema: arquivos próprios, rede própria e uma lista própria de processos. Os arquivos vêm de uma imagem, um pacote que você pode copiar para outra máquina sem mudanças.

Uma máquina virtual vai além: ela roda um sistema operacional completo, com o próprio kernel, a parte central que controla memória, processos e dispositivos. Os containers de uma mesma engine compartilham um só kernel.

| Pergunta | Container | Máquina virtual |
|---|---|---|
| O que inicia? | Um processo | Um sistema operacional |
| Qual kernel? | O da engine, compartilhado | O próprio |
| Qual é a força do isolamento? | Menor, porque o kernel é compartilhado | Maior |

Um container não corrige um erro no código, não faz backup dos dados, não deixa um programa mais rápido e não é uma barreira completa de segurança.

## Exemplos

Você vai instalar o Docker na próxima aula. Por enquanto, leia estes comandos. Os dois primeiros perguntam qual é o sistema e o kernel dentro de um container, e o último pergunta o kernel da máquina Linux que roda a engine. As opções antes do nome da imagem são explicadas na terceira aula.

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 head -n 1 /etc/os-release
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 uname -r
uname -r
```

## Resultados esperados

Na máquina Linux usada para escrever esta aula:

```text
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
6.18.44-fc-v5705
6.18.44-fc-v5705
```

Os arquivos são do Debian, porque a imagem é baseada nele. O kernel é o mesmo dentro e fora, porque só existe um. No Windows e no macOS, o Docker Desktop roda uma pequena máquina virtual Linux, e os containers compartilham o kernel dela.

## Erros comuns

Chamar um container de máquina virtual pequena: ele não tem kernel próprio. Esperar que os dados gravados dentro de um container continuem depois que ele é removido: isso exige um volume, assunto de outro módulo. Usar um container para esconder a falta de um número de versão: a imagem também precisa dizer qual versão usa.

## Segurança

Não execute código em que você não confia só porque ele está em um container. Uma falha no kernel compartilhado, ou um container iniciado com permissões demais, pode alcançar a máquina.

## Atividade guiada

Para cada situação, responda: um container resolve, ajuda em parte ou não resolve? Escreva uma frase que explique por quê.

1. A API precisa do Python 3.12, e uma colega só tem o Python 3.9.
2. A API soma duas quantidades e dá um total errado.
3. Você quer abrir um programa suspeito sem nenhum risco.
4. Dois projetos precisam de versões diferentes do mesmo banco de dados em uma máquina.
5. O disco falhou, e os dados do estoque se perderam.

Compare com a [resposta](../answers/README.pt-BR.md#por-que-containers).

## Resumo

Um container é um processo com arquivos, rede e lista de processos próprios, criado a partir de uma imagem. Ele faz o ambiente viajar junto com o programa. Como compartilha o kernel, é mais leve do que uma máquina virtual e isola menos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Instalar o Docker com segurança](../installing-docker/README.pt-BR.md)
