# Video Downloader — 2.2.0

Estado: publicação autorizada desta unidade · 11/10/2026. Tag `video-downloader-v2.2.0`.

## Escopo

Publicar na branch main o pacote `skills/video-downloader` 2.2.0, criar a tag anotada `video-downloader-v2.2.0` no commit desta publicação e uma release com o ZIP da pasta e seu SHA-256. Não há force push. O ZIP não entra no Git.

O conteúdo fica público e pode ser copiado por terceiros; retirar a release depois não recolhe cópias já baixadas. O push dispara o workflow «Validate catalog». A tag e a release só seguem com o job `validate` verde.

## Conteúdo da versão

Segunda skill do catálogo. O agente baixa vídeo, áudio, galeria ou live pública com o comando `dl` e pergunta só quando falta o link, o modo ou uma autorização separada. Sem pasta na mensagem, vale `~/Movies/yt-downloaded-videos`.

- Licença Apache-2.0; titular Matheus Allvarenga (pessoa). INTENTUM é marca e não é endosso.
- Pacote autocontido de 13 arquivos. Não vendoriza yt-dlp, gallery-dl, streamlink, ffmpeg nem Deno.
- DRM fica fora: não baixa Netflix, Disney+, Prime Video, Max nem outro fluxo protegido.
- ZIP: `video-downloader-v2.2.0.zip`.
- SHA-256: `999a896b7e9091e2950e4d5e3cb64815b32247c0183b0cb345d26f032487c7f0`.
- [Instalação](../../skills/video-downloader/docs/instalacao.md), [revisão](../../skills/video-downloader/docs/revisao.md) e [segurança](../../skills/video-downloader/docs/seguranca.md).

## Evidências e limites

Os hosts no `catalog.json` permanecem `not-tested`. Nenhum host carregou este pacote. A auditoria de 30/09/2026 foi do comando local, antes deste protocolo e antes desta pasta. Dois revisores independentes concluíram a preparação: Claude Code APROVO; Codex APROVO COM ALTERAÇÕES não bloqueantes. Isso não é teste E2E de agente, nem carga da pasta, nem compatibilidade de host.

yt-dlp, gallery-dl, streamlink, ffmpeg e Deno continuam dependências externas, cada uma com a licença dela. O ZIP traz só a pasta `video-downloader`, com `scripts/dl` executável, sem `.DS_Store`.

## Verificação após o envio

1. Conferir o SHA do commit remoto e o job `validate` do workflow «Validate catalog».
2. Criar a tag e a release nesse commit, anexando o ZIP e o checksum gerados fora do Git.
3. Baixar o asset, conferir o SHA-256 e a presença de `scripts/dl`.
4. Não registrar a release como ensaio E2E. Hosts continuam `not-tested`.
