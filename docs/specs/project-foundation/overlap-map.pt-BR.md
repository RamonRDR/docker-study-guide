# Mapa de sobreposição

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

Nenhum guia publicado do Learning Hub ensina Docker, mas alguns ensinam as ideias de que ele depende. Este mapa define o que cada módulo acrescenta. Os links apontam para releases publicadas e são leitura opcional.

| Módulo | Já ensinado em | O que há lá | O que este guia acrescenta |
|---|---|---|---|
| M00 | [Terminal: reproducibility](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m06/reproducibility/README.pt-BR.md) | Ambientes reproduzíveis sem containers | O que um container acrescenta, e o custo dele |
| M01, M02 | [Terminal: processes](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/processes/README.pt-BR.md), [Terminal: stopping](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/stop-process/README.pt-BR.md), [Terminal: exit status](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m00/exit-status/README.pt-BR.md) | Processos, sinais e código de saída no shell | As mesmas ideias para o PID 1 e a vida de um container |
| M03 | [Terminal: environment](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.pt-BR.md), [Terminal: permissions](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/permissions/README.pt-BR.md), [SQL: backup](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/backup-restore/README.pt-BR.md) | Variáveis de ambiente, permissões de arquivos e backup de banco | Variáveis, permissões e backup entre imagem, container e volume |
| M04 | [Terminal: network diagnosis](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/network-diagnostics/README.pt-BR.md), [HTTP: DNS and TLS](https://github.com/RamonRDR/http-api-study-guide/blob/v1.1.0/modules/m00/dns-tcp-tls-overview/README.pt-BR.md) | DNS, portas e diagnóstico em uma máquina | Nomes, portas e isolamento entre containers |
| M05 | [FastAPI: settings](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m03/settings/README.pt-BR.md), [Git: YAML](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.pt-BR.md) | Configurações da aplicação e sintaxe YAML | Como o Compose resolve arquivos, variáveis e ordem de início |
| M06 | [SQL: PostgreSQL](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m00/installing-postgresql/README.pt-BR.md), [FastAPI: migrations](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m05/alembic-migrations/README.pt-BR.md), [Testing: integration level](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m05/choosing-the-level/README.pt-BR.md) | PostgreSQL instalado na máquina, migrações com Alembic e a escolha do nível de teste | A API e o banco como serviços, com um banco descartável para testes. Nada novo de SQL ou FastAPI |
| M07 | [FastAPI: secrets](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.1.0/modules/m06/secrets-and-hardening/README.pt-BR.md), [SQL: connection secrets](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m10/connection-secrets/README.pt-BR.md) | Segredos e proteção dentro de uma aplicação e de um banco | Segredos em camadas e builds, privilégios e atualização de imagens |
| M08 | [Terminal: troubleshooting](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.pt-BR.md), [Git: runners](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/05-runners-and-execution-environments/README.pt-BR.md) | Um método de diagnóstico e onde os jobs de CI rodam | Evidências de estados, logs, saúde e limites de containers. CI não é ensinado |

## Regras para autores

- Explique só o mínimo de que a aula precisa, com outras palavras e exemplos do Stockyard.
- Nunca copie texto, código ou exercícios de outro guia.
- Indique o outro guia como aprofundamento opcional, nunca como passo obrigatório.
- Se uma aula não tiver nada a acrescentar a este mapa, proponha uma mudança antes de escrevê-la.
