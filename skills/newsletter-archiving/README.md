# Newsletter Archiving

Guarde uma edição no Obsidian com PDF e os recursos que escolher. O agente conduz a captura e a revisão. O verificador local lê o acervo e apresenta o resultado em JSON. Só o coletor de legendas precisa acessar o YouTube.

## Primeiro uso

Abra esta pasta no cliente ou copie a unidade completa para uma pasta de habilidades compatível. Confirme os caminhos absolutos do cofre e do volume. O pacote requer `--vault` e `--archive-root` em cada conferência. Nenhum destino pessoal vem configurado.

> Use $newsletter-archiving para preparar esta edição. Mostre a data, a nota, o PDF e os materiais numerados. Identifique os vídeos e sugira transcrições. Aguarde minha aprovação antes de salvar.

Forneça a edição ou a URL pública. Confira a publicação, o autor, a data editorial e os destinos. Escolha os itens e autorize o lote. Se o disco estiver desconectado, peça a retomada com a mesma seleção e o recibo anterior.

| Escolha | O que guardar |
|---|---|
| Sem materiais | Nota em `persons/<autor>/<publicacao>/` e PDF de mesmo nome na pasta do autor no volume |
| Com materiais | PDF e recursos em uma pasta da edição no volume |
| Vídeo como referência | Link editorial na nota |
| Transcrição aprovada | Nota em `persons/<autor>/transcricoes/` ou pasta existente, vínculos nas duas direções e legenda original em `materiais/` |

A data do vídeo pode diferir da data da edição. O corpo editorial permanece integral. As imagens ficam vinculadas e entram na cópia local somente quando selecionadas. Toda síntese de IA recebe atribuição. A reflexão pessoal depende de texto fornecido ou aprovado pelo titular.

## Preparação e testes

Comece pelo [diagnóstico de acesso por cliente](docs/diagnostico.md). Registre a origem e compare os hashes apenas entre cópias do mesmo perfil e versão.

Use Python 3.10 ou posterior com PyYAML e Poppler (`pdfinfo`, `pdftotext` e `pdfimages`). Para a coleta opcional, use uma instalação de `yt-dlp` com suporte a WebVTT. Confira o modelo e as tags do perfil InfinityOS antes de escrever em outro cofre. Nenhum comando abaixo instala dependências.

Na raiz desta unidade, execute a suíte sintética e consulte a ajuda.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/verify_archive.py --help
```

A suíte usa arquivos temporários fictícios e simula o coletor. A revisão visual do PDF, a origem da legenda e a cobertura do áudio exigem conferência separada.

## Como reconhecer a conclusão

O estado `parcial` indica falhas ou escolhas em aberto. Em `revisao`, confira o artigo, o PDF renderizado, os arquivos selecionados e os links. Só então repita a seleção com `--confirm` e o recibo conferido. O estado `completo` descreve o conjunto técnico. Mantenha o estado editorial da nota até uma decisão do titular.

## Guias

- [Captura e destinos](references/archiving.md)
- [YAML, tags e autoria](references/infinityos.md)
- [Vídeos e transcrições](references/videos.md)
- [Conferência, códigos e retomada](references/review.md)
- [Compatibilidade e limites dos testes](docs/compatibilidade.md)
- [Histórico de versões](CHANGELOG.md)
