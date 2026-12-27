# M02: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Seu primeiro Dockerfile

As quatro instruções, depois da linha `FROM`:

```dockerfile
WORKDIR /srv
COPY low_stock.py .
USER 10001:10001
CMD ["python", "low_stock.py"]
```

```bash
docker build --tag low-stock:1 practice/m02/first-dockerfile/start
docker run --rm --cap-drop ALL low-stock:1
docker image rm first-dockerfile:1 low-stock:1
```

O container imprime os dois itens abaixo de 20:

```text
order BOLT-M8
order WASHER-M8
```

Com `COPY` antes, o arquivo iria para a pasta de trabalho da imagem base, que é `/`. Depois, `WORKDIR` mudaria para `/srv`, e o Python não encontraria `low_stock.py` ali. Uma instrução só afeta as que vêm depois dela. O arquivo completo está [aqui](../../../practice/m02/first-dockerfile/answer/Dockerfile).

[Voltar para a aula](../first-dockerfile/README.pt-BR.md)

## Contexto de build e .dockerignore

O [arquivo](../../../practice/m02/build-context/answer/.dockerignore) corrigido:

```text
# Refuse everything, then let in only what the image needs.
*
!stock.py
```

```bash
docker build --tag context-clean:1 practice/m02/build-context/start
docker run --rm --cap-drop ALL context-clean:1
docker image rm context-leak:1 context-clean:1
```

O container imprime só `stock.py`. O Dockerfile também não está na imagem: o build consegue lê-lo, mas `COPY` não pode levá-lo.

Se as linhas trocarem de lugar, `*` será a última que corresponde a `stock.py`; o programa fica de fora, e o container falha porque o Python não o encontra. Se um novo arquivo privado aparecer amanhã, ele fica de fora sem nenhuma mudança, porque a lista diz só o que pode entrar. Com uma lista de recusas, alguém teria que lembrar de incluí-lo.

[Voltar para a aula](../build-context/README.pt-BR.md)

## Usar o cache do build

`install.py` lê só `dependencies.txt`. A ordem corrigida:

```dockerfile
WORKDIR /srv
COPY install.py dependencies.txt ./
RUN python install.py
COPY app.py ./
USER 10001:10001
CMD ["python", "app.py"]
```

```bash
docker build --progress plain --tag cache-fixed:1 practice/m02/layer-cache/start
```

| Mudança | `COPY install.py …` | `RUN python install.py` | `COPY app.py ./` |
|---|---|---|---|
| Comentário em `app.py` | `CACHED` | `CACHED` | Roda |
| Linha em `dependencies.txt` | Roda | Roda, 5 segundos | Roda |

Na segunda mudança, `app.py` é o mesmo, mas o passo dele vem depois de um que rodou de novo. Isso está certo: a instalação se repete exatamente quando a lista muda. O arquivo completo está [aqui](../../../practice/m02/layer-cache/answer/Dockerfile). Para terminar, desfaça suas mudanças em `app.py` e `dependencies.txt` e remova as imagens:

```bash
docker image rm cache-start:1 cache-fixed:1
```

[Voltar para a aula](../layer-cache/README.pt-BR.md)

## Instalar dependências Python

A parte corrigida, no [arquivo completo](../../../practice/m02/python-dependencies/answer/Dockerfile):

```dockerfile
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes --requirement requirements.txt
COPY report.py ./
```

```bash
docker build --tag pip-lock:1 practice/m02/python-dependencies/start
docker run --rm --cap-drop ALL pip-lock:1
```

```text
| sku     |   quantity |
|---------|------------|
| BOLT-M8 |         12 |
| NUT-M8  |         45 |
```

Com o hash trocado, o build falha e nenhuma imagem é criada. O pip mostra o que esperava e o que recebeu, resumido aqui:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
    Expected sha256 00b0622e567335c8…
         Got        f0b0622e567335c8…
