# Healthcheck

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um healthcheck que diferencia um processo em execução de um serviço que responde

## Pré-requisitos

[Sinais e PID 1](../signals-and-pid-one/README.pt-BR.md).

## Conceitos

`running` significa só que o processo principal existe. Um serviço pode estar rodando e não responder: talvez ainda esteja carregando, ou travado. Um healthcheck é um comando que o engine executa dentro do container, de tempos em tempos, para perguntar ao próprio serviço.

O código de saída do comando é a resposta: 0 é saudável, e 1 é não saudável. As opções definem o ritmo:

| Opção | Significado | Padrão |
|---|---|---|
| `--interval` | Tempo entre duas verificações | 30 segundos |
| `--timeout` | Tempo limite de uma verificação | 30 segundos |
| `--start-period` | Tempo para iniciar, em que as falhas não contam | 0 |
| `--retries` | Falhas seguidas até `unhealthy` | 3 |

O estado vai de `starting` para `healthy` ou `unhealthy`. O Docker Engine só mostra: ele não reinicia um container não saudável. Outras ferramentas usam a informação, como o Compose, que pode esperar por um serviço saudável.

## Exemplos

A prática tem um serviço pequeno na porta 9000. O healthcheck do Dockerfile é:

```dockerfile
HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
```

Execute o serviço e também um container da mesma imagem em que o serviço nunca inicia, porque só dorme:

```bash
docker build --tag health-weak:1 practice/m02/healthcheck/start
docker run --detach --name service-weak --cap-drop ALL health-weak:1
docker run --detach --name asleep-weak --cap-drop ALL health-weak:1 python -c "import time; time.sleep(120)"
docker ps --filter ancestor=health-weak:1 --format "{{.Names}}: {{.Status}}"
```

Repita o último comando depois de cerca de 15 segundos.

## Resultados esperados

No começo, os dois mostram `(health: starting)`. Depois:

```text
asleep-weak: Up 15 seconds (healthy)
service-weak: Up 15 seconds (healthy)
```

O segundo container não atende ninguém e está "saudável". A verificação só pergunta se o Python existe, então nunca pode falhar. É pior do que não ter verificação, porque as pessoas confiam nela.

## Erros comuns

Usar `curl` na verificação: a imagem `slim` não o tem, então a verificação sempre falha; o Python pode fazer a requisição. Perguntar na porta publicada da sua máquina: a verificação roda dentro do container, então usa `127.0.0.1` e a porta interna. Fazer a verificação depender de outros serviços: se o banco cair, todos os seus containers ficam não saudáveis juntos.

## Segurança

O Docker guarda a saída das últimas verificações, e `docker inspect` a mostra. Não imprima ali senhas nem dados de clientes. O endereço da verificação responde a qualquer um que alcance o serviço, então deve dizer só "ok", sem versões nem detalhes internos.

## Atividade guiada

Leia `check.py`, que já existe na pasta: quando ele termina com 0, e quando com 1? Depois, faça o Dockerfile usá-lo:

```bash
python practice/check.py m02/healthcheck
```

```text
Checking practice/m02/healthcheck/start/Dockerfile
problem: missing instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "check.py"]
problem: remove this instruction: HEALTHCHECK --interval=2s --timeout=3s --start-period=2s --retries=3 CMD ["python", "--version"]
Result: 2 problem(s).
```

Construa `health-real:1` e repita o experimento com os nomes `service-real` e `asleep-real`. Preveja os dois estados e em cerca de quantos segundos o segundo muda. O intervalo de 2 segundos é bom para produção? Compare com a [resposta](../answers/README.pt-BR.md#healthcheck).

## Resumo

Um bom healthcheck pede uma resposta ao serviço e pode falhar. Teste-o com um serviço que não funciona. O engine só informa o estado; decidir o que fazer cabe a uma pessoa ou a outra ferramenta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Sinais e PID 1](../signals-and-pid-one/README.pt-BR.md) · [Próxima: Revisar um Dockerfile](../reviewing-a-dockerfile/README.pt-BR.md)
