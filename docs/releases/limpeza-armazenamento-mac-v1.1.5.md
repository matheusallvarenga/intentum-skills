# Limpeza de armazenamento do Mac — 1.1.5

Estado: proposta local de primeira publicação · 03/10/2026.

## Escopo para aprovação

Publicar a branch main do catálogo intentum-skills, criar a tag `limpeza-armazenamento-mac-v1.1.5` no commit aprovado e uma release com o ZIP da skill e seu SHA-256. O envio inicial inclui o histórico local do catálogo; não requer force push. Nenhuma dessas operações foi realizada durante a preparação.

O conteúdo ficará público e poderá ser copiado por terceiros; retirar uma release depois não recolhe cópias já baixadas. O primeiro push deverá disparar a validação do GitHub Actions. A publicação da release deve aguardar CI aprovado e verificação do commit remoto. Tempo estimado: 5–15 minutos, sujeito à fila do GitHub.

## Conteúdo da versão

Diagnóstico de armazenamento no macOS, perguntas guiadas, validação de backup e limpeza por lotes com autorização explícita. Inclui documentação de instalação, uso, dúvidas, riscos e manutenção, fontes Mermaid versionadas e quatro SVGs, incluindo diagrama de sequência.

- Licença Apache-2.0; titular Matheus Allvarenga.
- Pacote autocontido de 37 arquivos.
- ZIP: `limpeza-armazenamento-mac-v1.1.5.zip`.
- SHA-256: `4a653828cb31b30d626e3b40313d0f77c92ad4a725f009a66ec7c5e71f4784d0`.
- [Instalação](../../skills/limpeza-armazenamento-mac/docs/instalacao.md), [diagramas](../../skills/limpeza-armazenamento-mac/docs/diagramas.md) e [evidências e limites](../reviews/final-2026-10-02.md).

## Evidências e limites

27 testes do validador e validação local de publicação aprovados na preparação. Carga explícita da 1.1.4 e diagnóstico sintético restrito verificados no Codex; a 1.1.5 preserva o corpo operacional. Doze verificações de mecanismos de backup/recuperação passaram; exclusão posterior de quatro arquivos sintéticos foi autorizada e conduzida pelo coordenador. Isso não comprova limpeza destrutiva autônoma ou compatibilidade universal. Consulte a [matriz por agente](../../adapters/README.md).

O acabamento remoto no FigJam segue pendente; fontes e SVGs locais estão disponíveis no pacote. CI remoto, download e instalação a partir da release serão verificados após publicação autorizada.

## Verificação após envio autorizado

1. Conferir SHA do commit remoto e execução efetiva dos testes no CI.
2. Criar tag e release no commit aprovado, anexando somente ZIP e checksum conferidos.
3. Baixar o asset, conferir checksum e conteúdo; ensaiar instalação em destino temporário e recusa de sobrescrita.
4. Conferir links públicos e renderização; registrar resultados sem transformar limitações em testes aprovados.