```

O comando antigo instalaria sem reclamar. Essa é a diferença: o lock transforma uma mudança silenciosa em um erro que você pode investigar. `pip-lock:1` ainda aponta para a imagem boa, porque um build que falha não move a tag. Remova-a com:

```bash
docker image rm pip-lock:1
```

[Voltar para a aula](../python-dependencies/README.pt-BR.md)

## CMD e ENTRYPOINT

O primeiro container imprime `[ SAMPLE ]`. O segundo falha, porque `NUT-M8` substituiu o comando inteiro e o Docker procurou um programa com esse nome:

```text
exec: "NUT-M8": executable file not found in $PATH
```

O programa é sempre o mesmo, então vai para o `ENTRYPOINT`. Só o código muda, então a amostra vai para o `CMD`:

```dockerfile
ENTRYPOINT ["python", "label.py"]
CMD ["SAMPLE"]
```

```bash
docker build --tag shelf-label:2 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL shelf-label:2
docker image rm which-command:1 shelf-label:1 shelf-label:2
```

```text
[ NUT-M8 ]
[ WASHER-M8 ]
[ SAMPLE ]
```

O arquivo completo está [aqui](../../../practice/m02/cmd-and-entrypoint/answer/Dockerfile).

[Voltar para a aula](../cmd-and-entrypoint/README.pt-BR.md)

## Sinais e PID 1

O [script](../../../practice/m02/signals-and-pid-one/answer/start.sh) corrigido muda uma linha:

```text
exec python worker.py
```

```bash
docker build --tag stock-worker:2 practice/m02/signals-and-pid-one/start
docker run --detach --name worker-2 --cap-drop ALL stock-worker:2
docker exec worker-2 python -c "print(open('/proc/1/cmdline').read().split(chr(0)))"
docker stop worker-2
docker inspect --format "{{.State.ExitCode}}" worker-2
docker logs worker-2
docker rm worker-2
docker image rm stock-worker:1 stock-worker:2
```

O PID 1 é o Python, a parada leva menos de um segundo, o código de saída é 0, e a última mensagem aparece:

```text
['python', 'worker.py', '']
0
preparing
worker started
worker saved its work and stopped
```

A linha `echo "finished"` nunca apareceria. Depois do `exec`, o shell não existe mais, então não há quem leia a linha seguinte do script.

[Voltar para a aula](../signals-and-pid-one/README.pt-BR.md)

## Healthcheck

`check.py` termina com 0 quando o serviço responde em `/health`, e com 1 quando não há resposta em 2 segundos ou a resposta é um erro. A linha corrigida está no [arquivo completo](../../../practice/m02/healthcheck/answer/Dockerfile):

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
```

```bash
docker build --tag health-real:1 practice/m02/healthcheck/start
docker run --detach --name service-real --cap-drop ALL health-real:1
docker run --detach --name asleep-real --cap-drop ALL health-real:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-real:1 --format "{{.Names}}: {{.Status}}"
docker inspect --format "{{(index .State.Health.Log 0).Output}}" asleep-real
```

Depois de cerca de 15 segundos, os dois últimos comandos mostram:

```text
asleep-real: Up 15 seconds (unhealthy)
service-real: Up 15 seconds (healthy)
no answer: <urlopen error [Errno 111] Connection refused>
```

A mudança precisa de três falhas seguidas, uma a cada 2 segundos, depois dos 2 segundos em que elas não contam: cerca de 10 segundos com o tempo de cada verificação. O container continua `Up`: o engine não o reiniciou.

Dois segundos são bons para uma aula, porque você vê logo o resultado. Em produção, cada verificação inicia um processo novo, então um intervalo maior, como 10 a 30 segundos, costuma bastar. Limpe tudo:

```bash
docker stop service-weak service-real
docker rm --force service-weak asleep-weak service-real asleep-real
docker image rm health-weak:1 health-real:1
```

Os dois containers que dormem não têm nada para salvar, então `--force` serve para eles.

[Voltar para a aula](../healthcheck/README.pt-BR.md)

## Revisar um Dockerfile

1. **Versão fixada.** `FROM python:3.12-slim` pode trazer outra imagem amanhã, então dois builds do mesmo commit podem ser diferentes. Acrescente o digest.
2. **Ordem.** `COPY service.py ./` vem antes de `RUN python load.py`, então cada mudança no código carrega os dados de novo. Copie o código depois.
3. **Usuário.** `USER root` anula a linha anterior, e uma falha no serviço daria root no container. O comentário fala de um servidor antigo, e este serviço só lê. Remova a linha.
4. **Comando.** `CMD python service.py` coloca um shell como PID 1. O sinal não chega ao Python, e a parada leva 10 segundos e termina com 137. Use a forma de lista.

O verificador tem cinco linhas porque `USER root` quebra duas regras de uma vez. O arquivo corrigido:

```dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
WORKDIR /srv
COPY load.py suppliers.csv ./
RUN python load.py
COPY service.py ./
USER 10001:10001
EXPOSE 9000
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:9000', timeout=2)"]
CMD ["python", "service.py"]
```

`load.py` cria `suppliers.db` em `/srv`, uma pasta que o `WORKDIR` criou para o root. Com o usuário comum já ativo, o build para com "unable to open database file". O root faz o trabalho do build, e o usuário comum executa o serviço. Teste e limpe:

```bash
docker build --tag supplier-service:2 practice/m02/reviewing-a-dockerfile/start
docker run --detach --name review-2 --cap-drop ALL supplier-service:2
docker exec review-2 id
docker exec review-2 python -c "import urllib.request as u; print(u.urlopen('http://127.0.0.1:9000').read().decode())"
docker stop review-2
docker inspect --format "{{.State.ExitCode}}" review-2
docker rm review-2
docker image rm supplier-service:1 supplier-service:2
```

Agora o usuário é 10001, o serviço responde `2 suppliers`, a parada leva menos de um segundo, e o código de saída é 0. O arquivo completo está [aqui](../../../practice/m02/reviewing-a-dockerfile/answer/Dockerfile).

[Voltar para a aula](../reviewing-a-dockerfile/README.pt-BR.md)
