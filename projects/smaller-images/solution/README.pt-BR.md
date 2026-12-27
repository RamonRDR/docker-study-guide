# Smaller Images: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

```dockerfile
# practice/m09/smaller-images/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
WORKDIR /srv
COPY requirements-build.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements-build.txt
COPY build_site.py ./
COPY pages ./pages
RUN python build_site.py

# The next stage takes its files from here, so the build always runs this check.
FROM build AS check
COPY check_site.py ./
RUN python check_site.py

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY --from=check /srv/site ./site
COPY manual.py ./
USER 10001:10001
EXPOSE 8050
CMD ["python", "manual.py"]
```

**A tabela de evidências**, com o Docker 29:

| O que saiu | Para que servia | Peso no histórico | Prova |
|---|---|---|---|
| Desenhos grandes em `work` | A gráfica | 23,1 MB | `ls /srv` mostra só `manual.py` e `site` |
| Markdown e Pygments | Criar o HTML | 11 MB | `import markdown` dá `ModuleNotFoundError` |
| Dois scripts, a lista de pacotes e as páginas | O build | Menos de 0,1 MB | O mesmo `ls` |
| Remoção com `rm` | Esconder a primeira linha | 8 kB a mais, e não a menos | A linha não está mais no histórico |

## Resultado esperado

```text
$ python practice/check.py m09/smaller-images --answer --run
Checking practice/m09/smaller-images/answer/Dockerfile
Result: no problem found.
```

Os tamanhos na máquina em que este projeto foi escrito:

```text
IMAGE               DISK USAGE   CONTENT SIZE
workshop-manual:1        215MB         46.5MB
workshop-manual:2        178MB         43.4MB
```

Com o link quebrado, o build é interrompido:

```text
index.html: seals.html does not exist
ERROR: failed to build: failed to solve: process "/bin/sh -c python check_site.py" did not complete successfully: exit code: 1
```

**O parágrafo para a oficina.** "O manual agora leva só as páginas e o programa que as mostra. O primeiro download ficou 3 MB menor, de 46 para 43, e ocupa 37 MB a menos no computador. A maior parte do que resta é a base de que todo programa desse tipo precisa, e ela é baixada uma vez só. As próximas versões do manual serão downloads pequenos."

Para limpar:

```bash
docker image rm workshop-manual:1 workshop-manual:2
```

## Decisões

**A verificação está no caminho da imagem final.** O builder executa só as etapas de que a última precisa. Com `COPY --from=build`, a etapa `check` ficaria no arquivo e nunca rodaria, e o link quebrado passaria sem nenhuma mensagem. Copiar de `check` não custa nada, porque ela tem os mesmos arquivos.

**Os desenhos comprimidos pesam pouco.** Eles ocupam 23 MB no disco e muito menos no download, porque um desenho de duas cores comprime bem. Por isso as duas colunas melhoraram em quantidades tão diferentes. Diga os dois números, ou você promete demais a quem tem internet lenta.

**Rejeitado: juntar tudo em um `RUN` que também apaga.** Tiraria `work` das camadas, mas estraga o cache, mistura quatro assuntos em uma linha e deixa os pacotes.

**Rejeitado: gerar o site na máquina e copiar.** O Dockerfile seria mais curto, mas o resultado dependeria dos pacotes de cada pessoa, e ninguém conferiria os links.

## Extensões

1. Gere só a primeira etapa e copie a pasta de um container que nunca inicia:

```bash
docker build --target build --tag workshop-drawings:1 practice/m09/smaller-images/start
docker create --name drawings --cap-drop ALL workshop-drawings:1
docker cp drawings:/srv/work drawings
docker rm drawings
docker image rm workshop-drawings:1
```

O comando usa a etapa `build` do seu arquivo corrigido. Apague a pasta `drawings` no final.

2. O site é só arquivos, então uma imagem de um servidor web pequeno, sem Python, bastaria. Você perderia o programa que a equipe conhece e ganharia outra base para acompanhar e atualizar. `python:3.12-alpine` é um passo menor: o servidor usa só a biblioteca padrão, então provavelmente funcionaria, mas teste. Escolha por quem mantém, e não só pelo tamanho.
3. A instalação dos pacotes vem do cache, e `COPY pages`, a criação do site e a verificação rodam de novo. Na imagem final, a base continua igual. As camadas de `site` e `manual.py` vêm depois dela e são pequenas, então a pessoa baixa alguns kilobytes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
