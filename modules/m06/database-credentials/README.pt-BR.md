# Credenciais do banco

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Entregar uma senha local como arquivo e mantê-la fora da imagem, dos logs e do Git

## Pré-requisitos

[Migrações e dados iniciais](../migrations-and-seed-data/README.pt-BR.md), com o Stockyard 0.2.0 rodando e o terminal na pasta principal do repositório, em uma cópia feita com `git clone`.

## Conceitos

Na segunda aula, a senha estava em uma variável, e `docker inspect` mostra as variáveis a quem pode usar a engine. O Compose tem um caminho melhor para o trabalho local, um segredo em arquivo. Ele tem três partes:

- `secrets` no fim do arquivo diz onde o arquivo está na sua máquina: `./secrets/db_password.txt`.
- `secrets` dentro de um serviço entrega o arquivo a ele, em `/run/secrets/db_password`. Um serviço sem essa linha não o recebe.
- Uma variável dá só o caminho. A imagem do PostgreSQL lê `POSTGRES_PASSWORD_FILE`, e o Stockyard lê `DB_PASSWORD_FILE`.

O Compose [monta o arquivo](https://docs.docker.com/compose/how-tos/use-secrets/); ele não o criptografa. Isso mantém a senha fora da imagem, das variáveis, dos logs e do Git, e não longe de quem controla a sua máquina.

`start.py`, que você usou para criar o arquivo, gera uma senha longa e aleatória uma vez e nunca muda uma que já existe.

## Exemplos

Procure a senha nos lugares onde ela não deve estar: as variáveis do container, a imagem e o Git. O último comando pergunta quem recebe o arquivo:

```bash
cd stockyard-postgresql
docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" stockyard-postgresql-db-1
docker run --rm --cap-drop ALL stockyard-api:0.2.0 ls /srv /run
git check-ignore --verbose secrets/db_password.txt
docker compose exec api ls /run/secrets
```

## Resultados esperados

Das variáveis, só as deste projeto:

```text
POSTGRES_DB=stockyard
POSTGRES_PASSWORD_FILE=/run/secrets/db_password
POSTGRES_USER=stockyard
```

O caminho aparece, e a senha não. A imagem não tem a pasta `secrets`. O Git mostra a regra que ignora o arquivo, e só o serviço em execução o tem:

```text
/run:
lock

/srv:
app
migrations
requirements.txt
stockyard-postgresql/.gitignore:2:/secrets/	secrets/db_password.txt
db_password
```

## Erros comuns

Definir `POSTGRES_PASSWORD` e `POSTGRES_PASSWORD_FILE` juntas: a imagem se recusa a iniciar. "bind source path does not exist" com o caminho do segredo: o arquivo não foi criado. "Permission denied" ao ler o segredo no Linux: o arquivo mantém o dono e as permissões da sua máquina, e os containers rodam como outros usuários.

## Segurança

Se uma senha real entrou em um commit, remover o arquivo não basta, porque o histórico a guarda: troque a senha. Em uma máquina compartilhada, outros usuários podem ler este arquivo; ele protege um banco local e fictício. Em produção, use o gerenciador de segredos da plataforma.

## Atividade guiada

Troque a senha só no arquivo. Preveja três coisas: a API ainda responde, o banco continua saudável, e o log mostra a senha?

```bash
python -c "open('secrets/db_password.txt', 'w').write('another-fake-password')"
curl http://127.0.0.1:8080/items
docker compose ps db
docker compose logs --tail 2 db
```

Explique o resultado e troque a senha também dentro do banco. Depois corrija `practice/m06/database-credentials/start/compose.yaml`:

```bash
docker compose exec db psql --username stockyard --command "ALTER ROLE stockyard PASSWORD 'another-fake-password'"
curl http://127.0.0.1:8080/items
cd ..
python practice/check.py m06/database-credentials
```

```text
Checking practice/m06/database-credentials/start/compose.yaml
problem: db: no secret db_password
problem: api: no secret db_password
problem: db: remove the variable POSTGRES_PASSWORD
problem: api: remove the variable DB_PASSWORD
Result: 4 problem(s).
```

Execute o verificador de novo com `--run`. Deixe o Stockyard rodando e compare com a [resposta](../answers/README.pt-BR.md#credenciais-do-banco).

## Resumo

Entregue a senha como arquivo, só aos serviços que precisam dela, e mantenha o arquivo fora do Git e da imagem. O arquivo e o banco têm cada um a sua cópia: para trocar a senha, troque nos dois.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Migrações e dados iniciais](../migrations-and-seed-data/README.pt-BR.md) · [Próxima: Testar com um banco real](../testing-with-containers/README.pt-BR.md)
