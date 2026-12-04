# Contratos, manifesto e critérios de conclusão

Use com handoff.py ou stdout_task.py. Ambos verificam integridade mecânica; nenhuma saída desses scripts certifica o áudio ou aprova automaticamente o conteúdo.

## Cadeia de evidência

Mídia (SHA-256) → áudio derivado e comando/offset → ASR bruto (SHA-256) → JSON normalizado (source_sha256 do JSON bruto) → semântica/chunks (transcript_sha256 do normalizado) → revisões e destinos. Não confunda o hash bruto do ASR com o hash do WAV. Em mudança textual ou semântica, mantenha a versão anterior e fixe o novo hash/delta revisto.

Cada tarefa tem pasta exclusiva: contract.json, prompt.txt, outputs/ e dispatch/ quando houver CLI. O contrato versão 1 inclui:

| Campo | Regra |
|---|---|
| task_id, stage, executor, actor, goal | Identidade da tentativa e escopo concreto; actor é rótulo, não autenticação. |
| inputs | path, bytes, sha256 e role: source, reviewed ou reference. |
| dependencies | task_dir, contract_sha256, result_sha256 e process_sha256 para CLI. |
| output_dir, allowed_operations, timeout_seconds, max_dispatches | Saída exclusiva, operações delimitadas, prazo e um disparo por contrato. |

Em revisão, cada reviewed corresponde por hash a artefato de produtor pinado; producer_artifacts registra o elo. Pelo menos uma entrada reviewed é obrigatória. reference é apenas rubrica/contexto auxiliar. Dependências são reconferidas; não basta copiar uma aprovação antiga.

O supervisor registra o processo observado (task_id, contract_sha256, estado, returncode, pid e data) e fixa process_sha256 fora dos outputs. O executor não pode criar sua própria prova de execução. Registre também job/sessão de agente/CLI quando disponível. Hashes não provam identidade nem isolamento do sistema operacional.

## Parecer e recibo

O JSON retornado pelo executor e o recibo result.json são artefatos diferentes. O recibo contém:

- task_id, actor, contract_sha256, status=completed e exit_code=0 para retorno concluído;
- tools com nome/versão realmente observada;
- artifacts com path relativo a outputs, bytes e sha256; result.json não lista a si próprio;
- checks com status=pass e evidence apontando para artifacts existentes;
- findings e limitations explícitos.

Cada finding usa severity em critical/major/minor/info; status em open/resolved/waived; evidence, impact e recommendation não vazios. Preserve IDs, segmentos e demais campos. A resposta bruta fica arquivada. Em revisão, findings ausente é erro; não converta em lista vazia. Status ausente é open.

O transporte stdout conserva reported_status e reabre critical/major autodeclarado resolvido/dispensado. Objetos JSON conflitantes, inclusive aninhados, bloqueiam importação em vez de selecionar um parecer conveniente. Um finding válido e aberto pode ter recibo preservado e ainda assim falhar no gate.

O helper verify bloqueia recibo com major/critical inclusive resolved/waived autodeclarados; content_approved permanece false mesmo quando a checagem mecânica passa. Registre a decisão de conteúdo separadamente, com hash do artefato, identidade/job do revisor, achados tratados, evidência de resolução e alcance. Não repine ou edite recibos históricos para promover uma falha. Quando a fonte muda, prepare nova tentativa.

## Manifesto por aula

Não há gerenciador persistente de lotes/daemon embutido. O orquestrador mantém o manifesto no diretório autorizado e grava checkpoints antes/depois de tarefas longas. Use JSON e os campos abaixo; acrescente campos quando a etapa exigir:

| Grupo | Conteúdo mínimo |
|---|---|
| Identidade | Curso, módulo/aula, título confirmado, escopo integral ou trecho e offsets. |
| Fonte | Caminho/identificador sem tokens, bytes, duração, streams, SHA-256. |
| Derivados | Caminho, tipo, origem/hash, comando/parâmetros, bytes, SHA-256. |
| ASR | Motor, versão, modelo local, idioma, parâmetros, runtime e saída bruta. |
| Tarefas | Pasta/ID/tentativa, executor/job, pins de contrato/processo/resultado e estado observado. |
| Revisões | Artefato/hash ou delta, revisor, método, intervalos/segmentos examinados e limites. |
| Incertezas | ID, tempo/segmento, alternativas, gravidade, status e evidências; sem palavras inventadas. |
| Destinos | Conta/pasta ou caminho, arquivos/objetos, bytes/hashes e data/método de conferência separados por destino. |
| Entrega | Índice, estado técnico, nível de revisão, gate de fidelidade, pendências e próxima ação. |

Em destino remoto, grave o ID real e checksum quando disponível; se só houver nome/tamanho, registre verificação parcial. Não guarde cookies, tokens, segredos ou URLs assinadas.

## Estados e aceitação

Estados de etapa: pendente → em andamento → verificado; falhou, bloqueado, interrompido e não solicitado são distintos. Estados de tarefa: preparada → em execução → devolvida → conferida mecanicamente → revisada quanto ao conteúdo → aceita. Exit code zero não pula as conferências.

| Nível da transcrição | Evidência necessária |
|---|---|
| gerada | ASR observado, fonte e parâmetros registrados; fidelidade não homologada. |
| revisada por amostragem | Confronto perceptivo real com áudio, intervalos e responsável registrados; não extrapolar ao restante. |
| revisada integralmente | Confronto perceptivo de toda a fala/linha do tempo no alcance declarado, com correções/inaudíveis registrados. |

Um segundo ASR ou leitura textual não muda o nível para revisão acústica. Certificação é uma declaração separada sustentada por evidência e pelo critério exigido pelo usuário, nunca um valor automático por consenso.

Duas conclusões independentes:
- **Skill/pacote técnico concluído:** ferramentas e exemplos funcionam no escopo documentado, contratos e destinos são verificáveis, testes/evidências registrados e limitações claras.
- **Aula homologada acusticamente:** depende da revisão real contra áudio. Pode continuar pendente depois da conclusão técnica da skill.

Uma entrega pode ser **rascunho técnico anotado**, com arquivos/destinos verificados e gate de fidelidade aberto. Identifique o alcance dessa entrega e os achados pendentes. Só chame um lote de integralmente concluído quando as etapas e destinos efetivamente solicitados estiverem verificados. Nunca feche major por falta de recurso ou esgotamento de tentativas.

## Retomada

1. Confira processo real, logs e efeitos antes de repetir. Falta de process.json não autoriza inventá-lo.
2. Reconcilie pins confiáveis com contratos, fontes e saídas atuais.
3. Reutilize só etapas verificadas e ainda válidas. Prepare nova pasta/ID para tentativa interrompida, timeout, entrada modificada ou correção.
4. Em escrita externa incerta, confirme o objeto no destino antes de repetir por outro canal.
5. Não apague marcadores, repine histórico nem faça upload/download duplicado para simular recuperação.

Use uma execução por contrato e correções dirigidas por evidência. Pare por sucesso comprovado, recurso/autorização faltante ou ausência de progresso; guarde o estado e próxima ação. Não há retomada automática de processos de modelo nem autenticação distribuída nesta versão.

No handoff direto, o verificador não reescreve o recibo nem aceita status grave resolvido pelo próprio executor. Preserve a tentativa bloqueada e obtenha uma nova revisão auditada em nova tarefa, vinculada ao artefato corrigido, com decisão de conteúdo separada. Não remova achados de um recibo histórico para reutilizá-lo como dependência aceita.
