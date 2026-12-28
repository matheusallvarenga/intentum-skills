# Integração editorial com o InfinityOS

## Consultar a referência vigente

Confirmar com o titular a raiz ativa do cofre compatível com InfinityOS. Confirmar a pasta de recursos no cofre. Ler `80_Resources/tag-system.md` e `80_Resources/_templates/newsletter.md` no início de cada execução. Conferir também as instruções locais para lotes e restauração. Não usar cópias antigas, os acervos de consulta ou o repositório de desenvolvimento como destino. Se faltar uma referência, produzir uma prévia e sinalizar o bloqueio.

A versão de referência é a v2.0 de 05/12/2026. O perfil suportado usa 12 campos, três seções em inglês e vocabulário consultado ao vivo. O estado inicial do Clipper não governa a nota final. Não levar `pending`, `clippings`, códigos Templater, campos traduzidos de motores externos ou novas propriedades para a nota.

## Preparar o cabeçalho

Usar YAML delimitado por linhas `---`. Preservar tipos, acentos e valores. Entre aspas, escapar aspas internas e barras invertidas. Manter título e descrição em uma linha. Usar a descrição original ou, na ausência, submeter uma proposta identificada na prévia. Datas locais de criação e atualização são da nota. Não usar o timestamp de impressão como publicação. Preencher listas com textos e deixar vazios os campos opcionais sem valor.

Exemplo fictício de uma edição enriquecida

```yaml
---
tags:
  - type/newsletter
  - status/draft
  - origin/hybrid
  - context/learning
title: "Maré: leitura #2"
description: "Como observar as ondas durante o dia."
created: 2026-12-26
updated: 2026-12-26 02:05
type:
  - newsletter
status:
  - draft
author:
  - "Ana Luz"
source:
  - "https://example.org/p/mare"
related:
links:
aliases:
---
```

- As tags são a referência. Usar um tipo, um estado e uma origem para este fluxo. Repetir tipo e estado nos campos em lista sem os prefixos. Manter `status/draft` ao criar. Mudar o estado apenas por decisão editorial.
- Usar `origin/third-party` para a captura pura. Usar `origin/hybrid` ao incorporar sínteses de IA, anotações pessoais ou reflexões aprovadas. Manter o autor da publicação em `author`. Identificar cada contribuição no corpo. Sugestões só no chat não mudam a autoria. Uma análise independente de IA exigiria outro pedido.
- Usar `context/` se pertinente e `priority/` só para trabalho pendente. Não criar tags por assunto. Vincular mapas ou notas reais em `related` com wikilinks entre aspas, preferindo caminho suficiente para resolver ambiguidades. Usar uma única URL canônica em `source`, outros endereços externos em `links` e nomes alternativos em `aliases`.
- Não adicionar campos para publicação, hashes, caminhos de PDF ou andamento. Usar o corpo e o recibo da conversa. Preservar metadados e textos legados intactos.

## Compor o corpo

Exemplo correspondente ao arquivo `04Dez26-mare-leitura-2-newsletter.md`

```markdown
# Maré: leitura #2
*Como observar as ondas durante o dia.*

*Autor:* Ana Luz
*Link da Newsletter:* https://example.org/p/mare
*Publicação:* 2026-12-04

## Key Ideas
**Síntese de IA das ideias de Ana Luz**
- A posição da água varia ao longo do dia. Ver a seção “Ondas”.

## What I Take From It

## Content
### Ondas
A cada seis horas, a linha da água se desloca.
```

Vincular cada ideia à seção, trecho distintivo ou parágrafo identificável. Descrever alegações como afirmações do autor. Não inventar uma opinião pessoal ou deixar instruções de edição dentro do artigo. Para captura pura, deixar as duas primeiras seções vazias. Separar sugestões de reflexão no chat e obter aprovação específica antes de incorporá-las. Manter a atribuição a IA quando a redação vier dela.

Preservar em Content a íntegra editorial, o idioma, a ordem, o texto, a hierarquia, as citações, tabelas, blocos de código, imagens com descrições, referências, recomendações, ofertas e assinatura. Se houver colisão de títulos com as três seções do modelo, rebaixar os títulos internos do artigo de modo coerente, sem mudar o texto. Conferir a primeira e a última seção após a conversão.
