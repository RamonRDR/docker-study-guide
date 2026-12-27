# Validar um arquivo Compose

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler a configuração resolvida e encontrar opções inseguras ou inesperadas

## Pré-requisitos

[Reconstruir durante o desenvolvimento](../rebuild-and-watch/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

O que o Compose usa não é exatamente o que você escreveu. Ele preenche as variáveis, junta os arquivos, completa as formas curtas e acrescenta valores padrão. `docker compose config` mostra o resultado final e não inicia nada. Ele responde a duas perguntas:

- **O arquivo é válido?** Com `--quiet`, ele mostra só erros e avisos, e o código de saída é 0 se o arquivo é válido.
- **É o que eu quero?** Só você pode responder, lendo o resultado. Uma porta aberta ou uma pasta errada é válida.

Ao ler o resultado, procure cinco coisas:

| Olhe | Bom sinal | Mau sinal |
|---|---|---|
| `ports` | `host_ip: 127.0.0.1` | Outro endereço, ou nenhum `host_ip` |
| `volumes` do serviço | `type: volume` com o nome que você espera | `type: bind` com uma pasta que você não planejou |
| `cap_drop` | `ALL` | Uma lista menor, ou ausente |
| `read_only` | `true` | Ausente, o que significa falso |
| `environment` | Os valores que você previu | Valores vazios |

## Exemplos

A pasta `practice/m05/validating-compose/example` tem três arquivos com erros e um que é válido, mas surpreende. Confira:

```bash
docker compose --file practice/m05/validating-compose/example/typo.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/volume.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/indent.yaml config --quiet
docker compose --file practice/m05/validating-compose/example/surprise.yaml config --quiet
```

O último dá só um aviso. Leia o resultado dele, sem iniciar:

```bash
docker compose --file practice/m05/validating-compose/example/surprise.yaml config
```

## Resultados esperados

As quatro mensagens, sem o caminho e a hora. As palavras podem mudar com a versão do Compose; estas são da 5.8.1:

```text
services.web.port false schema
service "web" refers to undefined volume shelf: invalid compose project
services.image must be a mapping
The "WEB_PORT" variable is not set. Defaulting to a blank string.
```

- `port` não existe; a chave é `ports`.
- `shelf` é usado, mas não está declarado em `volumes` no fim.
- `image` tem espaços de menos antes, então o Compose o lê como o nome de um serviço.

O resultado do arquivo válido, resumido, tem duas surpresas: um texto vazio onde deveria estar a porta, e uma porta publicada sem `host_ip`, o que significa todos os endereços da máquina:

```yaml
command:
  - python
  - -m
  - http.server
  - ""
ports:
  - mode: ingress
    target: 8000
    published: "8097"
    protocol: tcp
```

## Erros comuns

Confiar em `config --quiet` como verificação de segurança: ele conhece o formato, não a sua intenção. Validar sem os mesmos arquivos e variáveis que você vai usar: `config` aceita `--file` e `--profile` como o `up`, então passe os mesmos. Procurar no resultado só valores ruins: uma linha ausente, como `read_only`, também é uma resposta.

## Segurança

O resultado mostra o valor de cada variável, inclusive das privadas. Para compartilhar a estrutura sem elas, use `docker compose config --no-interpolate`, que mantém `${NAME}` como foi escrito. Um valor digitado direto no arquivo ou em um `env_file` ainda aparece, então leia o texto antes de enviar.

## Atividade guiada

O arquivo `practice/m05/validating-compose/start/compose.yaml` é válido e parece ter todas as proteções. A parte `x-hardening` é um bloco que os serviços podem reaproveitar: `&hardening` dá um nome a ele, e `<<: *hardening` o traz para o serviço. Não inicie este projeto. Leia primeiro o arquivo e escreva o que você acha inseguro. Depois, leia o resultado e use a tabela:

```bash
docker compose --file practice/m05/validating-compose/start/compose.yaml config
```

Quantos problemas você encontrou só no resultado? Agora compare com o verificador:

```bash
python practice/check.py m05/validating-compose
```

```text
Checking practice/m05/validating-compose/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: Linux capabilities not dropped
problem: api: only named volumes are allowed
problem: missing data volume
Result: 5 problem(s).
```

Corrija o arquivo até o verificador aceitar, também com `--run`. Compare com a [resposta](../answers/README.pt-BR.md#validar-um-arquivo-compose).

## Resumo

`docker compose config` mostra o que o Compose vai usar de verdade. `--quiet` encontra erros de formato, e a sua leitura encontra o resto: portas abertas, pastas inesperadas, proteções perdidas e valores vazios. Faça isso antes do `up` e depois de cada mudança em um override ou em uma variável.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Reconstruir durante o desenvolvimento](../rebuild-and-watch/README.pt-BR.md)
