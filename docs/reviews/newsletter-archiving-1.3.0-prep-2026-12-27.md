# Revisão da candidata Newsletter Archiving 1.3.0

27/12/2026 · INTENTUM™ · Revisão local por Codex · Publicação pendente

## Escopo e reprodução

A base preservada é `7f5c08e` (1.2.1). A candidata está no ramo `feat/newsletter-archiving-1.3`. A revisão identifica o conjunto operacional anterior ao commit por sua assinatura e mantém as evidências de cada cliente na [matriz](../../skills/newsletter-archiving/docs/compatibilidade.md). O histórico de versões anteriores não conta como prova desta rodada.

No macOS, a partir da raiz do catálogo, com Python, PyYAML, Poppler e Node disponíveis, execute em área temporária autorizada.

```sh
python3 -B scripts/validate.py
python3 -B scripts/validate.py --publication
cd skills/newsletter-archiving
python3 -B scripts/check_installation.py
python3 -B -m unittest discover -s tests
node tests/test_guide.cjs
```

| Fase | Resultado e limites |
|---|---|
| P0 | Arquivo da base e bundle Git verificados. A instalação de origem permanece separada. |
| P1 | Versão, catálogo, instruções, perguntas frequentes, instalação, manutenção e notas de versão revisados. |
| P2 | Perfis Universal, InfinityOS e Personalizado. O verificador lê os destinos e confere o contexto do recibo. Mudanças de mapa exigem nova prévia. |
| P3 | Quatro fontes Mermaid e guia offline. 48 combinações de lógica passaram. Os quatro diagramas foram renderizados e inspecionados. O guia e a prévia couberam em 320, 390, 768 e 1280 px sem rolagem horizontal. Foram conferidos os três perfis, a simulação de disco ausente e o botão Recomeçar. |
| P4 | 101 testes da unidade, 27 do catálogo e 98 de arquivamento de aulas passaram localmente. O fluxo de CI inclui uma tarefa separada para newsletters. Confira os resultados remotos de `validate` e `newsletters` no pull request da candidata. |
| P5 | Oito clientes concluíram 101/101 testes por caminho explícito com a assinatura `9b9247e3411b`. Só a assinatura correspondente e a suíte concluída habilitam a classificação manual nesta rodada. Consulte os impedimentos na matriz. |
| P6 | Revisão local de distribuição com exemplos sintéticos, links relativos e varredura de caminhos privados. A licença Apache-2.0 e o NOTICE foram preservados. Nenhuma mídia, modelo pessoal ou biblioteca de terceiros deve acompanhar o pacote. |

## Achados e decisão

Dois casos iniciais reproduziram V08 porque as notas originais fictícias ficaram duplicadas dentro do cofre de teste. Corrigimos a montagem dos casos e mantivemos a recusa de ambiguidade em um teste separado. A suíte cobre também mapa inválido, link simbólico, troca de perfil e alteração de mapa após a revisão. O coletor de vídeo é simulado.

A primeira rodada de 97 testes (assinatura inicial `2045abb1bf42`) foi concluída por Codex CLI, Claude Code, Grok CLI, Antigravity CLI, Grok Bot, Grok Build, Antigravity Desktop e Claude Desktop. O Claude Desktop apontou a limitação de montagem para subpastas em macOS e informou tentativa adicional de gravar um arquivo de prova. O acesso de leitura a bloqueou. O arquivo não foi encontrado. Na repetição foi proibida expressamente qualquer sondagem de escrita.

A revisão confirmou a limitação no código. V15 passou a testar a raiz do disco inclusive quando o caminho declarado aponta para uma subpasta. Os quatro testes adicionais simulam volumes montados, ausentes e inacessíveis, a raiz genérica e uma pasta comum sem tocar em discos reais. O verificador continua sem escrita. A matriz distingue a repetição com a nova assinatura dos primeiros resultados. A identidade física do volume continua dependendo de confirmação.

Após a reconexão, Codex CLI (CX13P) e Antigravity CLI (AG13P) concluíram a suíte corrigida sem falhas, erros ou testes ignorados. Os dois resultados completam as oito confirmações. A revisão documental manteve o conjunto operacional de `4439fc7`.

O exercício comportamental pede nova prévia quando o mapa muda, pendência sem simular montagem de disco e nenhuma coleta sem autorização. A revisão editorial de uma edição, das imagens no PDF e da cobertura temporal da transcrição continua humana. O ensaio não abrange descoberta automática, instalação global, uso de conteúdo real nem migração de recibos antigos.

O pacote de revisão deve ser gerado a partir da árvore de Git da unidade e conferido depois de extraído. Verificar o SHA-256 do ZIP separadamente da assinatura operacional. Para reverter a avaliação, usar a base preservada em outra pasta e manter notas e recibos intactos. Qualquer publicação depende da decisão do mantenedor após examinar as [notas de versão](../releases/newsletter-archiving-v1.3.0.md).
