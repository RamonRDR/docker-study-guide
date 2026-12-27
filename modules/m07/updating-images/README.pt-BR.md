# Atualizar imagens fixadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Atualizar um digest em uma mudança revisada e ler com critério um relatório de vulnerabilidades

## Pré-requisitos

[Segredos durante o build](../build-secrets/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Um digest protege você de surpresas e também de correções: a imagem fica como era no dia em que você a fixou. Por isso, um projeto com imagens fixadas precisa de um hábito, a atualização como uma mudança pequena e revisada:

1. Consulte o digest que a tag tem hoje.
2. Troque-o em todos os `FROM` e não mude mais nada.
3. Faça o build, teste e compare com a imagem antiga.
4. Registre o motivo no commit. Para voltar atrás, desfaça esse commit.

Um relatório de vulnerabilidades ajuda a decidir quando. Um scanner lista os pacotes de uma imagem e os compara com listas públicas de falhas conhecidas. A severidade descreve a falha em geral, não o seu serviço. Faça mais três perguntas sobre cada linha: existe uma correção, o pacote vai para a imagem final, e alguém consegue alcançá-lo no seu programa?

## Exemplos

Pergunte ao registry os digests de duas tags. Estes comandos não baixam nenhuma imagem:

```bash
docker buildx imagetools inspect python:3.12-slim
docker buildx imagetools inspect python:3.12.15-slim
```

O Dockerfile em `practice/m07/updating-images/start` tem um digest mais antigo, escrito quando `3.12-slim` apontava para o Python 3.12.15:

```dockerfile
FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

## Resultados esperados

Em 27 de dezembro de 2026, as duas respostas tinham estes digests, nesta ordem:

```text
Digest:    sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
Digest:    sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
```

O primeiro é o digest deste guia, com o Python 3.12.16. O segundo é o digest do exercício. O texto `3.12-slim` no Dockerfile não mudou, e só o digest diz que o arquivo está atrasado. Quando você ler isto, a tag pode apontar para uma imagem mais nova.

## Erros comuns

Atualizar só o último `FROM`: a etapa de build fica com as ferramentas antigas. Tirar o digest para "ter sempre a mais nova": cada máquina passa a ter uma imagem diferente, e ninguém revisa a mudança. Misturar a atualização com funções novas: se algo quebrar, você não sabe qual mudança foi. Trabalhar só até o relatório mostrar zero: algumas falhas ainda não têm correção, e outras não importam no seu serviço.

## Segurança

Um relatório sem achados não prova que uma imagem é segura: ele conhece só as falhas publicadas e não lê o seu código. Quando você aceitar uma falha, escreva por quê e quando vai olhar de novo. Para relatórios reais, duas opções são o [Docker Scout](https://docs.docker.com/scout/quickstart/), cujo guia começa pelo login em uma conta Docker, e o [Trivy](https://trivy.dev/docs/latest/guide/target/container_image/), um programa open source. Este guia não os executou.

## Atividade guiada

Primeiro, a decisão. O arquivo `practice/m07/updating-images/report.txt` é um relatório fictício sobre um serviço de preços:

```text
ID        SEVERITY  PACKAGE        INSTALLED  FIXED IN  WHERE
DEMO-001  CRITICAL  demo-archive   1.0        none      base image
DEMO-002  HIGH      demo-tls       3.1        3.2       base image
DEMO-003  HIGH      demo-compiler  9.0        9.1       build stage
DEMO-004  MEDIUM    demo-web       2.4        2.5       requirements.txt
DEMO-005  LOW       demo-shell     5.2        5.3       base image
```

O que o relatório não sabe: `demo-web` responde a todas as requisições da internet, `demo-tls` protege as chamadas a um fornecedor, e o serviço nunca abre arquivos compactados nem um shell. A nova imagem base tem as correções dos pacotes dela. Ponha as cinco linhas em ordem de ação e escolha para cada uma: agora, com a próxima atualização, ou aceitar e revisar em uma data.

Depois, a atualização. Mude o Dockerfile para o digest deste guia:

```bash
python practice/check.py m07/updating-images
```

```text
Checking practice/m07/updating-images/start/Dockerfile
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS build
problem: missing instruction: FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704 AS build
problem: remove this instruction: FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
Result: 4 problem(s).
```

Execute o verificador com `--run` e escreva uma mensagem de commit para a mudança. Compare com a [resposta](../answers/README.pt-BR.md#atualizar-imagens-fixadas).

## Resumo

Fixar exige atualizar. Troque o digest em todas as etapas, sozinho, com um teste e um motivo. Leia um relatório perguntando pela correção, pelo lugar e pelo uso de cada pacote, porque a severidade sozinha não dá a ordem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Segredos durante o build](../build-secrets/README.pt-BR.md) · [Próxima: Revisão de segurança de containers](../security-review/README.pt-BR.md)
