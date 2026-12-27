# Opções de segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opções que reduzem o que um container pode fazer e quanto da máquina ele pode usar.

## `docker run --user`

Escolhe o usuário do processo e vence o `USER` da imagem. No Compose, a chave é `user`.

**Sintaxe**

```text
docker run --user USER[:GROUP] IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001:10001 --cap-drop ALL practice-python:3.12 id
```

**Observação:** Um número não precisa existir na imagem, mas um nome precisa. O usuário pode perder o acesso a arquivos que pertencem a outro, como os de um volume antigo.

**Aula:** [Executar sem root](../../modules/m07/running-without-root/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --cap-drop ALL`

Retira todas as capacidades, os pedaços do poder de root que a engine dá por padrão. No Compose, a chave é `cap_drop`.

**Sintaxe**

```text
docker run --cap-drop ALL IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL practice-python:3.12 grep Cap /proc/self/status
```

**Observação:** Um programa que precisa trocar o dono de arquivos ou trocar de usuário pode falhar. Antes, descubra se outro usuário ou uma pasta preparada evita essa necessidade.

**Aula:** [Reduzir privilégios](../../modules/m07/dropping-privileges/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/containers/run/#runtime-privilege-and-linux-capabilities)

## `docker run --security-opt no-new-privileges:true`

Impede que o processo e os filhos dele ganhem mais privilégios do que tinham no início, por exemplo por um programa como o `su`. No Compose, a chave é `security_opt`.

**Sintaxe**

```text
docker run --security-opt no-new-privileges:true IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --security-opt no-new-privileges:true practice-python:3.12 grep NoNewPrivs /proc/self/status
```

**Observação:** Não tira nada de um processo que já começa como root. Use junto com um usuário comum e `--cap-drop ALL`, não no lugar deles.

**Aula:** [Reduzir privilégios](../../modules/m07/dropping-privileges/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --read-only`

Deixa o sistema de arquivos do container só para leitura. No Compose, a chave é `read_only`.

**Sintaxe**

```text
docker run --read-only [--tmpfs PATH] IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --user 10001 --cap-drop ALL --read-only --tmpfs /tmp:size=16m practice-python:3.12 python -c "open('/tmp/ok.txt', 'w').write('ok'); print('written')"
```

**Observação:** Os volumes continuam graváveis. Quando um programa falha com "Read-only file system", abra só o caminho da mensagem, em vez de tirar a opção.

**Aula:** [Containers só de leitura e tmpfs](../../modules/m03/tmpfs-and-read-only/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `docker run --memory`

Limita a memória do container, para que um programa não use toda a memória da máquina. No Compose, a chave é `mem_limit`.

**Sintaxe**

```text
docker run --memory SIZE IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --memory 64m --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('small enough')"
```

**Observação:** Um processo que passa do limite é encerrado à força, normalmente com o código 137. Se a máquina tem swap, o container também pode usar swap até o mesmo tamanho, a menos que `--memory-swap` diga outra coisa.

**Aula:** [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/containers/resource_constraints/)

## `docker run --cpus`

Limita quanto tempo de processador o container pode usar. `0.5` é metade de um processador. No Compose, a chave é `cpus`.

**Sintaxe**

```text
docker run --cpus NUMBER IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --rm --cpus 0.5 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print(sum(range(1000000)))"
```

**Observação:** Um container neste limite fica mais lento e não é encerrado. Um limite baixo demais pode fazer uma verificação de saúde falhar por falta de tempo.

**Aula:** [Limites de memória e CPU](../../modules/m08/resource-limits/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/containers/resource_constraints/)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Saúde e reinício](../health-and-restart/README.pt-BR.md) · [Próxima: Inspeção e logs](../inspection-and-logs/README.pt-BR.md)
