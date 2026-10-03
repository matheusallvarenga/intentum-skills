# Guia de uso e decisões

[Voltar ao início](../README.md)

## Três pedidos úteis

**Entender o disco:** “Use $limpeza-armazenamento-mac. Quero apenas um diagnóstico com os maiores consumidores e limitações encontradas.”

**Revisar backups:** “Use $limpeza-armazenamento-mac para revisar meus backups. Preserve tudo até comprovar outra cópia recuperável e me apresentar um lote.”

**Prosseguir após o diagnóstico:** “Prepare uma proposta para o lote identificado. Mostre backup, destino, impacto e reversão antes de pedir autorização.”

Uma meta em GB é opcional. Declare itens protegidos, pastas fora do escopo ou destinos preferidos quando souber; o agente não deve transformar a falta desses detalhes em um questionário extenso.

## Primeiro: qual máquina e qual volume?

O agente verifica a conexão, o sistema operacional e o alvo antes de medir. A presença de macOS/Darwin não basta: uma sessão pode estar em outro Mac ou em uma VM. Se o contexto já comprovar o alvo, ele prossegue sem repetir a pergunta. Se faltar evidência, pede somente a identificação ou seleção necessária. Sem acesso confirmado, entrega orientação manual e identifica dados informados por você; não apresenta o disco de um servidor como se fosse o seu Mac.

Os exemplos com `$limpeza-armazenamento-mac` são do Codex; no Claude Code e Grok Build, use `/limpeza-armazenamento-mac`, conforme o [guia de instalação](instalacao.md).

## O agente pergunta menos porque investiga primeiro

Fatos verificáveis — espaço, caminhos, datas e tamanho — vêm das ferramentas. Decisões — o que preservar, onde copiar e o que excluir — dependem de você. Uma pergunta deve mudar a próxima ação, conter uma recomendação fundamentada e mostrar alternativas compreensíveis.

Você pode selecionar uma opção, responder com o número correspondente, pedir explicação ou adiar. Um número só autoriza uma ação quando a opção apresentada especifica claramente a operação e o conjunto afetado e as regras do host aceitam esse formato. Se o host exigir palavras específicas ou um controle de aprovação, o agente deve solicitar somente esse requisito adicional. Silêncio, opção pré-selecionada ou escolher “priorizar backups antigos” não autorizam exclusão.

## Autorizações distintas

| Etapa | Exemplo de autorização válida, após proposta concreta |
|---|---|
| Backup | “Aprovo criar o backup do lote A no destino que você listou.” |
| Movimentação | “Aprovo mover somente os arquivos listados no lote A para a quarentena indicada.” |
| Exclusão | “Aprovo excluir somente o lote A, com o backup validado apresentado.” |
| Lixeira | “Aprovo esvaziar o conjunto completo que foi inventariado e protegido.” |

Os nomes de lotes acima são exemplos de linguagem, não arquivos reais. A aprovação não se estende a novos candidatos encontrados depois. Se o lote mudar, o agente deve explicar e renovar apenas a decisão afetada.

## Entregáveis e critério de conclusão

O inventário deve mostrar caminho, tamanho, data, finalidade, cópias e limitações. O plano acrescenta ação, risco, ganho estimado e reversão. O relatório final distingue o que foi proposto, aprovado, tentado e confirmado. Não precisa inventar um arquivo de relatório: a conversa pode ser o entregável, salvo quando você pedir persistência.

Um registro de decisão útil tem: assunto, escolha, escopo, evidência e estado. O registro de exclusão tem timestamp, caminhos, tamanho, aprovação, backup e resultado. Dados sensíveis não devem aparecer em exemplos públicos.

Resultados válidos: diagnóstico sem remoção, execução parcial com pendências ou execução concluída e verificada. O delta de espaço é observado no mesmo volume e unidade; não se atribui toda variação à limpeza se houver downloads ou sincronização simultâneos.

## Execução sem interação

Uma tarefa headless ou em segundo plano pode usar uma autorização anterior precisa e ainda válida. A ausência de uma pessoa para responder não concede novas permissões. Se faltar decisão, backup válido ou autorização, o agente preserva os dados e registra uma pendência. Nem agendamento nem aprovação de agente revisor autorizam limpeza. Este pacote não cria agendamentos.

## Pausar e retomar

Diga “pare antes da próxima alteração”. O agente deve informar se há operação em andamento e preservar o estado seguro possível. Não interrompa à força cópias ou operações de aplicativo sem avaliar consequências. Para retomar, peça revisão do lote, estado das cópias e autorizações; o histórico é contexto, não prova de que o disco permaneceu igual.

## Glossário

- **Lote:** lista exata de caminhos submetidos à mesma ação.
- **Integridade:** evidência de que os bytes esperados foram preservados.
- **Recuperação:** capacidade de reconstruir ou usar os dados necessários.
- **Quarentena:** local temporário de retenção reversível; no mesmo volume, não libera espaço.
- **Ganho estimado:** potencial anterior à execução, não resultado garantido.
- **Pendência:** condição não satisfeita, com item preservado e próximo passo identificado.
