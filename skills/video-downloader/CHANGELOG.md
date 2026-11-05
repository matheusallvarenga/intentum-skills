# Changelog

## 2.2.2 — 2026-11-05 — publicação autorizada

Patch documental sobre a 2.2.1. O `scripts/dl` não muda.

- URL ainda ao vivo e modo vídeo: perguntar esperar o VOD (recomendado), gravar agora ou desde o início. «Melhor qualidade» não grava live.
- Espaço: `df` no volume da pasta de destino, não só no disco de sistema.
- Leftover `.part` ou faixa solta só some com «sim».
- Resume: não cravar o format id da tentativa anterior; 403 em casa continua `-4` antes de cookies. A regra de resume fica fora da lista de autorizações.
- Sem indício na mensagem de que o URL ainda está ao vivo, o agente trata como VOD. O teto de qualidade segue a mesma pergunta de esperar o VOD quando há indício.
- Whisper, diarização e pacote para IA continuam fora desta unidade.

Tag `video-downloader-v2.2.2`. O ZIP e o SHA-256 ficam na release do GitHub, fora do Git. Não reetiqueta 2.2.0 nem 2.2.1.

## 2.2.1 — 2026-10-20 — publicação autorizada

Patch documental. O protocolo de pergunta e o `scripts/dl` são os da 2.2.0.

- Guia visual em `docs/guia.html`, com `docs/mesa.jpg`. No GitHub o HTML aparece como fonte, não como página renderizada.
- `dl-export` continua só nesta máquina (`~/.local/bin`) e não entra no ZIP.
- Claude Code passou a `manual-verified` no ensaio estreito de 12/10/2026, descrito em `docs/revisao.md`. Os outros hosts permanecem `not-tested`.
- Tag `video-downloader-v2.2.1`. O ZIP e o SHA-256 ficam na release do GitHub, fora do Git.

## 2.2.0 — 2026-10-11 — publicação autorizada

Primeira entrada desta unidade no catálogo. O protocolo de pergunta faz parte do contrato: investigar a mensagem, perguntar uma decisão em aberto por vez, e separar cookies, playlist, live e pasta diferente da padrão.

Sem pasta na mensagem, vale a padrão, sem pergunta. A pergunta de modo é a única com cinco opções. Teto de qualidade usa `bv*[height<=ALTURA]+ba/b`, e o merge MKV continua. Recusa ou silêncio numa autorização separada não executa `dl`.

O comando `dl` desta pasta é o roteador já auditado na instalação local em 2026-09-30. Esta entrada não republica os rascunhos 1.0.0 e 2.0.0. Eles descreviam outro destino, DRM e um yt-dlp antigo.

Nenhum host carregou este pacote. Esta entrada é a publicação autorizada da tag `video-downloader-v2.2.0`. Os hosts permanecem `not-tested`.
