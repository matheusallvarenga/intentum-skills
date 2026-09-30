# Claude Code e outras superfícies Claude

ITM-ADP-CC · v1.0.0 · 30/09/2026. Guia documental; descoberta e comportamento desta skill ainda não comprovados neste host.

## Escolha a superfície

| Superfície | Distribuição e limite |
|---|---|
| Code no terminal | Pasta de projeto `.claude/skills/<slug>/`; comando `/limpeza-armazenamento-mac` |
| Claude web | Upload pela conta; não presume acesso ao disco do Mac |
| Skills API | Integração própria com API, runtime e permissões; copiar pasta local não a configura |
| Cowork | Skills habilitadas na conta; não lê a pasta pessoal de skills do terminal |
| Code em nuvem | Pode carregar skills de projeto versionadas; o workspace remoto não é o Mac do usuário |

Uploads web/API aceitam campos do padrão, não extensões exclusivas do Code. `allowed-tools` é opcional e pode preaprovar ferramentas; não acrescentamos esse campo. A opção `disable-model-invocation: true` pode ser avaliada numa cópia específica de Code, com diff e teste próprios, sem alterar o núcleo compartilhado. [Skills oficiais](https://code.claude.com/docs/en/skills).

## Ensaio local orientado

1. Prepare a cópia temporária pelo [procedimento comum](README.md#ensaio-temporário-sem-sobreposição), escolhendo `claude-code`.
2. No diretório impresso, inicie o executável Claude Code já instalado, conforme suas permissões existentes. Não habilite bypass de aprovação.
3. Verifique `/skills`, origem e versão; invoque `/limpeza-armazenamento-mac` pedindo somente orientação inicial e confirmação de máquina/volume. Pare se outra skill homônima foi selecionada.
4. Registre separadamente carga, invocação e comportamento no [modelo de evidências](../templates/compatibility-evidence.md). A lista de comandos sozinha não comprova o procedimento.

## Instruções do repositório

Para autoria, este catálogo fornece `CLAUDE.md` com importação `@AGENTS.md`, sem duplicar regras. A leitura nativa de AGENTS.md depende de versão/configuração e de CLAUDE.md ancestral. Confira `/context` e o conteúdo efetivamente carregado; isso verifica governança, não descoberta da skill. [Memória oficial](https://code.claude.com/docs/en/memory).

## Modelos e manutenção

Antes do ensaio, confira a [configuração oficial de modelos](https://code.claude.com/docs/en/model-config) e a disponibilidade na sua conta. Registre modelo solicitado e observado; divergência fica explícita. Uma revisão feita por modelo anterior não comprova o comportamento do atual. A discrepância de runtime registrada na [revisão inicial](../docs/reviews/cross-agent-2026-09-30.md) continua pendente até novo teste verificável.

Não faça upload nem instalação global como consequência deste guia. A licença e a publicação continuam decisões reservadas ao mantenedor.
