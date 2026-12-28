# Escolher o perfil

Confirme duas raízes absolutas distintas, o cofre ativo e o volume montado. Não crie pastas para simular um disco. Pergunte qual perfil usar quando houver mais de uma configuração plausível. O agente pode trabalhar com o conteúdo fornecido em prévia mesmo sem acesso ao disco.

| Perfil | Opção do verificador | Raiz de autores no cofre | Requisitos |
|---|---|---|---|
| Obsidian Universal | `--profile universal` | `Newsletters` | Campos mínimos e três seções abaixo |
| InfinityOS | `--profile infinityos` | `persons` | [Doze campos, tags e modelos vigentes](infinityos.md) |
| Personalizado | `--profile custom --mapping mapas/boletins.json` | Campo `folder` do mapa | Mapa confirmado dentro do cofre e estrutura portátil |

O padrão de linha de comando continua sendo InfinityOS por compatibilidade. Não inferir consentimento pela presença de uma pasta. A raiz de autores recebe `<autor>/<publicacao>/<base>.md` e `<autor>/transcricoes/<base-do-video>-transcricao.md`. No volume, os três perfis preservam os [mesmos destinos de PDF e extras](archiving.md). Use o nome datado da edição e títulos internos abaixo de nível dois. Inspecione links homônimos antes de autorizar.

## Exemplo universal

Nota fictícia `Newsletters/ana-luz/cartas/04Dez26-mare-leitura-2-newsletter.md`.

```markdown
---
title: "Maré: leitura #2"
author: ["Ana Luz"]
source: ["https://example.org/p/mare"]
origin: third-party
---
# Maré: leitura #2
*Autor:* Ana Luz
*Link da Newsletter:* https://example.org/p/mare
*Publicação:* 2026-12-04

## Key Ideas

## What I Take From It

## Content
### Ondas
A cada seis horas, a linha da água se desloca.
```

Título, autoria, fonte e origem são obrigatórios. Autor e fonte aceitam texto ou lista, com uma única fonte. Separe vários autores visíveis por vírgula. Use `third-party` na captura integral. Ao incorporar síntese identificada ou reflexão aprovada, use `hybrid`. Em vídeos, identifique faixa e procedência. Para transcrições, use as seções Source, Key Points e Transcript. As duas notas precisam ter vínculos recíprocos no corpo e em `related`. Use listas para `related`, `tags` e `links` quando presentes. O perfil portátil permite outras propriedades e não confere vocabulário de tags.

## Adaptar um modelo

Leia a estrutura do modelo autorizado em modo de leitura. Mapeie as sete chaves lógicas, as três seções de cada tipo e a pasta relativa de autores conforme [o exemplo JSON](custom.example.json). Mostre as correspondências antes de salvar qualquer coisa. Use o mapa existente ou peça autorização específica para criar um novo. Não execute macros. Se o modelo não couber nessa estrutura, mostre o conflito. Não reformate o original.

O exemplo usa `Leituras/Boletins`, campos como `titulo`, `autoria`, `fonte` e `origem`, e seções Ideias, Reflexão e Conteúdo. A linha visível de publicação, a identificação do autor e o padrão de nomes continuam os mesmos. Chaves repetidas, pastas absolutas ou com travessia e mapas acima de 32 KiB impedem a conferência.

## Verificar

Na raiz do pacote, após definir `cofre`, `volume` e `nota` com os caminhos aprovados, escolha uma chamada. Os exemplos representam uma edição sem extras.

```sh
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz --profile universal --no-extras
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz --profile custom --mapping mapas/boletins.json --no-extras
```

Para gerar o rascunho de transcrição com [draft](videos.md), acrescente `--profile universal` ou `--profile custom --mapping "$cofre/mapas/boletins.json"`. O gerador precisa do caminho absoluto do mapa porque não recebe o cofre. Já o verificador resolve o mapa **relativo ao cofre**. Compare a origem das duas chamadas. Confira horário, conteúdo, links e seleção antes do [aceite](review.md). Mudanças de versão, mapa ou perfil exigem nova revisão.
