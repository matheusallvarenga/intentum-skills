# Video Downloader — 2.2.1

Estado: publicação autorizada desta unidade · 20/10/2026. Tag `video-downloader-v2.2.1`.

## Escopo

Publicar na branch main o pacote `skills/video-downloader` 2.2.1, criar a tag anotada `video-downloader-v2.2.1` no commit desta publicação e uma release com o ZIP da pasta e seu SHA-256. Não há force push. Não se reetiqueta a 2.2.0. O ZIP não entra no Git.

O conteúdo fica público e pode ser copiado por terceiros; retirar a release depois não recolhe cópias já baixadas. O push dispara o workflow «Validate catalog». A tag e a release só seguem com o job `validate` verde.

## Conteúdo da versão

Patch documental sobre a 2.2.0. O protocolo de pergunta e o `scripts/dl` são os da 2.2.0.

- Guia visual `docs/guia.html` e hero `docs/mesa.jpg`. No GitHub o HTML aparece como fonte, não como página renderizada.
- `dl-export` permanece comando local (`~/.local/bin`) e não entra no ZIP.
- `NOTICE` declara que `docs/mesa.jpg` foi gerada com Grok Imagine e fica fora da concessão Apache-2.0 do texto original desta pasta.
- Validador do catálogo: `TEXT_SUFFIXES` inclui `.html`.
- Claude Code: `manual-verified` no ensaio de 12/10/2026 (Claude Code 2.1.296, `claude-opus-5-5`, cópia temporária da tag 2.2.0, vídeo `jNQXAC9IVRw` já existente, saída 0, recusa de playlist). Sem cookies, sem live gravada.
- Codex, ChatGPT, Claude, Grok, Grok Bot e Hermes permanecem `not-tested`.
- Licença Apache-2.0; titular Matheus Allvarenga (pessoa). INTENTUM é marca e não é endosso.
- DRM continua fora. Os motores externos não entram no pacote.
- ZIP: `video-downloader-v2.2.1.zip`.
- SHA-256: `832d8f5f73548ac9d6e831207f658021d66e67ae015addb6d43ec9cd96e792fa`.
- [Instalação](../../skills/video-downloader/docs/instalacao.md), [revisão](../../skills/video-downloader/docs/revisao.md), [guia](../../skills/video-downloader/docs/guia.html) e [segurança](../../skills/video-downloader/docs/seguranca.md).

## Evidências e limites

A auditoria de 30/09/2026 foi do comando local, antes deste protocolo. O ensaio de 12/10/2026 não é verificação automática nem E2E de agente.

yt-dlp, gallery-dl, streamlink, ffmpeg e Deno continuam dependências externas, cada uma com a licença dela. O ZIP traz só a pasta `video-downloader`, com `scripts/dl` executável, sem `.DS_Store`.

## Verificação após o envio

1. Conferir o SHA do commit remoto e o job `validate` do workflow «Validate catalog».
2. Criar a tag e a release nesse commit, anexando o ZIP e o checksum gerados fora do Git.
3. Baixar o asset, conferir o SHA-256 e a presença de `scripts/dl` e `docs/guia.html`.
4. Não registrar a release como ensaio E2E. Não reetiquetar `video-downloader-v2.2.0`.
