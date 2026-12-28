# Compatibilidade e evidências

## Testes da versão 1.3.0 · 27/12/2026

Foi solicitado a cada cliente acionado que lesse a unidade pelo caminho explícito a partir do Mac, informasse versão e prefixo da assinatura e rodasse a suíte sintética. O diagnóstico retornou `9b9247e3411b23c73eb79be97444018ad60ba816b3000723fbe1b10715e72728` para o conjunto operacional. O ZIP tem outro hash. Confira o [protocolo de reprodução](revisao.md).

| Cliente | Ensaio e modelo | Inicial · 2045abb1bf42 | Final · 9b9247e3411b | Observação |
|---|---|---|---|---|
| Codex CLI | CX13P · Astra 6.3 | 97/97 | 101/101 | 0.180.0-alpha.5.1, 5,664 s após reconexão. Tentativas anteriores de iniciar o servidor local esbarraram em permissões. |
| ChatGPT | Sessão de trabalho | — | Sem confirmação integral | Testes locais do mantenedor separados. Sem invocação nativa independente pelo ChatGPT. |
| Claude Desktop | CA13R · Opus 5.6 | 97/97 | 101/101 | VM Linux aarch64, pasta em leitura. Coletor opcional ausente na rodada inicial. Sem prova de execução nativa no macOS. |
| Claude Code 2.1.358 | CC13R · Fable 5.2 | 97/97 | 101/101 | Avisos locais de regras de permissão e cancelamento de hook ao sair, após a suíte. |
| Grok CLI 2.0.25 | GR13R · Grok 4.7 | 97/97 | 101/101 | 11 erros de inicialização de hooks informados pelo cliente. A suíte terminou sem falhas. |
| Grok Build | GX13R · Grok 4.7 High | 97/97 | 101/101 | macOS. Comandos aprovados individualmente. Busca de memória e limpeza adicional recusadas na rodada inicial. |
| Grok Bot | GB13R · modelo não exibido | 97/97 | 101/101 | 15,268 s no macOS. No ensaio inicial indicou ausência no catálogo nativo. |
| Antigravity Desktop | AA13R · Gemini Neon Medium | 97/97 | 101/101 | 7,798 s em macOS, sem rede no ambiente dos testes. Leitura pontual das referências. |
| Antigravity CLI 1.6.4 | AG13P · Gemini 4 Neon Low | 97/97 | 101/101 | 14,394 s após reconexão. Antes, sandbox-exec retornou 71 sem iniciar a suíte. |
| Gemini Desktop | GMAPP13 · Neon Alto | — | Sem confirmação integral | O modo Chat informou bloqueio de leitura local. Sem execução. |
| Claude Duet | Sem envio | — | Sem confirmação integral | Campo principal ocupado por rascunho. Sem conversa independente disponível para o ensaio. |
| Hermes | Fora da rodada local | — | Sem confirmação integral | Sem sessão de teste identificada para a candidata. |

Oito clientes concluíram a revisão corrigida. Os ensaios CX13P e AG13P encerraram a rodada em 27/12/2026 sem falhas, erros ou testes ignorados. ChatGPT, Gemini Desktop, Claude Duet e Hermes permanecem sem confirmação independente.

Desde 28/12/2026, a matriz considera o Antigravity CLI para essa validação. O Gemini CLI fica fora do escopo. A tentativa histórica GM13B terminou na inicialização com erro de acesso #3501 e não executou a suíte.

Os modelos indicados nas CLIs foram solicitados na chamada. Nos aplicativos, o nome corresponde ao seletor visível. Não foi auditado o roteamento interno dos provedores. Cada resultado de 101/101 exige também a confirmação da versão e dos 12 primeiros caracteres da assinatura. As tentativas com tempo esgotado foram tratadas separadamente das repetições concluídas. No catálogo, `not-tested` inclui tentativas sem prova suficiente. As restrições de acesso não equivalem a falhas da suíte.

A validação manual não comprova descoberta automática, instalação permanente, download real de legendas ou aceite editorial. A sessão de trabalho executou os mesmos 101 testes e os 48 cenários do guia separadamente.

## Pacote 1.2.1 · 26/12/2026

A cópia de distribuição passou em 84 testes sintéticos em Python no Mac. O diagnóstico encontrou os arquivos e as dependências obrigatórias. A série inclui 77 casos do fluxo, três das raízes obrigatórias e quatro de diagnóstico. Os clientes que rodaram o perfil local não receberam automaticamente o estado de testados para esta cópia. Confira o [guia de diagnóstico](diagnostico.md).

## Pacote de distribuição

Em 26/12/2026, o pacote 1.2.0 passou nos 80 testes locais em Python, incluindo três específicos de distribuição. O verificador requer duas raízes explícitas. Os testes usam dados fictícios. A validação do catálogo e a execução em Python são verificações separadas da ativação em cada cliente. Para usar a unidade fora do catálogo, execute o comando do [README](../README.md).

## Instalação local 1.2 · 26/12/2026

Cada cliente recebeu o pedido de executar a mesma suíte sintética. O escopo inclui leitura dos arquivos da instalação e execução local. O resultado de uma CLI não vale como prova para seu aplicativo. As linhas abaixo descrevem a instalação de origem antes de qualquer adaptação para distribuição.

| Ambiente | Resultado observado | Limite |
|---|---|---|
| Sessão de trabalho Codex | 77/77 | Execução local |
| Codex CLI com Astra 6.3 | 77/77 | Caminho explícito fora do projeto |
| Claude Code com Fable 5.2 | 77/77 | Não comparou a entrada do catálogo com o caminho |
| Claude Desktop com Opus 5.6 | 77/77 | Acesso local por ferramenta, descoberta nativa sem prova |
| Grok CLI 4.7 | 77/77 | Entrada no catálogo, avisos de inicialização separados da suíte |
| Grok Build 4.7 High | 77/77 | Caminho explícito e execução aprovada uma vez |
| Grok Bot | 77/77 | Caminho explícito |
| Antigravity CLI com Gemini Neon | 77/77 | Repetição com a pasta da unidade incluída na sessão |
| Antigravity Desktop | 0 executados | Dois hashes conferidos, acesso aos testes bloqueado |
| Gemini Desktop em Chat | 0 executados | Sem leitura do Mac nessa conversa |
| Gemini CLI | 0 executados | Restrição da conta utilizada |
| Claude Duet | Sem ensaio | Nenhuma conversa isolada disponível |

A suíte exercita dados fictícios, inclusive erros de seleção, divergências de horário, recibos alterados e recusa de coleta sem aprovação. O mesmo conjunto foi executado em mais de um cliente. A soma das execuções não representa casos distintos. Um cliente que só recebe texto pode preparar uma prévia e deve deixar a conferência local pendente.

## Repetição

Abra uma conversa vazia e peça a identificação da unidade pelo nome antes de fornecer um caminho. Registre o modelo exibido, a versão, a origem da descoberta e eventuais permissões necessárias. Siga o [ensaio isolado](../references/review.md#ensaio-isolado). Confira os hashes contra a instalação testada e registre contagem, falhas e casos ignorados. Não transfira conclusões de uma versão para outra.
