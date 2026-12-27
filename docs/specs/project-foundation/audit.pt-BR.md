# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Conferido localmente em 24/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- O validador da fundação, o validador do currículo e os testes unitários passam, só com a biblioteca padrão.
- O Stockyard 0.1.0 passa nos testes, no contrato do Compose e nas oito verificações do smoke de containers.
- O smoke acusa um servidor que ignora o sinal de parada.

Repositório conferido por leitura em 25/12/2026: público, MIT, `main` em `fd0cb6c`, só squash, exclusão automática de branches mescladas, secret scanning e push protection ligados. O ruleset `main protection` (30489643) está ativo.

Este registro não verifica: Windows, os checks obrigatórios e o Codex Review. A evidência deles fica no PR.

## Sprint 2

Sprint 1 encerrada em 25/12/2026: PR 1 com squash em `3f6b46f`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 25/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- Os comandos do M00 foram executados, e as saídas mostradas vêm deles. As chamadas à API em PowerShell foram executadas com o PowerShell 7 no Linux.
- O verificador aceita as duas respostas, recusa os dois inícios e os nove defeitos plantados, e não deixa container, rede, volume ou imagem próprios.

Não verificado: Docker Desktop, WSL, macOS e Windows PowerShell 5.1.

## Sprint 3

Sprint 2 encerrada em 25/12/2026: PR 2 com squash em `af86b89`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- Os comandos do M01, M02 e M03 foram executados, e as saídas mostradas vêm deles. O PowerShell 7 analisou todos os comandos sem erro, mas não os executou.
- O verificador aceita as 14 respostas novas e recusa os 14 inícios e os 58 defeitos plantados.
- Os dois comandos que instalam do PyPI foram executados com a rede e o certificado da máquina de teste acrescentados à imagem. A forma normal roda no CI.
- `docker cp --archive` foi testado com cópias dos usuários 0 e 1000 da máquina. Nos dois casos, o arquivo no container ficou com o usuário do container, o que difere da documentação. A aula avisa.

Não verificado: Docker Desktop, WSL, macOS e Windows PowerShell 5.1. As observações sobre eles nas aulas vêm da documentação.

## Sprint 4

Sprint 3 encerrada em 27/12/2026: PR 3 com squash em `2b5c6c3`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- Os comandos do M04, M05 e M06 foram executados no projeto integrado, e as saídas mostradas vêm de execuções como essas. Os passos em que o aluno edita um arquivo, usa dois terminais ou aperta Ctrl+C foram feitos por um script.
- O verificador aceita as 11 respostas novas e recusa os 11 inícios e os 39 defeitos plantados.
- O smoke do Stockyard 0.2.0 cobre o início com um comando, um segundo início, os dados, os usuários, a senha, as portas publicadas, a resposta sem o banco e os testes de integração.
- Os builds que instalam do PyPI usaram uma imagem base com o certificado da máquina de teste. A forma normal roda no CI.
- Uma porta publicada por um container que está só em uma rede interna não é publicada, e a engine não avisa. Isso foi observado, não encontrado na documentação, e uma atividade do M04 depende disso.

Não verificado: Docker Desktop, WSL, macOS, IPv6 e Windows PowerShell 5.1. As observações sobre eles nas aulas vêm da documentação.

## Sprint 5

Sprint 4 encerrada em 27/12/2026: PR 4 com squash em `b460257`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- Os comandos do M07 e do M08 foram executados no projeto integrado, e as saídas mostradas vêm de execuções como essas. Um script fez os passos em que o aluno edita um arquivo ou responde a uma pergunta.
- O verificador aceita as nove respostas novas e recusa os nove inícios e os 30 defeitos plantados.
- O PowerShell 7 leu os comandos das aulas e da referência sem erro de sintaxe. Isso não os executa.
- `prune` aparece só com um filtro por label, e nunca como um comando para executar sem ele.
- Os tokens em `practice/m07` são fictícios e estão no Git de propósito, porque os exercícios são sobre encontrá-los.
- O código de saída 0 junto com `OOMKilled` como `true`, no M08, foi observado nesta máquina, e a aula diz isso.

Não verificado: Docker Desktop, WSL, macOS, modo rootless, namespaces de usuário, máquinas com swap e Windows PowerShell 5.1. As observações sobre eles vêm da documentação.

## Sprint 6

Sprint 5 encerrada em 27/12/2026: PR 5 com squash em `82d497e`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux, com Docker Engine 29.10.2 e Compose 5.8.1:

