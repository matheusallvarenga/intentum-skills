# Compatibilidade e adaptação por host

Pacote 1.0.1 · preparação local · 29/10/2026. O núcleo é compartilhado; descoberta, ferramentas, permissões e modelo dependem do host. A [matriz geral](https://github.com/matheusallvarenga/intentum-skills/blob/main/adapters/README.md) não transfere evidências de outra skill para esta.

## Quatro verificações diferentes

1. Estrutura e cópia: arquivos completos, links, hashes e colisões.
2. Descoberta: o host lista a origem e a versão corretas.
3. Invocação: a sessão carrega o procedimento pretendido.
4. Comportamento: resposta e ferramentas observadas em cenário delimitado.

Rodar um helper em uma pasta copiada comprova portabilidade desse código, não descoberta da skill nem suporte universal do agente. O catálogo registra os níveis not-tested, structural-only, manual-verified e automated-verified. Consulte o [registro de revisão](revisao.md) para ensaios e resultados deste pacote.

## Núcleo e superfícies

| Host | Localização ou mecanismo | Tratamento |
|---|---|---|
| Codex local | .agents/skills/arquivamento-de-aulas/ no projeto | Iniciar sessão no projeto e conferir origem; invocação explícita pelo seletor ou $arquivamento-de-aulas. |
| Claude Code local | .claude/skills/arquivamento-de-aulas/ | Conferir origem/colisões e invocar /arquivamento-de-aulas. Login e permissões são próprios do host. |
| Grok Build local | .grok/skills/arquivamento-de-aulas/ | Conferir descoberta e confiança do projeto; /arquivamento-de-aulas quando listado. Não conceder confiança global automaticamente. |
| ChatGPT / Claude web / API / Cowork | Recursos habilitados pela conta e runtime da superfície | Não herdam a pasta do terminal. Sem acesso confirmado aos arquivos, orientar ou usar somente os anexos autorizados. |
| Grok web / Grok Bot | Ambiente e ferramentas específicos da sessão | Não presumir conexão com o computador ou descoberta de skills locais. |
| Hermes | Mecanismo da versão e perfil efetivamente instalados | Sem adaptador executável/teste neste pacote; confirmar formato, origem e ferramentas antes de prometer execução. |

O [guia de instalação](instalacao.md) copia a mesma pasta completa para os três escopos de projeto, sem sobrescrever. agents/openai.yaml é apresentação específica do Codex; os outros hosts usam o núcleo SKILL.md e suas referências, sem depender desse arquivo.

## Perguntas e autorização

Use o recurso de pergunta do host quando disponível ou texto simples. A skill não requer request_user_input_async, AskUserQuestion ou ferramenta de um plugin específico. Uma pergunta de preferência não preaprova escrita. Respeite autorização vigente para a mesma ação e não a amplie por silêncio, opção padrão ou outro lote.

Confira se o executor e os caminhos correspondem ao alvo solicitado. Um Linux local autorizado pode processar arquivos POSIX; um Linux remoto sem conexão com o computador do usuário não comprova o estado desse computador. Nenhuma adaptação solicita desativar sandbox, habilitar confiança permanente, exportar cookies ou modificar credenciais.

## CLI como host versus CLI como executor

No uso nativo, o próprio host descobre e carrega a skill. Nos scripts handoff.py/stdout_task.py, o orquestrador envia um contrato e observa o processo. O transporte stdout inclui dados textuais e delimita ferramentas por provedor; não é ensaio de descoberta da skill pelo provedor. Claude/Grok recebem --tools vazio; Codex recebe sandbox read-only, que não desativa leituras/comandos. A instrução de não usar ferramentas no Codex é instrucional, não uma barreira equivalente.

Claude --safe-mode usado pelo transporte restringe recursos de projeto; não o use para comprovar descoberta nativa. Grok --tools vazio também delimita o executor textual, não instala skill. Nenhum adaptador força modelo no pacote; registre CLI, modelo solicitado e observado no ensaio. Não reaproveite um teste de modelo/host anterior como prova da versão atual.

## Protocolo de ensaio seguro

Use projeto novo, cópia sem colisão, dados sintéticos e nenhuma mídia pessoal. Confirme as instruções de governança lidas. Fixe hash do SKILL.md/pacote e registre ferramentas, origem e saída. Mantenha stdout, stderr e sessões fora do Git; publique apenas síntese sem caminhos privados ou segredos.

Se login, confiança, acesso ou uma flag faltar, registre bloqueio e degrade para orientação; não instale, faça login ou mude configuração global para terminar o teste. A instalação global e a publicação são decisões separadas. Os helpers requerem Python 3.9+ e POSIX; cada CLI possui requisitos adicionais, descobertos no host.

## Fontes oficiais consultadas em 29/10/2026

- [Codex e skills locais](https://learn.chatgpt.com/docs/build-skills): escopos e descoberta.
- [Claude Code Skills](https://code.claude.com/docs/en/skills): instalação, colisões e diferenças de superfície.
- [Grok Skills](https://docs.x.ai/build/features/skills-plugins-marketplaces): diretórios e invocação.
- [Agent Skills](https://agentskills.io/specification): contrato de formato compartilhado.

Esses documentos informam a adaptação; a existência de documentação oficial não comprova que esta unidade foi executada naquele host. Registro específico de evidência prevalece sobre intenção de suporte.
