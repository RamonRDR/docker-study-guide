# Instalar dependências Python

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar pacotes a partir de um lock com hashes e sem deixar cache na imagem

## Pré-requisitos

[Usar o cache do build](../layer-cache/README.pt-BR.md), e acesso à internet para o build.

## Conceitos

`pip install tabulate` instala a versão mais nova no dia do build. Dois builds do mesmo código, com um mês de diferença, podem ter pacotes diferentes. Um lock elimina essa surpresa: é um arquivo com a versão exata de cada pacote, inclusive dos que os seus pacotes exigem.

A versão é um nome; o hash identifica o conteúdo, como o digest de uma imagem. Com `--require-hashes`, o pip recusa um pacote cujo arquivo não é o esperado ou que não tem hash na lista:

```text
tabulate==0.10.0 --hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

O pip também guarda uma cópia do que baixa, para reaproveitar depois. Em uma imagem, essa cópia nunca mais é usada e fica na camada. `--no-cache-dir` evita isso.

## Exemplos

A instalação no Dockerfile tem duas linhas, antes do código:

```dockerfile
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
```

Para ver de onde vem um hash, peça ao pip para baixar o pacote e calculá-lo. Nada fica na sua máquina, porque o container é removido:

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 sh -c "cd /tmp && pip download --quiet --no-cache-dir --no-deps tabulate==0.10.0 && pip hash tabulate-0.10.0-py3-none-any.whl"
```

## Resultados esperados

Além de possíveis avisos sobre o próprio pip:

```text
tabulate-0.10.0-py3-none-any.whl:
--hash=sha256:f0b0622e567335c8fabaaa659f1b33bcb6ddfe2e496071b743aa113f8774f2d3
```

É o mesmo hash do lock. Em um projeto real, uma ferramenta escreve a lista inteira, com todos os pacotes: `uv pip compile --generate-hashes` ou `pip-compile --generate-hashes`.

## Erros comuns

Escrever só os pacotes que você importa, sem os que eles exigem: com hashes, o pip para e diz qual falta. Instalar no container com `docker exec`: o próximo container não terá o pacote. Ler "THESE PACKAGES DO NOT MATCH THE HASHES" e tirar o hash para o erro sumir: primeiro descubra por que o arquivo é diferente.

## Segurança

Um hash prova que você recebeu o arquivo que escolheu, não que o pacote é bom. Confira o nome letra por letra antes de adicioná-lo, porque existem pacotes com nomes que imitam os famosos. Atualize o lock de propósito, com testes, para receber correções de segurança.

## Atividade guiada

`report.py` imprime o estoque como uma tabela. O lock está pronto, mas o Dockerfile em `practice/m02/python-dependencies/start` não o usa:

```bash
python practice/check.py m02/python-dependencies
```

```text
Checking practice/m02/python-dependencies/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: remove this instruction: RUN pip install tabulate
Result: 3 problem(s).
```

Corrija-o, pensando também no cache, e construa como `pip-lock:1`. Depois, troque o primeiro caractere do hash em `requirements.txt` por `0` e preveja o resultado de um novo build. Desfaça essa mudança no fim. Compare com a [resposta](../answers/README.pt-BR.md#instalar-dependências-python).

## Resumo

Instale a partir de um lock com versões exatas e hashes, antes de copiar o código, com `--require-hashes` e `--no-cache-dir`. Assim, o mesmo commit gera os mesmos pacotes, ou o build falha e diz o motivo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Usar o cache do build](../layer-cache/README.pt-BR.md) · [Próxima: CMD e ENTRYPOINT](../cmd-and-entrypoint/README.pt-BR.md)
