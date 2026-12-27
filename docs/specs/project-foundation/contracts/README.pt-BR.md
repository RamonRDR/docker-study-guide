# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versão 0.1.0. Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias, com 100 registros no total. O número de registros de cada categoria é `targetEntries` no manifesto. Cada categoria é um arquivo em `reference`, e cada registro tem um título único e estes campos, nesta ordem: o que faz, sintaxe, exemplo, observação e links para a aula e para a documentação oficial. O código é o mesmo nos três idiomas. [`tests/test_reference.py`](../../../../tests/test_reference.py) prova este contrato.

## Stockyard

O [Stockyard](../../../../stockyard/app/server.py) 0.1.0 escuta na porta 8080 e oferece `GET /health`, `GET /items` e `POST /items`. Um `POST` com o mesmo `sku` substitui a quantidade. Itens inválidos devolvem 422, caminhos desconhecidos, 404, e corpos acima de 4096 bytes, 413. `STOCKYARD_HOST`, `STOCKYARD_PORT` e `STOCKYARD_DB` configuram o processo. No Compose, `STOCKYARD_PORT` escolhe só a porta na máquina local.

O [Stockyard](../../../../stockyard-postgresql/app/main.py) 0.2.0 oferece as mesmas três rotas com FastAPI e PostgreSQL, e é um projeto próprio em `stockyard-postgresql`. Um item inválido devolve 422, e 503 significa que o banco não responde. `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` e `DB_PASSWORD_FILE` configuram a conexão. O serviço `migrate` aplica cada arquivo de `migrations` uma vez, e `python stockyard-postgresql/start.py` inicia tudo. Os próximos sprints ampliam este contrato por versão.

## Prática

Cada exercício é uma pasta `practice/mNN/slug-da-aula` com `start`, `answer` e `exercise.json`: o tipo de arquivo (`dockerfile`, `compose` ou `lines`, para arquivos como `.dockerignore`), os problemas esperados no início e os defeitos plantados, cada um com os problemas exatos que deve causar. [`practice/check.py`](../../../../practice/check.py) confere o arquivo do aluno, e [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) prova o verificador no CI. Campos opcionais dizem quais linhas são obrigatórias, proibidas ou ordenadas, se o build usa a pasta do exercício e qual saída, `tmpfs` ou variáveis são esperados. Para o Compose, outros campos descrevem vários serviços: `services`, `volumes`, `published`, `mounts`, `networks`, `internal`, `depends`, `healthchecks`, `secrets` e `noVariables`. `files` lista os arquivos a combinar, `password` cria a senha local, e `probes` são comandos executados dentro de um serviço, com a saída exata. `settings` compara qualquer configuração de um serviço, como `restart` ou `logging.options.max-size`. Em um Dockerfile com várias etapas, `anywhere` diz o que é obrigatório, proibido ou ordenado no arquivo inteiro, e `buildSecret` entrega um segredo ao build e confere que ele não está no histórico da imagem. `also` confere um segundo arquivo, como `.dockerignore`, `config` compara qualquer chave do projeto resolvido, `variants` descreve outros ambientes dos mesmos arquivos, e `steps` são comandos do Compose executados em ordem, como um backup e uma restauração. Um defeito pode indicar outro `file`. Com `--answer`, o verificador lê a resposta publicada.

## Projetos e avaliações

Cada projeto é uma pasta de `projects` com o enunciado, a `solution` e um exercício em `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) confere as seções e se o código da página é igual aos arquivos.

Os arquivos de [`assessments`](../../../../assessments/quizzes.json) são a fonte de `quizzes`, `challenges` e `interviews`. Ninguém edita essas páginas à mão: `python -m scripts.assessments --write` as cria, o CI recusa uma página diferente, e `--run` prova os quizzes que têm uma conferência. Cada registro tem um ID que não muda, uma senioridade, uma dificuldade e pelo menos uma aula.

## Learning Hub

Um site usa um único commit aprovado, com um lock que ele mesmo guarda. O [contrato](../../../../integration/contract.json) lista os arquivos de dados e os caminhos congelados, a [página de entrega](../../../learning-hub/handoff.pt-BR.md) tem as regras, e o [consumidor de referência](../../../../scripts/consumer.py) as aplica. O CI confere que ele recusa cada caso inválido.
