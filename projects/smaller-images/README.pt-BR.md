# Smaller Images

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reduzir uma imagem com várias etapas e mostrar o que saiu e por quê

## Nível

Mid-level. Reserve de 2 a 3 horas.

## Pré-requisitos

[Builds em várias etapas](../../modules/m07/multi-stage-builds/README.pt-BR.md). Você também usa [Camadas da imagem](../../modules/m01/layers/README.pt-BR.md), [Instalar dependências Python](../../modules/m02/python-dependencies/README.pt-BR.md) e [Usar o cache do build](../../modules/m02/layer-cache/README.pt-BR.md). O terminal está na pasta principal do guia. O build baixa dois pacotes do PyPI.

## Cenário

Uma oficina fictícia conserta bombas de água em vilas com internet lenta. O manual dela é escrito em Markdown. O build transforma as páginas em HTML, desenha uma imagem no tamanho da gráfica e no tamanho de uma tela, e confere todos os links. Depois um servidor pequeno mostra as páginas na porta 8050.

As equipes técnicas baixam a imagem na estrada e reclamam do tamanho. Alguém já tentou corrigir:

```dockerfile
# practice/m09/smaller-images/start/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py
COPY check_site.py ./
RUN python check_site.py
# The image is too big, so the large files go away here.
RUN rm -r work pages
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

## Requisitos

1. O Dockerfile tem três etapas. `build` instala os pacotes e cria o site. `check` parte de `build` e executa `check_site.py`. A última começa de novo da base fixada.
2. A imagem final tem, em `/srv`, só `manual.py` e a pasta `site`. Ela roda com o usuário 10001.
3. Uma página com um link quebrado precisa interromper o build da imagem final. Uma etapa que ninguém usa não conta.
4. Escreva uma tabela de evidências: tamanho antes e depois e, para cada coisa que saiu, para que servia, quanto pesava e como você provou que não está mais lá.
5. Escreva um parágrafo para a oficina, sem palavras técnicas: o que ela ganha e o que não diminui.

## Como começar

Meça antes de mudar qualquer coisa. Sem os números de hoje, você não consegue mostrar uma diferença:

```bash
docker build --tag workshop-manual:1 practice/m09/smaller-images/start
docker image ls --filter "reference=workshop-manual"
docker history --format "{{.Size}}  {{.CreatedBy}}" workshop-manual:1
docker run --rm --cap-drop ALL workshop-manual:1 du -sh /srv
```

O histórico e o `du` parecem discordar. Qual dos dois diz o que uma pessoa da equipe técnica baixa? Encontre as duas linhas pesadas e escreva para que serve cada uma e quem precisa dela depois do build.

Para o requisito 3, faça um experimento com seu Dockerfile pronto: troque `seal.md` por `seals.md` em `pages/index.md` e faça o build. Se ele terminar bem, pergunte de qual etapa a última copia. Desfaça a mudança no final.

## Confira seu trabalho

```bash
python practice/check.py m09/smaller-images
python practice/check.py m09/smaller-images --run
```

No começo, há 6 problemas. "Remove" fala da última etapa, e "missing" pode falar de qualquer etapa. Com `--run`, o verificador gera a imagem, abre três arquivos do site, lista `/srv` e procura os dois pacotes, que não devem estar lá.

Ele não mede o tamanho e não testa um link quebrado. Também não consegue ler sua tabela. Compare com a [solução](solution/README.pt-BR.md) quando tiver os números.

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Etapas | As ferramentas ainda estão na imagem final | Só o servidor e o site chegam lá | Cada etapa tem um motivo para existir |
| Verificação dos links | Está em uma etapa que ninguém usa | Um link quebrado interrompe o build | Você mostra o build que falhou e o que passou por engano |
| Evidência | "Ficou menor" | Tamanhos antes e depois, com as linhas do histórico | Uma prova para cada coisa que saiu |
| Honestidade | Uma porcentagem sem contexto | Diz que a base não mudou | Separa o que é baixado do que fica no disco |

## Extensões

1. A gráfica pede os desenhos grandes. Como você os entrega sem colocá-los na imagem final?
2. Qual base deixaria a imagem muito menor, e o que você perderia? Não precisa construí-la.
3. Mude uma palavra em `pages/seal.md` e faça o build de novo. Quais passos rodam, e o que precisa baixar uma pessoa da equipe técnica que tem a imagem antiga?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
