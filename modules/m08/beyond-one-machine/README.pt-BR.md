# Além de uma máquina

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir quando o Compose basta e listar o que um ambiente de produção ainda exige

## Pré-requisitos

[Diagnosticar um conjunto quebrado](../debugging-a-broken-stack/README.pt-BR.md), com o terminal na pasta principal do repositório.

## Conceitos

O Compose administra os containers de uma engine, normalmente em uma máquina. Isso basta para desenvolvimento, testes e muitos sistemas pequenos em produção. A página da própria Docker sobre [Compose em produção](https://docs.docker.com/compose/how-tos/production/) começa com um só servidor.

Uma máquina basta quando as três respostas são sim:

- Uma máquina suporta a hora de maior movimento, com margem?
- Os usuários aceitam uma interrupção curta a cada atualização?
- Se a máquina se perder, a equipe consegue criar outra e restaurar o backup em um tempo aceitável?

Quando uma resposta é não, você precisa de um orquestrador: uma ferramenta que distribui containers entre várias máquinas, substitui os que falham e os atualiza aos poucos. O Kubernetes é o mais conhecido, e provedores de nuvem vendem serviços mais simples. Eles custam mais máquinas, mais conhecimento e mais coisas que podem falhar.

A produção exige mais do que o projeto deste guia tem, com ou sem orquestrador:

| Necessidade | Por quê |
|---|---|
| HTTPS e autenticação | O Stockyard responde a qualquer pessoa que alcance a porta, sem criptografia |
| Imagens de um registry, por digest | O servidor deve rodar o que foi testado, não construir de novo |
| Um gerenciador de segredos | Um arquivo no disco não registra quem o leu |
| Backups em outra máquina, com restauração testada | Um volume se perde junto com a máquina |
| Métricas, logs centrais e alertas | Alguém precisa saber da falha antes dos usuários |
| Atualizações do sistema e das imagens | As correções precisam chegar em uma data conhecida |

## Exemplos

Meça a interrupção de uma atualização. O projeto tem a API e um cliente que a chama cinco vezes por segundo e imprime uma linha só quando o resultado muda. `--force-recreate` substitui o container, como faria uma versão nova:

```bash
cd practice/m08/beyond-one-machine/example
docker compose up --build --detach
docker compose up --detach --force-recreate api
docker compose logs client
```

## Resultados esperados

Os seus tempos serão diferentes:

```text
client-1  | answer, 0.0 seconds after the last line
client-1  | no answer, 5.3 seconds after the last line
client-1  | answer, 0.6 seconds after the last line
```

O Compose para o container antigo e depois inicia o novo. No intervalo, ninguém responde. Esta API inicia muito rápido; uma maior pode levar muitos segundos.

## Erros comuns

Escolher o Kubernetes porque empresas grandes o usam: responda antes às três perguntas. Chamar de "alta disponibilidade" duas cópias em uma máquina: elas dividem o mesmo disco e o mesmo cabo de energia. Construir a imagem no servidor: o build pode falhar ali ou dar um resultado diferente. Tratar `restart: unless-stopped` como monitoramento: ele inicia o serviço de novo e não avisa ninguém.

## Segurança

Não leve o projeto deste guia para a internet trocando `127.0.0.1` por `0.0.0.0`: ele não tem autenticação nem HTTPS. Em produção, só um ponto de entrada preparado recebe o tráfego público, e ninguém alcança a engine nem o banco de fora.

## Atividade guiada

`--scale` cria uma segunda cópia da API, e o cliente encontra as duas pelo mesmo nome. Preveja se o cliente percebe cada evento: a parada de uma cópia e uma atualização das duas. Espere cerca de cinco segundos depois de cada comando que inicia algo:

```bash
docker compose up --detach --no-recreate --scale api=2
docker stop beyond-api-2
docker compose logs client
docker compose up --detach --no-recreate --scale api=2
docker compose up --detach --force-recreate --scale api=2 api
docker compose logs client
```

Depois decida, para cada caso, se o Compose em uma máquina basta e diga a primeira coisa da tabela que falta:

1. Um estoque de uma loja, usado das 9h às 18h. O backup está no mesmo disco.
2. Uma API de pagamentos em vários países, a qualquer hora. Uma parada de um minuto custa dinheiro.
3. Um relatório interno que roda toda noite. Na semana passada, falhou por cinco dias, e ninguém percebeu.

Compare com a [resposta](../answers/README.pt-BR.md#além-de-uma-máquina), que também faz a limpeza.

## Resumo

O Compose em uma máquina é uma boa escolha quando a carga cabe, interrupções curtas são aceitáveis e a restauração foi testada. Um orquestrador resolve a perda de uma máquina e as atualizações sem interrupção, por um preço. HTTPS, segredos, backups, métricas e atualizações são necessários nos dois casos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Diagnosticar um conjunto quebrado](../debugging-a-broken-stack/README.pt-BR.md)
