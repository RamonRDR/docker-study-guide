# Saúde e reinício

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Como um container informa se está saudável, e o que a engine faz quando ele termina.

## `HEALTHCHECK`

Registra na imagem um comando que a engine roda de tempos em tempos para perguntar ao serviço se ele responde.

**Sintaxe**

```text
HEALTHCHECK [--interval=TIME] [--timeout=TIME] [--start-period=TIME] [--retries=N] CMD ["PROGRAM", "ARG"]
```

**Exemplo**

```dockerfile
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=5 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8080/health', timeout=2)"]
```

**Observação:** A verificação precisa chamar o serviço, não só provar que um programa existe. O Docker Engine mostra `unhealthy`, mas não reinicia o container por causa disso.

**Aula:** [Healthcheck](../../modules/m02/healthcheck/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/dockerfile/#healthcheck)

## `docker run --health-cmd`

Acrescenta uma verificação de saúde a um container, ou substitui a da imagem. Ajuda com uma imagem que você não construiu.

**Sintaxe**

```text
docker run --health-cmd "COMMAND" [--health-interval TIME] [--health-retries N] IMAGE
```

**Exemplo**

```bash
docker run --detach --name shelf-db --user 70:70 --cap-drop ALL --tmpfs /var/lib/postgresql/data:uid=70,gid=70 --env POSTGRES_PASSWORD=not-a-real-password --health-cmd "pg_isready --host 127.0.0.1" --health-interval 2s practice-postgres:17
```

**Observação:** O comando roda dentro do container, então só pode usar os programas da imagem e a porta interna. Sem `--health-interval`, o primeiro resultado leva 30 segundos.

**Aula:** [PostgreSQL em container](../../modules/m06/postgresql-container/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/cli/docker/container/run/)

## `healthcheck`

A chave do Compose para uma verificação de saúde. `service_healthy` em `depends_on` precisa de uma aqui ou na imagem.

**Sintaxe**

```text
healthcheck:
  test: ["CMD", "PROGRAM", "ARG"]
  interval: TIME
  timeout: TIME
  retries: N
  start_period: TIME
```

**Exemplo**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    healthcheck:
      test: ["CMD", "pg_isready", "--host", "127.0.0.1", "--username", "stockyard"]
      interval: 2s
      timeout: 3s
      retries: 30
```

**Observação:** A lista precisa começar com `CMD`, ou com `CMD-SHELL` para uma linha de shell. Se a verificação falha no período de início, isso não conta como falha.

**Aula:** [Ordem de início e prontidão](../../modules/m05/startup-order/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/workload-spec/#healthcheck)

## `docker run --restart`

Diz à engine se ela deve iniciar o container de novo quando o processo termina.

**Sintaxe**

```text
docker run --restart no|on-failure[:N]|always|unless-stopped IMAGE [COMMAND]
```

**Exemplo**

```bash
docker run --detach --name retry-demo --restart on-failure:3 --user 10001 --cap-drop ALL practice-python:3.12 python -c "print('trying'); raise SystemExit(1)"
```

**Observação:** O padrão é `no`. Um reinício pode esconder um defeito: leia os logs e a contagem em `docker inspect --format "{{.RestartCount}}"`. Não pode ser usada junto com `--rm`.

**Aula:** [Políticas de reinício](../../modules/m08/restart-policies/README.pt-BR.md) · [Documentação](https://docs.docker.com/engine/containers/start-containers-automatically/)

## `restart`

A chave do Compose para a política de reinício de um serviço. `unless-stopped` serve para um serviço, e `on-failure:N` para uma tarefa que pode falhar por um momento.

**Sintaxe**

```text
restart: "no"|on-failure[:N]|always|unless-stopped
```

**Exemplo**

```yaml
services:
  api:
    image: stockyard-api:0.1.0
    restart: unless-stopped
```

**Observação:** Uma mudança nesta chave precisa de `docker compose up`, não de `restart`, porque ela pertence ao container. Com `always`, uma tarefa que termina bem recomeça sem fim.

**Aula:** [Políticas de reinício](../../modules/m08/restart-policies/README.pt-BR.md) · [Documentação](https://docs.docker.com/reference/compose-file/services/#restart)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Chaves de serviço do Compose](../compose-service-keys/README.pt-BR.md) · [Próxima: Opções de segurança](../security-options/README.pt-BR.md)
