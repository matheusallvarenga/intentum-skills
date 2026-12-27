# Compatibilidade e evidências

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
