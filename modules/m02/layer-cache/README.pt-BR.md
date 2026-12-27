# Usar o cache do build

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar as instruções para que uma mudança de código não reinstale as dependências

## Pré-requisitos

[Contexto de build e .dockerignore](../build-context/README.pt-BR.md).

## Conceitos

Instalar pacotes pode levar minutos, e você muda o código muitas vezes por dia. O cache do build evita repetir a parte lenta, mas só se o Dockerfile estiver na ordem certa.

Para cada instrução, o construtor verifica se já tem o resultado. Ele reaproveita o resultado quando nada de que a instrução depende mudou:

- Para `COPY`, o conteúdo dos arquivos copiados.
- Para `RUN`, o texto do comando. O construtor não olha o que o comando faz.
- Para todas, os passos anteriores. Quando um passo precisa rodar de novo, todos os passos depois dele também rodam.

Por isso, coloque primeiro o que muda raramente e por último o que muda com frequência.

## Exemplos

Em `practice/m02/layer-cache/start`, `install.py` faz o papel de uma instalação lenta: ele espera cinco segundos. O Dockerfile copia tudo e depois instala:

```dockerfile
WORKDIR /srv
COPY . .
RUN python install.py
```

Construa a pasta duas vezes, sem mudar nada. `--progress plain` imprime cada passo como texto:

```bash
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
docker build --progress plain --tag cache-start:1 practice/m02/layer-cache/start
```

## Resultados esperados

O primeiro build espera a instalação. O segundo termina quase na hora e mostra, entre outras linhas:

```text
[2/4] WORKDIR /srv
CACHED
[3/4] COPY . .
CACHED
[4/4] RUN python install.py
CACHED
```

Agora abra `app.py` nessa pasta, acrescente a linha `# one more line` no fim e construa de novo. Só um comentário mudou, mas `COPY . .` vê um arquivo diferente, e a instalação roda de novo:

```text
[3/4] COPY . .
DONE 0.0s
[4/4] RUN python install.py
DONE 5.2s
```

## Erros comuns

Esperar que `RUN pip install` procure versões novas sozinho: o texto não mudou, então o resultado antigo é reaproveitado. Usar `--no-cache` em todo build porque "o cache está errado": isso deixa todos os builds lentos; use uma vez, quando quiser tudo novo, e corrija a ordem. Mudar a ordem do Dockerfile sem pensar no que cada passo lê: um passo precisa vir depois dos arquivos de que precisa.

## Segurança

Um passo reaproveitado também mantém pacotes antigos do sistema, sem as correções de segurança que vieram depois. Refaça o build com `--pull --no-cache` de tempos em tempos, de propósito, e teste o resultado. Com um digest no `FROM`, uma base mais nova só chega quando você muda o digest.

## Atividade guiada

Descubra quais arquivos `install.py` lê. Depois, corrija `practice/m02/layer-cache/start/Dockerfile` para que uma mudança em `app.py` não repita a instalação. O verificador diz:

```bash
python practice/check.py m02/layer-cache
```

```text
Checking practice/m02/layer-cache/start/Dockerfile
problem: missing instruction: COPY install.py dependencies.txt ./
problem: missing instruction: COPY app.py ./
problem: remove this instruction: COPY . .
Result: 3 problem(s).
```

Construa a pasta corrigida como `cache-fixed:1`. Antes de cada um dos dois builds seguintes, escreva quais passos ficarão `CACHED`: primeiro, depois de um novo comentário em `app.py`; em seguida, depois da linha `scales 3.1` em `dependencies.txt`. Compare com a [resposta](../answers/README.pt-BR.md#usar-o-cache-do-build).

## Resumo

O construtor só reaproveita um passo se as entradas dele e todos os passos anteriores forem iguais. Copie a lista de dependências, instale e copie o código por último.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Contexto de build e .dockerignore](../build-context/README.pt-BR.md) · [Próxima: Instalar dependências Python](../python-dependencies/README.pt-BR.md)
