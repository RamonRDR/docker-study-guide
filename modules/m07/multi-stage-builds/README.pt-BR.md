# Builds em várias etapas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar as ferramentas de build da imagem final e medir a diferença

## Pré-requisitos

[Executar sem root](../running-without-root/README.pt-BR.md), acesso à internet para o build e o terminal na pasta principal do repositório.

## Conceitos

Algumas ferramentas só são necessárias para preparar o programa: um compilador, um empacotador, uma ferramenta de testes. Se ficam na imagem, todos fazem o download delas, alguém precisa atualizá-las, e quem ataca pode usá-las.

Apagá-las em um passo posterior não ajuda, porque a camada de baixo guarda os bytes. Um build em várias etapas resolve isso com duas imagens em um só Dockerfile. Cada `FROM` começa uma etapa nova, do zero:

- `FROM … AS build` dá um nome a uma etapa.
- `COPY --from=build` pega arquivos dessa etapa, e não da sua máquina.
- A última etapa é a imagem que recebe a tag. Só vai junto o que você copia para ela; `USER`, `ENV` e `WORKDIR` das outras etapas não vão.

## Exemplos

`practice/m07/multi-stage-builds/start` imprime etiquetas de prateleira em espanhol. As traduções estão em um arquivo de texto, e a ferramenta Babel o converte para o formato que o Python lê. Depois disso, `label.py` usa só a biblioteca padrão. O Dockerfile atual faz tudo em uma etapa. Faça o build e olhe as camadas:

```bash
docker build --tag staged-labels:1 practice/m07/multi-stage-builds/start
docker run --rm --cap-drop ALL staged-labels:1
docker history --format "table {{.Size}}\t{{.CreatedBy}}" staged-labels:1
docker run --rm --cap-drop ALL staged-labels:1 python -c "import babel; print(babel.__version__)"
```

## Resultados esperados

As etiquetas, depois as camadas deste Dockerfile que têm arquivos e a versão de uma ferramenta que o programa nunca usa:

```text
bolt = perno
washer = arandela
SIZE      CREATED BY
12.3kB    COPY label.py ./ # buildkit
152kB     RUN /bin/sh -c pybabel compile --directory l…
24.6kB    COPY locale ./locale # buildkit
47.2MB    RUN /bin/sh -c pip install --no-cache-dir --…
12.3kB    COPY requirements-build.txt ./ # buildkit
2.19.0
```

A camada mais pesada é o Babel. O resultado do trabalho dele são alguns kilobytes.

## Erros comuns

"not found" no `COPY --from`: o caminho é o da outra etapa, não o da sua máquina. Copiar a pasta `/` ou `/usr` inteira da etapa de build: as ferramentas voltam. Escrever `USER` só na primeira etapa: a última começa de novo como root. Prometer uma porcentagem para todo projeto: o ganho é o tamanho do que você deixa de fora, então um programa sem ferramentas de build não ganha quase nada.

## Segurança

Uma imagem menor tem menos programas para atualizar, mas não é segura só por ser pequena. A etapa de build também importa: ela executa código da internet na sua engine, então a base dela tem digest e os pacotes têm hashes.

## Atividade guiada

Divida `practice/m07/multi-stage-builds/start/Dockerfile` em duas etapas. A primeira se chama `build`, e as duas usam a mesma imagem no `FROM` e a pasta `/srv`:

```bash
python practice/check.py m07/multi-stage-builds
```

```text
Checking practice/m07/multi-stage-builds/start/Dockerfile
problem: missing instruction: COPY --from=build /srv/locale ./locale
problem: remove this instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
problem: remove this instruction: RUN pybabel compile --directory locale
Result: 3 problem(s).
```

"Remove" fala da última etapa; os dois comandos precisam ficar na primeira. Antes de fazer o build de `staged-labels:2`, preveja: quantos MB a imagem vai perder, e o que `import babel` vai fazer? O que aconteceria se a última etapa usasse `COPY locale ./locale`, sem `--from`? Compare com a [resposta](../answers/README.pt-BR.md#builds-em-várias-etapas).

## Resumo

Prepare em uma etapa e entregue outra. A imagem final recebe só os resultados que você copia. Meça com `docker image ls` e `docker history`, porque o ganho depende do que fica de fora.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Executar sem root](../running-without-root/README.pt-BR.md) · [Próxima: Reduzir privilégios](../dropping-privileges/README.pt-BR.md)
