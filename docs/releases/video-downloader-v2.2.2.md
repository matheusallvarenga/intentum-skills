# Video Downloader — 2.2.2

Estado: preparação local · 27/10/2026. Sem tag, ZIP ou push até autorização de publicação. Não reetiqueta `video-downloader-v2.2.0` nem `video-downloader-v2.2.1`.

## Escopo

Atualizar na branch main o pacote `skills/video-downloader` para 2.2.2 (só texto de protocolo e guias). O `scripts/dl` permanece o da 2.2.0. Depois da autorização: commit, Gage (`aiox-devops`) *pre-push/*push, tag anotada `video-downloader-v2.2.2` no commit da publicação, release com ZIP da pasta e SHA-256. Sem force push. O ZIP não entra no Git.

## Conteúdo da versão

- URL ainda ao vivo, modo vídeo ou teto: perguntar esperar o VOD (recomendado), gravar agora ou desde o início. «Melhor qualidade» e o teto não gravam live. Sem indício na mensagem, o agente trata como VOD.
- Espaço livre: volume da pasta de destino, não só o disco de sistema.
- Leftover `.part` ou faixa solta só some com «sim».
- Resume: não cravar o format id da tentativa anterior; 403 em casa continua `-4` antes de cookies.
- Whisper, diarização e pacote para IA ficam fora desta unidade e do ZIP.
- `dl-export` continua só na máquina, fora do ZIP.
- Claude Code: `manual-verified` no ensaio de 12/10/2026. O ramo esperar-VOD não entrou nesse ensaio.
- Codex, ChatGPT, Claude, Grok, Grok Bot e Hermes permanecem `not-tested`.
- Licença Apache-2.0; titular Matheus Allvarenga (pessoa). INTENTUM é marca e não é endosso.
- DRM continua fora. Os motores externos não entram no pacote.
- ZIP (após publicação): `video-downloader-v2.2.2.zip`.
- SHA-256: TBD.
- [Instalação](../../skills/video-downloader/docs/instalacao.md), [revisão](../../skills/video-downloader/docs/revisao.md), [guia](../../skills/video-downloader/docs/guia.html) e [segurança](../../skills/video-downloader/docs/seguranca.md).

## Evidências e limites

A auditoria de 30/09/2026 foi do comando local, antes deste protocolo. O ensaio de 12/10/2026 não é verificação automática nem E2E de agente. A 2.2.2 não declara gravação de live de ponta a ponta no pacote do catálogo.

## Verificação após o envio

1. Conferir o SHA do commit remoto e o job `validate` do workflow «Validate catalog».
2. Criar a tag e a release nesse commit, anexando o ZIP e o checksum gerados fora do Git.
3. Baixar o asset, conferir o SHA-256 e a presença de `scripts/dl` e `docs/guia.html`.
4. Não registrar a release como ensaio E2E. Não reetiquetar 2.2.0 nem 2.2.1.
