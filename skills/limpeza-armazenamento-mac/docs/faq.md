# Perguntas frequentes e problemas

[Voltar ao início](../README.md)

**Preciso escrever muito?** Não. Informe o objetivo. O agente investiga e apresenta uma decisão por vez com opções quando necessário. Você pode pedir explicações antes de escolher.

**A skill apaga automaticamente?** Não. Diagnóstico não autoriza movimentação, upload, exclusão ou Lixeira. Não existe tarefa agendada no pacote.

**Quantos GB vou liberar?** Não existe promessa. Depende do conteúdo, de quais cópias podem ser preservadas e das ações aprovadas. Um diagnóstico pode concluir que nada é seguro remover.

**Por que pede backup para apagar um backup?** Porque o arquivo pode ser a única cópia útil. Uma cópia existente validada pode satisfazer a regra; não é preciso criar duplicatas indefinidamente.

**Por que a Lixeira não liberou espaço?** Mover para ela não é exclusão definitiva. Snapshots, atualizações e outras operações também podem afetar as medições. A skill mede e explica a incerteza em vez de declarar um ganho fictício.

**Por que df, du e Ajustes mostram números diferentes?** Medem aspectos diferentes e podem refletir momentos diferentes. Use o mesmo volume, ferramenta e unidade para comparar antes/depois; não some resultados sobrepostos. Erros de permissão também tornam medições parciais.

**Operation not permitted / Permission denied:** o diagnóstico deve registrar a área inacessível. Não significa tamanho zero. Avalie conceder acesso pelo mecanismo oficial do host/macOS apenas se o escopo exigir; não use sudo para contornar a restrição.

**O upload travou ou ficou incompleto:** preserve a origem, confira o estado no serviço e retome somente a transferência autorizada. Não conclua a limpeza sem validação.

**O disco não comporta o backup:** escolha outro destino com capacidade verificada ou retire o lote. A regra não deve ser dispensada por falta de espaço.

**Posso usar iCloud, OneDrive ou Drive?** Como destinos ou pastas sob análise, mediante ferramentas disponíveis e autorização. A sincronização pode propagar exclusões. Nenhum conector é instalado ou autenticado automaticamente.

**Funciona em Windows ou Linux?** O procedimento de decisão é reaproveitável, mas os comandos e conceitos de armazenamento foram escritos para macOS. Não execute os exemplos como se fossem suporte multiplataforma validado.

**O agente está em nuvem: consegue medir meu Mac?** Só com uma conexão autorizada e verificada ao Mac e ao volume corretos. `Darwin` ou `$HOME` sozinhos não provam isso. Sem acesso, o resultado é orientação manual, não diagnóstico local verificado.

**Pode executar sem eu estar presente?** Somente dentro de autorização anterior precisa e ainda válida, com condições revalidadas. Nova decisão ou autorização pendente interrompe a etapa dependente; silêncio não é consentimento.

**Qual modelo preciso usar?** O pacote não fixa modelo. Descoberta depende do host; comportamento precisa de testes com modelo solicitado e efetivamente observado registrados. Um modelo mais novo não comprova segurança nem acesso ao Mac.

**Funciona sem Figma ou Computer History?** Sim. São referências opcionais. O código Mermaid dos fluxos atuais está no pacote e os guias descrevem o processo em texto.

**O FigJam está inacessível?** Consulte o catálogo e as fontes em `diagrams/`. O mantenedor precisa conferir permissões de compartilhamento antes de divulgar o quadro publicamente; este pacote não altera a audiência do arquivo.

**A skill não aparece:** verifique pasta, nome, `SKILL.md` e diretório de descoberta do host. Abra nova conversa. Não instale várias cópias com o mesmo nome para tentar resolver.

**O agente insiste em perguntas já respondidas:** indique a decisão e o escopo anteriores. A regra é reutilizar aprovação válida, reabrindo apenas o que mudou. Reporte o caso com versão e trecho anonimizado.

**Uma resposta numérica aprova exclusão?** Somente se selecionar explicitamente uma opção que nomeie a exclusão e o lote concreto e as regras do host aceitarem esse formato. Palavras específicas ou controles de aprovação exigidos pelo host continuam obrigatórios. Escolher “opção recomendada” de forma genérica não amplia o escopo.

**Preciso dar estrela para usar ou obter suporte?** Não. É um apoio voluntário, solicitado apenas na documentação; não altera funcionalidades nem atendimento.
