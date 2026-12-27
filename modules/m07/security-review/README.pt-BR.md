# Revisão de segurança de containers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar uma imagem e um arquivo Compose por risco e ordenar as correções

## Pré-requisitos

[Atualizar imagens fixadas](../updating-images/README.pt-BR.md), e o terminal na pasta principal do repositório.

## Conceitos

Uma revisão que lista vinte defeitos sem ordem não ajuda: quem escreveu conserta primeiro os fáceis. Ordene-os por risco, com duas perguntas. **Quem consegue alcançar?** Qualquer pessoa na rede, uma pessoa do time, ou só quem já entrou no container. **O que essa pessoa ganha?** A máquina, dados privados, um serviço, ou nada por si só.

| Prioridade | Exemplos |
|---|---|
| 1. Entrega a máquina | Socket da engine em um container, modo privilegiado, engine em uma porta de rede |
| 2. Expõe dados agora | Porta aberta para a rede, segredo na imagem ou em uma variável |
| 3. Piora outra falha | Root, capacidades, arquivos que aceitam gravação |
| 4. Cria risco com o tempo | Falta de digest, falta de plano de atualização |

Depois, procure correntes. Dois defeitos pequenos juntos podem ser piores do que um grande, e quebrar um elo pode parar o ataque inteiro.

## Exemplos

`practice/m07/security-review/start` tem um pequeno serviço com notas sobre fornecedores. Não inicie o arquivo Compose dele: ele abriria a porta para a sua rede. Colete as evidências sem porta publicada:

```bash
docker build --tag notes-review:1 practice/m07/security-review/start
docker run --rm --cap-drop ALL notes-review:1 id
docker run --rm --cap-drop ALL notes-review:1 ls
docker run --rm --cap-drop ALL notes-review:1 grep ADMIN_TOKEN compose.yaml
```

## Resultados esperados

```text
uid=0(root) gid=0(root) groups=0(root)
Dockerfile
compose.yaml
service.py
      ADMIN_TOKEN: not-a-real-token-notes-7
```

O serviço roda como root, e o token está dentro da imagem: alguém o digitou no `compose.yaml`, e `COPY . .` levou esse arquivo junto. Nenhum dos dois arquivos parece tão ruim sozinho. Juntos, quem recebe a imagem recebe o token.

## Erros comuns

Ordenar pela facilidade do conserto ou pela ordem das linhas no arquivo. Tratar a lista de um verificador como a revisão inteira: ele conhece regras, não os seus dados. Escrever "inseguro" sem dizer quem pode fazer o quê. Tirar um token vazado do arquivo e continuar a usá-lo: ele já é conhecido.

## Segurança

Revise só projetos seus ou que pediram para você revisar, e colete evidências com dados fictícios. Quando encontrar um segredo real, não o cole na revisão: diga onde ele está e avise a pessoa responsável para trocá-lo.

## Atividade guiada

Leia os três arquivos da pasta: `compose.yaml`, `Dockerfile` e `service.py`. Sem o verificador, escreva cada achado com quem consegue alcançá-lo, o que essa pessoa ganha e o conserto. São oito. Procure uma corrente que entrega o token a uma pessoa na mesma rede. Depois veja o que o verificador encontra:

```bash
python practice/check.py m07/security-review
```

```text
Checking practice/m07/security-review/start/compose.yaml
problem: api: port published beyond this machine
problem: api: writable root filesystem
problem: api: privilege escalation allowed
problem: api: no secret admin_token
problem: api: remove the variable ADMIN_TOKEN
Result: 5 problem(s).
```

Antes de consertar qualquer coisa, teste a corrente sem porta publicada. O que ela imprime, e por quê?

```bash
docker run --detach --name notes-debug --cap-drop ALL --env ADMIN_TOKEN=not-a-real-token-notes-7 notes-review:1
docker exec notes-debug python -c "import urllib.request as u; print('not-a-real-token' in u.urlopen('http://127.0.0.1:8080/debug').read().decode())"
docker rm --force notes-debug
docker image rm notes-review:1
```

O verificador lê só o arquivo Compose. Ponha os seus achados em ordem e conserte os três arquivos. `service.py` já aceita `ADMIN_TOKEN_FILE`; ponha um novo token fictício em `admin_token.txt`, ao lado do `compose.yaml`, e entregue-o ao serviço como segredo do Compose. Com `--run`, o verificador também testa o usuário, os arquivos da imagem e um endereço do serviço. Compare com a [resposta](../answers/README.pt-BR.md#revisão-de-segurança-de-containers).

## Resumo

Ordene os achados por quem consegue alcançá-los e pelo que essa pessoa ganha, e procure correntes entre arquivos. Feche o que está exposto agora, troque o que vazou e depois reduza o que uma falha futura poderia fazer. Um verificador ajuda, e o julgamento é seu.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Atualizar imagens fixadas](../updating-images/README.pt-BR.md)
