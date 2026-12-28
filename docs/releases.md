# Preparar e publicar versões

1. Identifique a unidade e leia o changelog.
2. Atualize VERSION, metadata.version (quando aplicável), catálogo e documentação.
3. Rode `python3 scripts/validate.py`, `python3 scripts/validate.py --publication` e os testes comportamentais apropriados em ambiente isolado.
4. Revise dados privados, licença e proveniência de material de terceiros.
5. Confira os diagramas e o mecanismo de instalação a partir do checkout.
6. Abra PR ou prepare commit conforme o fluxo autorizado. Nenhuma tag deve sugerir teste E2E que não ocorreu.
7. Após publicação autorizada, verifique CI, links, renderização, download e instalação a partir do GitHub.
8. Registre limitações e instruções de atualização/rollback.

Sugestão de tag por unidade: `limpeza-armazenamento-mac-v1.1.5`. É convenção proposta, não tag criada. Apache-2.0 foi aprovada; push e release ainda exigem autorização separada.

## Newsletter Archiving

[Newsletter Archiving 1.3.0](releases/newsletter-archiving-v1.3.0.md) · 28/12/2026 · [ZIP e SHA-256](https://github.com/matheusallvarenga/intentum-skills/releases/tag/newsletter-archiving-v1.3.0).

A versão 1.2.1 adiciona o [diagnóstico por cliente](../skills/newsletter-archiving/docs/diagnostico.md) à unidade. Consulte as [notas de preparação da versão 1.2.0](releases/newsletter-archiving-v1.2.0.md). A inclusão no catálogo e a criação de uma release são etapas independentes.

## Release desta unidade

Tag `video-downloader-v2.2.0`: release publicada do Video Downloader 2.2.0. Notas em [video-downloader-v2.2.0](releases/video-downloader-v2.2.0.md).

Tag `video-downloader-v2.2.1`: release publicada do Video Downloader 2.2.1. Notas em [video-downloader-v2.2.1](releases/video-downloader-v2.2.1.md). Claude Code: `manual-verified` (ensaio estreito de 12/10/2026). Os outros hosts desta unidade continuam `not-tested`. Os motores externos não entram no ZIP.

Tag `video-downloader-v2.2.2`: release publicada do Video Downloader 2.2.2. Notas em [video-downloader-v2.2.2](releases/video-downloader-v2.2.2.md). O `scripts/dl` é o da 2.2.0. Não reetiqueta 2.2.0 nem 2.2.1.

## Validação local do bootstrap

`python3 scripts/validate.py` passou. Cinco cenários negativos em cópias temporárias foram recusados: slug duplicado, caminho fora do escopo, versão divergente, ausência de evidência de compatibilidade e link local quebrado. A execução do workflow no GitHub ainda depende do primeiro push; não foi declarada como aprovada.


## Preparação de Arquivamento de aulas

A unidade 1.0.1 está preparada localmente; [escopo e condições](releases/arquivamento-de-aulas-v1.0.1.md). Não há tag, asset ou release desta unidade criada por essa preparação. Licença, validação e parecer não substituem a decisão de publicação do mantenedor.
