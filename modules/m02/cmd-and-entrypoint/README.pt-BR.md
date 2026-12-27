# CMD e ENTRYPOINT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Prever qual comando um container executa a partir de CMD, ENTRYPOINT e argumentos

## Pré-requisitos

[Instalar dependências Python](../python-dependencies/README.pt-BR.md).

## Conceitos

`ENTRYPOINT` e `CMD` são duas listas que o Docker junta para formar o comando do container. O que você escreve depois do nome da imagem em `docker run` substitui o `CMD`, nunca o `ENTRYPOINT`.

| A imagem tem | `docker run image` executa | `docker run image X` executa |
|---|---|---|
| Só `CMD ["A", "B"]` | `A B` | `X` |
| `ENTRYPOINT ["E"]` e `CMD ["B"]` | `E B` | `E X` |

Use só `CMD` para um serviço, como uma API: é fácil substituí-lo quando você quer olhar por dentro. Use `ENTRYPOINT` com `CMD` para uma ferramenta que sempre executa o mesmo programa e recebe argumentos diferentes.

Os dois aceitam duas formas. A forma exec é uma lista em JSON, `["python", "show.py"]`, e executa o programa diretamente. A forma shell é texto simples, `python show.py`, e o executa por meio de `/bin/sh -c`. Prefira a forma exec; a próxima aula mostra mais um motivo.

## Exemplos

O exemplo imprime os argumentos que recebeu. O Dockerfile dele termina com:

```dockerfile
ENTRYPOINT ["python", "show.py"]
CMD ["BOLT-M8"]
```

```bash
docker build --tag which-command:1 practice/m02/cmd-and-entrypoint/example
docker image inspect --format "{{json .Config.Entrypoint}} {{json .Config.Cmd}}" which-command:1
docker run --rm --cap-drop ALL which-command:1
docker run --rm --cap-drop ALL which-command:1 NUT-M8 WASHER-M8
docker run --rm --cap-drop ALL which-command:1 python --version
docker run --rm --cap-drop ALL --entrypoint python which-command:1 --version
```

## Resultados esperados

```text
["python","show.py"] ["BOLT-M8"]
arguments: ['BOLT-M8']
arguments: ['NUT-M8', 'WASHER-M8']
arguments: ['python', '--version']
Python 3.12.16
```

A quarta linha é a surpresa: `python --version` não mostrou a versão do Python. Virou dois argumentos de `show.py`. Para substituir o programa, use `--entrypoint`, que vem antes do nome da imagem e também descarta o `CMD`.

## Erros comuns

Escrever duas linhas `CMD`: só a última vale. Usar aspas simples na lista, `['python']`: não é JSON válido, então o Docker trata a linha como texto de shell. Usar a forma shell no `ENTRYPOINT`: o shell ignora o `CMD` e os argumentos do `docker run`.

## Segurança

Quem pode executar a imagem também pode mudar o comando dela, com argumentos ou com `--entrypoint`. Um `ENTRYPOINT` é uma conveniência, não uma proteção. O que limita o container são o usuário, as permissões e o que você conecta a ele.

## Atividade guiada

`label.py` imprime uma etiqueta de prateleira para cada código que recebe. O Dockerfile em `practice/m02/cmd-and-entrypoint/start` tem só este comando:

```dockerfile
CMD ["python", "label.py", "SAMPLE"]
```

Preveja o que cada `docker run` faz e depois teste:

```bash
docker build --tag shelf-label:1 practice/m02/cmd-and-entrypoint/start
docker run --rm --cap-drop ALL shelf-label:1
docker run --rm --cap-drop ALL shelf-label:1 NUT-M8
python practice/check.py m02/cmd-and-entrypoint
```

O último comando mostra:

```text
Checking practice/m02/cmd-and-entrypoint/start/Dockerfile
problem: missing instruction: ENTRYPOINT ["python", "label.py"]
problem: missing instruction: CMD ["SAMPLE"]
problem: remove this instruction: CMD ["python", "label.py", "SAMPLE"]
Result: 3 problem(s).
```

Corrija o Dockerfile para que `docker run --rm --cap-drop ALL shelf-label:2 NUT-M8 WASHER-M8` imprima duas etiquetas, e uma execução sem argumentos imprima uma amostra. Compare com a [resposta](../answers/README.pt-BR.md#cmd-e-entrypoint).

## Resumo

O comando é `ENTRYPOINT` mais `CMD`, e os argumentos do `docker run` substituem só o `CMD`. Use a forma exec nos dois, e `--entrypoint` quando realmente precisar de outro programa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Instalar dependências Python](../python-dependencies/README.pt-BR.md) · [Próxima: Sinais e PID 1](../signals-and-pid-one/README.pt-BR.md)
