# Agentes e compatibilidade

O objetivo do catálogo é atender os agentes usados pela INTENTUM sem confundir portabilidade de instruções com acesso técnico às ferramentas.

| Agente | Evidência neste repositório | Como tratar inicialmente |
|---|---|---|
| Codex | Skill criada e validada estruturalmente; exemplo de instalação por cópia testado | Host de referência; diagnóstico/limpeza E2E por usuário ainda precisa ser validado |
| ChatGPT | Não testado | Orientação textual possível se o ambiente fornecer acesso apropriado; não presumir acesso ao Mac |
| Claude | Não testado | Verificar mecanismo de skills, ferramentas e permissões da instalação escolhida |
| Claude Code | Não testado | Adaptar controles de perguntas/aprovação e descoberta conforme ambiente real |
| Grok | Não testado | Não presumir execução local, plugins ou MCP |
| Grok Bot | Não testado | Confirmar runtime, ferramentas e identidade da instalação |
| Hermes | Não testado | Confirmar carregamento de skills, perfil e ferramentas autorizadas |

Esta matriz registra evidências do pacote, não descreve exaustivamente as capacidades atuais de cada produto. Não há adaptadores executáveis implementados aqui.

## Contrato de um adaptador futuro

Documente: host/versão, localização de instalação, como carrega instruções, ferramentas equivalentes, limitações, forma de autorização, acesso a arquivos e teste realizado. Preserve a separação entre esclarecimento e autorização. Se faltar uma ferramenta, degrade para orientação transparente; nunca declare ação executada sem evidência.

Use um PR por adaptação. Atualize o catálogo somente com o nível realmente observado: `not-tested`, `structural-only`, `manual-verified` ou `automated-verified`, descrevendo exatamente o que foi verificado e em qual ambiente.

## Revisão de adequação

A [revisão cruzada Grok, Claude Code e Codex](../docs/reviews/cross-agent-2026-09-30.md) registra achados, diferenças documentadas e melhorias propostas. Parecer documental não altera os estados de compatibilidade acima.

[Voltar](../README.md)
