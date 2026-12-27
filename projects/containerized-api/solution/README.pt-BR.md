# Containerized API: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

```dockerfile
# practice/m09/containerized-api/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY toolshed ./toolshed

# The files stay with root, so the program can read them and cannot change them.
USER 10001:10001

# Without this address, the program listens only inside the container.
ENV TOOLSHED_HOST=0.0.0.0
EXPOSE 8070
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=3 CMD ["python", "-m", "toolshed.probe"]
CMD ["python", "-m", "toolshed"]
```

O outro arquivo recusa tudo, deixa a pasta entrar e tira um arquivo de novo:

```text
# practice/m09/containerized-api/answer/.dockerignore
# Refuse everything, let the program in, and take its private file out again.
*
!toolshed
toolshed/members.csv
**/__pycache__
```

## Resultado esperado

```text
$ python practice/check.py m09/containerized-api --answer --run
Checking practice/m09/containerized-api/answer/Dockerfile
Result: no problem found.
```

Os mesmos comandos nas duas imagens, na máquina em que este projeto foi escrito:

| O que você pergunta | `toolshed:1` | `toolshed:2` |
|---|---|---|
| `curl` a partir da máquina | `Recv failure: Connection reset by peer` | `{"drill": 2, "ladder": 1, "sander": 3}` |
| Primeira linha do log | `toolshed listens on 127.0.0.1:8070` | `toolshed listens on 0.0.0.0:8070` |
| Usuário | 0 | 10001 |
| `members.csv` na imagem | Sim | Não |
| Processo principal | `/bin/sh -c python -m toolshed` | `python -m toolshed` |
| `docker stop` | 10,2 segundos, código 137 | 0,2 segundo, código 0 |

Remova o que você criou:

```bash
docker rm --force toolshed-2
docker image rm toolshed:1 toolshed:2
```

## Decisões

**O endereço é uma decisão da imagem.** O padrão `127.0.0.1` é bom na máquina da pessoa voluntária. Em um container, faz o programa responder só a si mesmo. O healthcheck ainda passaria, porque roda do lado de dentro. A variável muda o endereço sem tocar no código.

**A ordem no `.dockerignore`.** A última linha que corresponde decide. Com `toolshed/members.csv` antes de `!toolshed`, os telefones entrariam de novo. Tirar o arquivo da pasta é ainda melhor, mas não cabe a você reorganizar o programa da outra pessoa, então avise-a.

**Os arquivos ficam com o root.** Todos os usuários podem lê-los, e o programa só precisa disso.

**Rejeitado: `COPY . .` com um bom `.dockerignore`.** Hoje o resultado é o mesmo. Os dois arquivos protegem um ao outro: se alguém enfraquecer um deles, os testes e as anotações ainda ficam de fora.

**Rejeitado: `ENTRYPOINT`.** O Toolshed é um serviço que não recebe argumentos. Só com `CMD`, uma pessoa pode trocar o comando para olhar por dentro.

## Extensões

1. Funciona, também depois de um empréstimo. O programa lê seus arquivos e guarda os empréstimos na memória. É um bom motivo para usar `--read-only` no computador do depósito.
2. Só o lado esquerdo muda: `--publish 127.0.0.1:9000:8070`. O programa, o healthcheck e o `EXPOSE` continuam com 8070. Ninguém precisa de uma imagem nova para escolher uma porta da máquina.
3. A escada está livre de novo, porque o empréstimo existia só na memória do container antigo. O programa precisa gravar os empréstimos em um arquivo ou banco, em um volume. Até lá, avise ao depósito que cada reinício esquece os empréstimos. O próximo projeto, [Persistent Stock Data](../../persistent-stock-data/README.pt-BR.md), trata disso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
