# Segurança, privacidade e recuperação

[Voltar ao início](../README.md)

## Modelo de proteção

A skill impõe um procedimento conservador: diagnóstico somente leitura, escopo explícito, backup validado, autorização por ação e verificação posterior. Instruções de uma skill não são sandbox ou controle de acesso. As permissões técnicas do host e do macOS continuam valendo, e você deve revisar qualquer pedido de acesso ou mutação.

## Riscos e respostas

| Risco | Resposta esperada |
|---|---|
| Máquina ou volume incorreto | Confirmar a ligação entre ferramenta e alvo antes de medir; revalidar após reconexão |
| Ambiente sem acesso ao Mac | Oferecer orientação; não reportar workspace remoto como disco local |
| Execução sem interação | Reutilizar apenas autorização precisa válida; pendência nova bloqueia a etapa dependente |
| Única cópia útil | Preservar até existir cópia recuperável verificada |
| Dados em Library | Identificar aplicação, uso e dependências; não apagar diretórios inteiros |
| Pasta sincronizada | Verificar propagação da exclusão; considerar liberação da cópia local pelo serviço |
| Arquivo somente na nuvem | Não calcular hash ou compactar às cegas: a leitura pode iniciar download |
| Destino sem capacidade | Não criar cópia volumosa no disco cheio; propor destino adequado |
| Arquivo recente ou alterado | Destacar idade e reconferir antes da ação |
| Lixeira com itens antigos | Proteger e aprovar todo o conjunto; caso contrário, não esvaziar globalmente |
| Perfil/banco em uso | Verificar processos e consistência; coordenar fechamento quando necessário |
| Comando ou caminho inesperado | Interromper o item e explicar, sem alternativa destrutiva |

## O que prova um backup

Para um arquivo tar.gz confirmado, `tar -tzf` verifica sua leitura/listagem, mas não demonstra por si só restauração funcional, atualidade ou cobertura do lote. Verifique conteúdo, versão e integridade, e teste recuperação proporcional ao tipo de dado. Extrações devem ocorrer em destino autorizado, sem sobrescrever a origem. Hashes não comprovam que o aplicativo voltará a funcionar; perfis e bancos podem precisar de verificações funcionais.

Numa cópia comum, confira inventário, tamanhos e conteúdo por bytes ou hashes dos arquivos locais cobertos; informe cobertura parcial. ZIP exige ferramenta compatível com ZIP. Antes de qualquer nova escrita, revalide alvo, lote, destino montado e resolvido, capacidade, permissões e ausência de sobrescrita não autorizada.

Transferência iniciada, progresso, conclusão reportada, integridade e recuperação são estados diferentes. Não remova a origem por existir apenas um badge de conclusão. Mantenha manifestos, exports e instruções que sejam necessários à recuperação.

## Privacidade

O pacote público não inclui gravações de computador, contas, nomes de backups pessoais ou caminhos do autor. Não envie arquivos a serviços externos sem escolher e autorizar o destino. Metadados lidos pelo agente também podem conter informação sensível; o tratamento pelo provedor do agente depende da configuração e política desse serviço. Esta skill não promete processamento exclusivamente local nem coleta telemetria própria.

Antes de abrir issues, remova nomes de pessoas/clientes, e-mails, tokens, números de série e caminhos identificáveis. Nunca anexe `.env`, perfis completos, bancos pessoais, gravações ou backups reais a uma issue pública.

## Se algo der errado

Pare novas alterações, preserve backup, log e estado atual. Identifique exatamente a ação concluída e a que falhou. Se o item estiver na Lixeira e o original não tiver sido recriado, avalie a restauração pelo Finder; não sobrescreva arquivos novos. Se for necessário recuperar do backup, restaure primeiro em destino separado autorizado e valide o conteúdo antes de reintegrar. Não há garantia de recuperação após exclusão definitiva sem cópia válida.

Relate vulnerabilidades pelo canal privado que o repositório disponibilizar. Se não houver canal privado definido, solicite-o sem publicar dados ou instruções sensíveis de exploração. Este pacote não inventa e-mail de segurança nem prazo de resposta.
