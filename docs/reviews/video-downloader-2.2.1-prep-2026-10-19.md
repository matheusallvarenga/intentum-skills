# Revisão dual — Video Downloader 2.2.1 (preparação no clone)

Data: 2026-10-19. HEAD de comparação: `618233b` (tag `video-downloader-v2.2.0`). Sem commit, sem push, sem tag.

## Vereditos

| Revisor | Veredito | Bloqueantes | Pode publicar agora |
|---|---|---|---|
| Claude Code 2.1.304 | APROVO COM ALTERAÇÕES | nenhum | não |
| Codex gpt-6-astra (0.154.0) | APROVO | nenhum | não |

Testes no clone: `python3 -m unittest discover -s tests` → 27 OK. `python3 scripts/validate.py` → FAIL só em `.remember/` gitignorado.

## Nits aplicados depois da revisão

- `catalog.json`: evidência do Claude Code cita a pasta da tag 2.2.0 e que o protocolo da 2.2.1 é o mesmo.
- `catalog.json`: evidência do Codex não mistura hosts.
- `skills/video-downloader/CHANGELOG.md`: o parágrafo da 2.2.0 voltou ao texto publicado.
- Notas `docs/releases/video-downloader-v2.2.1.md`: Gage nomeado na publicação.

## Nits recusados

- Codex: mudar o fallback de teto de altura para `b[height<=720]`. O contrato publicado é `bv*[height<=HEIGHT]+ba/b`.
- Claude: fazer o validador pular caminhos gitignorados. Patch separado; o CI já vê um checkout limpo.

## O que falta para publicação

Autorização explícita de commit e, em seguida, @aiox-devops (Gage) para *pre-push, push, tag e ZIP. SHA-256 da 2.2.1 permanece TBD. Não reetiquetar `video-downloader-v2.2.0`.
