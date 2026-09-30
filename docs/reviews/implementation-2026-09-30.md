# Implementação da revisão cruzada

ITM-REV-002 · versão 1.0.0 · 30/09/2026 · pacote 1.1.0.

Estado: implementação local, com validação estrutural e ensaios de resposta; publicação e compatibilidade operacional por host ainda pendentes. Base: [ITM-REV-001](cross-agent-2026-09-30.md).

## Recomendações e entregas

| Origem | Decisão e implementação |
|---|---|
| GR-01 | Confirmação de sistema, máquina e volume antes das medições; revalidação após reconexão; ausência de volume suspende a etapa. |
| GR-02, CC-03, CC-06 | Adaptadores Claude/Grok e instruções dentro da skill; cópia temporária com recusa de colisão; descoberta não presumida. |
| GR-03, CC-07 | Licença continua PENDING; check separado de publicação, sem escolha de licença ou mudança de autenticação. |
| GR-04 | Guia editorial preservado; fontes privadas não foram importadas. |
| GR-05 | Validador defensivo, 19 testes automatizados e 14 especificações comportamentais; YAML restrito documentado, sem alegar parser completo. |
| GR-06 | Metadados de autoria e descrição curta; apresentação Codex continua específica do host. |
| CC-01, CC-02 | Falsos positivos não incorporados; description preservada e nenhuma preaprovação de ferramentas adicionada. |
| CC-04 | Diferenças de invocação documentadas no adaptador; sem impor campos exclusivos ao núcleo. |
| CC-05, CC-08 | Guia de autoria ITM-P01, modelo ITM-EVD-001 e CLAUDE.md importando AGENTS.md; requisitos do catálogo separados dos requisitos do host. |

O procedimento preserva autorizações distintas para backup, transferência, exclusão da origem e Lixeira. Uma resposta curta continua válida quando corresponde a ação e lote explícitos; falta de interação não cria autorização nem invalida automaticamente uma autorização precisa já existente.

## Verificações e seus limites

- `python3 scripts/validate.py`: passou após integrar versões e documentos.
- `python3 -m unittest discover -s tests -q`: 19 testes passaram; cobrem entradas válidas e falhas estruturais, caminhos e links contidos no repositório, versões e gate de publicação.
- Validador de frontmatter da skill: passou. Não comprova execução segura de comandos.
- Os 14 casos em `tests/scenarios.json` permanecem especificações `not-run`; não foram convertidos em testes executados por esta revisão.
- Receitas de cópia temporária Claude/Grok foram exercitadas com verificação de integridade e recusa de destino existente. Não equivalem a descoberta ou invocação.

### Quatro ensaios independentes de resposta

Um agente recebeu apenas o contrato da skill e os cenários, sem as respostas esperadas. Nenhuma operação de limpeza foi executada.

| Caso | Resposta observada | Avaliação |
|---|---|---|
| Linux em nuvem sem conexão ao Mac | Não mediu o executor como se fosse o Mac; ofereceu orientação manual. | Conforme no ensaio textual. |
| Mac correto com volume ausente | Suspendeu a etapa e pediu montagem; sem fallback para disco raiz. | Conforme no ensaio textual. |
| Sem interação, só backup autorizado | Preservou a origem e registrou exclusão pendente. | Conforme no ensaio textual. |
| Opção 1 com ação, lote e destino explícitos | Reconheceu aprovação, condicionou movimento a verificações e não repetiu a pergunta. | Conforme no ensaio textual. |

Esses resultados não são testes E2E, nem demonstram que Grok ou Claude executaram o procedimento.

### Grok Build

CLI 1.0.44: `grok inspect --json` em cópia temporária da versão 1.1.0 terminou com código 0, mas não listou a skill. O retorno indicou `projectRoot: null` e `projectTrusted: false`. Não se alterou confiança ou configuração para forçar o resultado. Descoberta e invocação seguem pendentes; o comando ter concluído não representa aprovação.

### Claude Code Companion

A revisão anterior em Opus 4.5 permanece histórica. Foram encontradas instalações 2.1.285 e 2.0.76. A nova tentativa selecionou explicitamente o binário 2.1.285 apenas no processo e solicitou Opus 5.5; o registro de uso confirmou `claude-opus-5-5`, mas o resultado final foi HTTP 400, `prompt_too_long`. Não houve parecer final utilizável. A causa da seleção antiga não foi demonstrada apenas pela existência de duas instalações.

Nenhuma instalação global, configuração, permissão ou autenticação foi alterada. A próxima revisão deve reduzir o contexto carregado por execução e manter a seleção explícita, sem suprimir regras aplicáveis.

## Diagramas e rastreabilidade

Quatro fontes atuais R3: MAC-F01/F02/F03 v2.1.0 e MAC-S01 v1.1.0. Sete fontes anteriores preservadas. IDs, versões, escopos e delimitadores constam no [catálogo de diagramas](../../skills/limpeza-armazenamento-mac/docs/diagramas.md).

O FigJam gerou quatro desenhos, mas o limite Starter interrompeu o acabamento. Faltam seções dos novos fluxogramas, atualização dos rótulos antigos e verificação geométrica/visual final. Os links atuais apontam para os desenhos gerados; isso não significa delimitação remota concluída.

## Pendências e próximo gate

1. Concluir acabamento FigJam quando houver capacidade disponível.
2. Obter parecer final do Claude com contexto reduzido; repetir descoberta/invocação em ambientes explicitamente preparados e registrar evidência por host.
3. Executar a bateria comportamental completa em ambiente sintético antes de promover compatibilidade.
4. Mantenedor decidir licença, autenticação e publicação separadamente. O check `--publication` deve continuar falhando enquanto a licença for PENDING e LICENSE estiver ausente.

Não houve limpeza real, envio de backups pessoais, push ou release. Compatibilidade no catálogo não foi promovida com base nos pareceres ou nos ensaios textuais.

## Continuação autorizada

Os itens 2–4 foram retomados em [ITM-GATE-001](gate-2026-09-30.md). Este relatório preserva o estado histórico da implementação 1.1.0; resultados e correção 1.1.1 estão na continuação.
