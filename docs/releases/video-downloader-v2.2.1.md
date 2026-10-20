# Video Downloader — 2.2.1

Estado: preparação no clone · 19/10/2026. Sem tag, sem ZIP, sem SHA-256. A tag publicada permanece `video-downloader-v2.2.0`.

## Escopo

Fechar no clone a unidade 2.2.1: documentação, evidência estreita de host e varredura `.html` no validador. O protocolo de pergunta e o `scripts/dl` são os da 2.2.0. Não há force push. Não se reetiqueta a 2.2.0.

Publicação (commit, tag `video-downloader-v2.2.1`, ZIP e SHA-256) espera autorização posterior via @aiox-devops (Gage). SHA-256 e nome do ZIP ficam TBD até essa geração.

O conteúdo, quando publicado, fica público e pode ser copiado por terceiros; retirar a release depois não recolhe cópias já baixadas.

## Conteúdo da versão

Patch documental sobre a 2.2.0.

- Guia visual `docs/guia.html` e hero `docs/mesa.jpg`. No GitHub o HTML aparece como fonte, não como página renderizada.
- `dl-export` permanece comando local (`~/.local/bin`) e não entra no ZIP.
- `NOTICE` declara que `docs/mesa.jpg` foi gerada com Grok Imagine e fica fora da concessão Apache-2.0 do texto original desta pasta.
- Validador do catálogo: `TEXT_SUFFIXES` inclui `.html`.
- Claude Code: `manual-verified` no ensaio de 12/10/2026 (Claude Code 2.1.296, `claude-opus-5-5`, cópia temporária, vídeo `jNQXAC9IVRw` já existente, saída 0, recusa de playlist). Sem cookies, sem live gravada.
- Codex, ChatGPT, Claude, Grok, Grok Bot e Hermes permanecem `not-tested`.
- Licença Apache-2.0; titular Matheus Allvarenga (pessoa). INTENTUM é marca e não é endosso.
- DRM continua fora. Os motores externos não entram no pacote.

## Evidências e limites

A auditoria de 30/09/2026 foi do comando local, antes deste protocolo. O ensaio de 12/10/2026 não é verificação automática nem E2E de agente.

yt-dlp, gallery-dl, streamlink, ffmpeg e Deno continuam dependências externas, cada uma com a licença dela.

## Verificação quando houver autorização de publicação

1. `python3 -m unittest discover -s tests` e `python3 scripts/validate.py` no clone. Falha só em `.remember/` gitignorado não bloqueia o CI.
2. Conferir o job `validate` do workflow «Validate catalog» no commit autorizado.
3. Gage cria a tag e a release nesse commit, anexando o ZIP e o checksum gerados fora do Git. Preencher SHA-256 nestas notas nessa hora.
4. Não registrar a release como ensaio E2E. Não reetiquetar `video-downloader-v2.2.0`.