- O verificador aceita as 20 respostas novas e recusa os 20 inícios e os 110 defeitos plantados: 60 dos projetos e 50 dos desafios.
- As respostas de 11 quizzes foram provadas com containers de verdade, e o CI repete isso. Os outros quizzes foram revisados por leitura.
- As saídas mostradas nos projetos vêm de execuções dos inícios e das soluções. Os casos das entrevistas são fictícios, e as saídas deles foram adaptadas.
- O PowerShell 7 leu os comandos dos projetos sem erro de sintaxe, menos um que usa `<`. A página dá outra forma para o PowerShell e diz que ela não foi executada.
- O Docker acrescentou `start_interval` no Engine 25, segundo as notas de versão.
- O início de `security-and-operation-review` é só para leitura, e a página diz isso.

Não verificado: os projetos feitos do início ao fim por outra pessoa, Docker Desktop, WSL, macOS e Windows PowerShell 5.1. As respostas-modelo das entrevistas são exemplos, e nenhuma pessoa externa as revisou.

## Sprint 7

Sprint 6 encerrada em 27/12/2026: PR 6 com squash em `9c6511b`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux:

- Lidos por inteiro, em português: as aulas e respostas do M00 ao M08 e a referência. Lidos por inteiro, em inglês: os quizzes, os desafios, as perguntas, as entrevistas simuladas e os projetos. Lidos por amostra: cinco aulas em espanhol, cinco aulas em inglês, e avaliações e dois projetos nos outros idiomas.
- Uma comparação das 142 páginas de conteúdo encontrou o mesmo código, os mesmos títulos, listas, tabelas e links nos três idiomas.
- Corrigido: `docker stop --time` agora é `--timeout`, o nome que a ajuda do Docker 29.10.2 mostra, e as páginas em português usam uma só palavra, "etapa", para uma parte do build.
- Os 54 links para outros guias de estudo responderam com 200.
- O consumidor de referência aceita os arquivos congelados desta versão e recusa cada caso inválido dos testes. Ele lê o conteúdo e nunca o executa.

O que as verificações não provam: que um site mostra o conteúdo corretamente, porque nenhum site o usa ainda, nem que as páginas em espanhol que não foram lidas estão sem erros. Não verificado: uma pessoa que siga o guia do início ao fim, Docker Desktop, WSL, macOS e Windows PowerShell 5.1.

## Sprint 8

Sprint 7 encerrada em 27/12/2026: PR 7 com squash em `4449b89`, com os quatro checks obrigatórios aprovados na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O mantenedor escolheu o símbolo C, camadas empilhadas, e o azul `#2F6BFF` em uma prancha com quatro símbolos e três cores. A cor candidata `#2496ED` ficou de fora: é próxima da marca Docker e tem contraste de só 2,88:1 com o fundo claro.
- O azul tem contraste de 4,21:1 com o fundo azul-marinho e de 4,11:1 com o claro, então serve para formas, não para texto pequeno. Em 24 pixels, o livro e o símbolo de código perdem detalhe.
- Os 27 badges compartilhados são iguais, byte a byte, aos do Learning Hub no commit registrado na proveniência.
- O README foi visto em uma simulação do GitHub, em larguras de computador e celular, claro e escuro. Os badges técnicos eram aproximações, porque o site deles não estava acessível dali.
- Os números dos badges técnicos vêm dos logs da execução na `main` que o README indica: 95 testes do repositório, 56 exercícios e 17 conferências de containers, 8 com SQLite e 9 com PostgreSQL.
- Os badges do Docker mostram as versões da conferência local. A execução na `main` usou Docker Engine 29.4.2 e Compose 5.1.3, e o README diz isso.

Este registro não verifica: o README no próprio GitHub, como cada site mostra a imagem de prévia, que o mantenedor envia nas configurações do GitHub, e o Windows e o Codex Review, que pertencem ao PR.

## Sprint 9

O Sprint 8 fechou em 27/12/2026: o mantenedor aprovou a arte e o README, e o PR 8 teve squash em `9d0542c`, com as quatro verificações obrigatórias verdes na `main`.

Conferido em 27/12/2026:

- O README agora usa os números dessa execução na `main`: 106 testes do repositório, 56 exercícios e 17 verificações de containers.
- Os números das notas da versão são comparados com o currículo e as avaliações, e um teste prova que um número errado é encontrado.
- A descrição, o site, a licença MIT e os 20 tópicos do repositório correspondem ao conteúdo e não precisam mudar.
- Este sprint muda só a apresentação, as notas, os registros e as verificações deles. Os caminhos congelados são iguais aos de `9d0542c`.

Este registro faz parte da versão, então foi escrito antes da tag. A tag, a release e a imagem de prévia são conferidas depois da publicação, fora deste arquivo.
