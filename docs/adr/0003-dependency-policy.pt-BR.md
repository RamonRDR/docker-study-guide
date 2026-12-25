# Imagens, pacotes e versões fixadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Toda imagem de base é fixada por tag e digest SHA-256: a tag informa a versão às pessoas, e o digest fixa o conteúdo. Os validadores e os testes deles usam só a biblioteca padrão do Python. O FastAPI e o driver do PostgreSQL chegam no M06, instalados dentro da imagem a partir de um lock com versões exatas e hashes. Os digests são revisados antes de cada release, e uma atualização é um PR focado. Scanners de segurança são citados, nunca exigidos.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
