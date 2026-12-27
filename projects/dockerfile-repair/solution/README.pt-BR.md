# Dockerfile Repair: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

```dockerfile
# practice/m09/dockerfile-repair/answer/Dockerfile
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
ENV PYTHONUNBUFFERED=1
WORKDIR /srv
COPY make_zones.py zones.txt ./
RUN python make_zones.py
COPY board.py check.py ./
# Only this folder belongs to the user of the program.
RUN mkdir /state && chown 10001:10001 /state
USER 10001:10001
EXPOSE 8060
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 CMD ["python", "check.py"]
# The exec form lets CMD reach the program, and the stop signal too.
ENTRYPOINT ["python", "board.py"]
CMD ["--port", "8060"]
```

Os oito comentários, na ordem das linhas:

1. **`FROM python:3.12-slim`.** O mesmo Dockerfile pode dar outra imagem no mês que vem. Acrescente o digest.
2. **`ENV MAP_TOKEN=…`.** Todos que têm a imagem têm o token, e nenhum programa o lê. Remova a linha, e troque o token se ele for real.
3. **`RUN cd /srv`.** A mudança de pasta termina com aquele passo. Os arquivos foram para `/`, misturados com o sistema. Use `WORKDIR /srv`.
4. **`COPY . .`.** `pay.txt` e o Dockerfile entram, e cada mudança em `board.py` prepara as zonas de novo. Copie os quatro arquivos pelo nome, em dois passos.
5. **`chmod 777 /state`.** Qualquer processo do container pode alterar as contagens. Dê a pasta ao usuário do painel.
6. **`curl` no healthcheck.** A imagem não tem esse programa, então a verificação falha mesmo quando o painel está bem. Use `check.py`.
7. **`ENTRYPOINT python board.py`.** O shell recebe `--port 8060` e não repassa, então o painel usa o padrão dele, 8000. O shell também fica com o sinal de parada. Use a forma de lista.
8. **Falta `USER`.** O painel roda como root. Acrescente `USER 10001:10001` depois do último passo que precisa do root.

## Resultado esperado

```text
$ python practice/check.py m09/dockerfile-repair --answer --run
Checking practice/m09/dockerfile-repair/answer/Dockerfile
Result: no problem found.
```

O que os dois containers responderam aqui:

| Pergunta | Antes | Depois |
|---|---|---|
| Log | `board listens on port 8000` | `board listens on port 8060` |
| Pasta e usuário | `/` e 0 | `/srv` e 10001 |
| Processo principal | `/bin/sh -c "python board.py" --port 8060` | `python board.py --port 8060` |
| Saúde | `exec: "curl": executable file not found in $PATH` | `healthy` |
| Código de saída da parada | 137 | 0 |

Para terminar, remova as imagens que você gerou, por exemplo `docker image rm courier-board:1`.

## Decisões

**Procure defeitos que se escondem.** O healthcheck tinha dois motivos para falhar: não há `curl`, e ninguém está na porta 8060. Se você corrige só o primeiro, o estado continua `unhealthy`, e é fácil desfazer uma mudança certa. A mensagem da verificação mostra que o motivo é outro.

**`ENTRYPOINT` com `CMD` está certo aqui.** O painel sempre executa o mesmo programa e recebe uma opção. O defeito era a forma, e não a escolha.

**Rejeitado: instalar o `curl`.** Corrige o sintoma com um pacote novo para atualizar. O Python já está na imagem.

**Rejeitado: escrever a porta dentro de `board.py`.** O requisito 5 pede uma escolha, e o programa já tem a opção.

## Extensões

1. `check.py` sempre pergunta à porta 8060. Um caminho é manter 8060 dentro de todo container e escolher a porta da máquina com `--publish`. Não exige nenhuma mudança, e é o melhor aqui. Outro caminho é uma variável que os dois programas leiam.
2. `docker history --no-trunc` mostra a linha `ENV`, e `docker inspect` mostra a variável na configuração da imagem e de cada container. Qualquer pessoa que baixe a imagem pode ler.
3. Há mais de uma boa resposta. O digest que falta pode esperar um dia: ele não quebra a imagem de hoje. O token não pode esperar, porque você não consegue recolher uma imagem que alguém já baixou. Anote o que você aceitou e quando vai corrigir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
