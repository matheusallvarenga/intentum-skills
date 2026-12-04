# Revisão dual — Video Downloader 2.2.2 (preparação)

Data: 2026-10-27. Base: `48309e2` (tag `video-downloader-v2.2.1`). Branch de trabalho: `docs/video-downloader-2.2.2`. Worktree separado do clone principal para não misturar com outras unidades em preparação.

## Escopo

Patch documental. `scripts/dl` byte-idêntico à 2.2.1. Sem Whisper, sem caminhos privados, sem ZIP nesta fase.

## O que entra

Protocolo live-vs-VOD, `df` no volume de destino, leftover `.part`, resume sem format id cravado. Cenários novos em `tests/scenarios.json`. Diagrama Mermaid com o nó «URL ainda ao vivo».

## Fora

Commit, push, tag, ZIP. Reetiquetar 2.2.0 ou 2.2.1. Promover Codex/Grok. Skill de transcrição.

## Revisão

A preparação começou em 2026-10-27. As dual reviews correram em 2026-10-29.

- Round 1, delta antes dos patches: Claude Code **PASS com CONCERNS**; Codex **CONCERNS**. Ciclo `askVod` no diagrama e nits de contrato. Texto ajustado em seguida.
- Round 2, worktree já corrigido: Claude Code **PASS** (cinco nits baixos ou médio-baixos); Codex **CONCERNS** só porque este ficheiro datava a round 1 em 2026-10-27 e dizia «ambos CONCERNS».
- 2026-10-30: nits da round 2 aplicados neste worktree (indício de live, teto, resume fora das autorizações, cenário por escolha, e este registo). Sem commit.

Autorização explícita de commit e, em seguida, Gage (`aiox-devops`) para *pre-push, push, tag e ZIP.
