# Uma imagem para o FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir uma imagem FastAPI sem root a partir do lock com hashes

## Pré-requisitos

[PostgreSQL em container](../postgresql-container/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

A versão 0.1.0 usava só a biblioteca padrão. A versão 0.2.0 usa três pacotes: FastAPI, o framework; Uvicorn, o servidor que recebe os pedidos HTTP e chama a aplicação; e psycopg, que fala com o PostgreSQL. Isso muda quatro pontos da imagem:

- **Duas listas de pacotes.** `requirements.in` tem os três que as pessoas escolheram. `requirements.txt` é o lock que uma ferramenta gerou a partir dele: todos os pacotes, com versão e hashes. As pessoas editam o primeiro, e a imagem instala o segundo.
- **Nenhum compilador.** `psycopg[binary]` traz um cliente do PostgreSQL já compilado, então a base `slim` basta.
- **O comando é o servidor.** `uvicorn app.main:app` significa o objeto `app` no arquivo `app/main.py`. Por padrão, o Uvicorn [escuta em 127.0.0.1](https://github.com/encode/uvicorn/blob/master/docs/settings.md), então o comando precisa de `--host 0.0.0.0`.
- **Os arquivos SQL vão junto.** A mesma imagem inicia a API e prepara o banco, então ela leva a pasta `migrations`.

## Exemplos

Leia o [Dockerfile](../../../stockyard-postgresql/Dockerfile) e construa a imagem. Depois pergunte a ela pelo usuário, pelos arquivos, pelas ferramentas e pelos pacotes:

```bash
docker build --tag fastapi-demo:1 stockyard-postgresql
docker run --rm --cap-drop ALL fastapi-demo:1 id
docker run --rm --cap-drop ALL fastapi-demo:1 ls
docker run --rm --cap-drop ALL fastapi-demo:1 python -c "import shutil; print(shutil.which('gcc'), shutil.which('curl'))"
docker run --rm --cap-drop ALL fastapi-demo:1 pip list --no-cache-dir
```

## Resultados esperados

Um usuário comum, só os arquivos necessários, e nenhum compilador ou `curl`. Por isso o healthcheck usa Python:

```text
uid=10001 gid=10001 groups=10001
app
migrations
requirements.txt
None None
```

`pip list` mostra muito mais pacotes do que os três de `requirements.in`. Os outros são dependências deles, e só o lock fixa as versões.

## Erros comuns

Editar `requirements.txt` à mão: os hashes deixam de conferir; mude `requirements.in` e gere o lock de novo. Usar `--reload` no comando da imagem: ele vigia os arquivos para reiniciar o servidor e serve só para desenvolvimento. "Could not import module": o nome antes dos dois pontos não é o caminho do arquivo, ou a pasta não foi copiada.

## Segurança

O código e os pacotes pertencem ao root, e a API roda como o usuário 10001, então uma falha na API não consegue mudá-los. Os hashes provam que um pacote é o do lock, não que ele está livre de vulnerabilidades: um lock também precisa de atualizações.

## Atividade guiada

O Dockerfile em `practice/m06/fastapi-image/start` tem três erros. Leia primeiro e tente encontrá-los. Depois preveja se este build termina, e execute com o verificador:

```bash
docker build --tag fastapi-demo:2 --file practice/m06/fastapi-image/start/Dockerfile stockyard-postgresql
python practice/check.py m06/fastapi-image
```

```text
Checking practice/m06/fastapi-image/start/Dockerfile
problem: missing instruction: COPY requirements.txt ./
problem: missing instruction: RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
problem: missing instruction: COPY migrations ./migrations
problem: missing instruction: CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
problem: remove this instruction: COPY requirements.in ./
problem: remove this instruction: RUN pip install --no-cache-dir --requirement requirements.in
Result: 6 problem(s).
```

Corrija o arquivo e execute o verificador com `--run`. Qual arquivo do projeto parou o primeiro build? Quais dos três erros um build nunca mostraria? Compare com a [resposta](../answers/README.pt-BR.md#uma-imagem-para-o-fastapi).

## Resumo

A imagem de um projeto FastAPI instala o lock antes do código, roda o Uvicorn em `0.0.0.0` com um usuário comum e leva os arquivos SQL. As pessoas editam `requirements.in`, e a imagem nunca o usa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: PostgreSQL em container](../postgresql-container/README.pt-BR.md) · [Próxima: Conectar a API ao banco](../connecting-api-and-database/README.pt-BR.md)
