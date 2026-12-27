# Containerized API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Empacotar uma API pequena em uma imagem fixada, sem root e que para de forma limpa

## Nível

Junior. Reserve de 1 a 2 horas.

## Pré-requisitos

[Revisar um Dockerfile](../../modules/m02/reviewing-a-dockerfile/README.pt-BR.md). Você também usa [Contexto de build e .dockerignore](../../modules/m02/build-context/README.pt-BR.md), [Sinais e PID 1](../../modules/m02/signals-and-pid-one/README.pt-BR.md), [Healthcheck](../../modules/m02/healthcheck/README.pt-BR.md) e [Variáveis de ambiente](../../modules/m03/environment-variables/README.pt-BR.md). O Docker está em execução, e o terminal está na pasta principal do guia.

## Cenário

Um bairro fictício tem um depósito com ferramentas que os membros pegam emprestadas. Uma pessoa voluntária escreveu o Toolshed, uma API pequena que diz quais ferramentas estão livres e registra um empréstimo. Ela funciona na máquina dessa pessoa. Agora precisa rodar no computador antigo do depósito, onde ninguém quer instalar o Python.

O primeiro Dockerfile gera uma imagem, o container diz `Up`, e nenhuma requisição de fora recebe resposta:

```dockerfile
# practice/m09/containerized-api/start/Dockerfile
# The first attempt. It builds, and nobody outside the container gets an answer.
FROM python:3.12-slim
COPY . .
CMD python -m toolshed
```

O programa está pronto, e você não o altera. Você entrega a imagem.

## Requisitos

1. A base é `python:3.12-slim` com o digest que este guia usa.
2. O programa fica em `/srv/toolshed`, e `/srv` é a pasta de trabalho. Nada mais do projeto entra na imagem.
3. `toolshed/members.csv` tem os telefones dos membros, e a API não o lê. Ele nunca entra na imagem, mesmo estando na mesma pasta do código.
4. O usuário e o grupo 10001 executam o programa e não conseguem alterar os arquivos dele.
5. O programa aceita requisições de fora do container na porta 8070, e o Dockerfile documenta essa porta.
6. A imagem verifica a si mesma com o módulo `toolshed.probe`: a cada 5 segundos, com limite de 3 segundos, período de início de 10 segundos e 3 tentativas. Escreva as opções nesta ordem.
7. `docker stop` encerra o programa em menos de um segundo, com código de saída 0.

## Como começar

Trabalhe em `practice/m09/containerized-api/start`. Leia primeiro `toolshed/__main__.py` e responda a três perguntas: em qual endereço ele escuta por padrão, qual variável muda isso e o que ele faz com SIGTERM?

Depois veja a falha com seus próprios olhos. Guarde os resultados, porque você vai comparar no final:

```bash
docker build --tag toolshed:1 practice/m09/containerized-api/start
docker run --detach --name toolshed-1 --cap-drop ALL --publish 127.0.0.1:8070:8070 toolshed:1
curl http://127.0.0.1:8070/tools
docker logs toolshed-1
docker exec toolshed-1 ls -A toolshed
docker stop toolshed-1
docker inspect --format "{{.State.ExitCode}}" toolshed-1
docker rm toolshed-1
```

Escreva o `.dockerignore` antes do Dockerfile. Em que ordem ficam as linhas, se a pasta entra e um dos arquivos dela não? Depois escreva o Dockerfile, gere a imagem `toolshed:2` e repita os comandos com os novos nomes.

## Confira seu trabalho

```bash
python practice/check.py m09/containerized-api
python practice/check.py m09/containerized-api --run
```

No começo, o primeiro comando encontra 14 problemas. Ele compara instruções completas e linhas completas do `.dockerignore`, então uma forma equivalente, como outra ordem das opções do healthcheck, também é recusada. Com `--run`, ele gera a imagem, espera até ela ficar saudável, olha o usuário e a para.

O verificador executa o container sem rede, então não consegue ver se a sua máquina recebe uma resposta. Ele também não lista os arquivos da imagem. Prove esses dois pontos por conta própria. Passar não prova que a imagem é segura. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Conteúdo da imagem | Entram arquivos privados ou inúteis | Entra só o programa | Você listou os arquivos e mostrou que os telefones não estão lá |
| Usuário | Root, ou o usuário é dono do código | Usuário 10001, com arquivos do root | Você tentou alterar um arquivo e mostra o erro |
| Acesso e saúde | Responde só por dentro | Responde na máquina, e a verificação pergunta ao serviço | Você explica por que saudável não significava acessível |
| Parada limpa | Leva 10 segundos e termina com 137 | Código de saída 0 em menos de um segundo | Você explica qual processo recebeu o sinal, antes e depois |

## Extensões

1. Execute sua imagem com `--read-only`. O Toolshed precisa de alguma pasta com escrita? E depois de um empréstimo?
2. O depósito quer a porta 9000 no computador dele. Qual parte do comando muda, e qual parte da imagem não muda?
3. Empreste a única escada (`ladder`) e crie o container de novo. O que a API diz sobre a escada? Do que o programa precisaria antes que o depósito possa confiar nele?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
