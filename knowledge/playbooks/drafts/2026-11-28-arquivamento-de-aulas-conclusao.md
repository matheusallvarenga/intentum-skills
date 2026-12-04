# Arquivamento de aulas — Plano de Implementação

**Objetivo:** fechar os achados da auditoria da preparação 1.0.1, validar o pacote e entregar documentação e diff para decisão de publicação.

**Arquitetura:** manter a unidade autocontida em `skills/arquivamento-de-aulas`, com scripts locais e verificações determinísticas. Usar ambientes de ensaio isolados, contratos verificáveis e revisão independente; separar validação mecânica, comportamento dos agentes e homologação acústica.

**Dependências:** Python local, stdlib, ferramentas já instaladas e companions Claude/Grok disponíveis e autenticados. Referências: AGENTS.md, README.md, auditorias de 29/10 e regras locais de tooling.

Estado: proposto para aprovação; implementação não iniciada.

## Viabilidade observada em 28/11/2026

- `df -h` informou aproximadamente 25 GiB disponíveis no Mac e 25 GiB no ITM-128, montado em /Volumes/ITM-128.
- A unidade ocupa 316 KiB. O trabalho proposto não exige duplicar vídeos, baixar modelos ou retranscrever aulas.
- Reserva operacional proposta: até 2 GiB adicionais para cópias de trabalho, fixtures, logs e exportações. Medir novamente antes de executar; interromper expansão se ultrapassar esse orçamento.
- A árvore contém alterações anteriores ainda sem commit. Não usar reset, clean ou sobrescrever essas evidências.
- Espaço disponível permite o escopo proposto; não comprova autenticação atual, compatibilidade das CLIs ou disponibilidade de provedores.

## Escopo e limites

Inclui correções locais, testes, documentação, revisão independente via Claude/Grok e relatório final. A aprovação deste plano autoriza esses trabalhos e as chamadas textuais necessárias à revisão, sem envio de mídias privadas. Usar casos sintéticos nos cenários de falha e dados públicos do pacote nas revisões.

Não inclui instalação ou atualização de ferramentas, alterações globais de skills/configuração, exclusões, nova transcrição, homologação acústica BCS, acesso à KVM4, teste Hermes, commit, push, PR ou publicação. A instalação pessoal 1.0.0 e os originais ficam preservados. Preparar material de entrega não significa publicar.

## Task 1: Preservar e reproduzir a linha de base

**Arquivos:** unidade completa, arquivos raiz já modificados e auditorias em docs/reviews; evidências privadas em diretório novo sob ~/.local/share/arquivamento-de-aulas.

1. Ler README, contrato operacional e arquivos afetados; confirmar remote, branch, diff e arquivos não rastreados.
2. Criar snapshot privado do conteúdo relevante com manifesto SHA-256, incluindo arquivos novos; conferir leitura e hashes. Não incluir credenciais nem seguir symlinks para configurações pessoais.
3. Inventariar versões e executáveis sem instalar/importar motores ASR ou baixar recursos.
4. Reproduzir testes: `python3 -B -m unittest discover -s tests` e `python3 -B -m unittest discover -s skills/arquivamento-de-aulas/tests`.
5. Registrar resultados atuais, sem promover os 125 testes históricos a resultado desta rodada.

**Aceite:** linha de base reproduzida ou falhas diagnosticadas; snapshot permite recuperar alterações anteriores.

## Task 2: Confirmar host, volumes e disponibilidade dos arquivos

**Modificar:** scripts/aulas_local.py, SKILL.md e references/terminal-e-recursos.md dentro da unidade.
**Criar:** tests/test_aulas_local.py dentro da unidade, após conferir ausência de equivalente.

1. Condicionar inspeções à confirmação do host alvo; não tratar runtime remoto como computador do usuário.
2. Adicionar diagnóstico de destino que diferencie pasta existente de volume montado e confira identidade esperada usando recursos locais do sistema. Destinos locais comuns não precisam estar em dispositivo diferente.
3. Detectar placeholder/dataless por metadados antes de abrir conteúdo; estado desconhecido deve permanecer explícito. Não prometer detecção universal entre provedores.
4. Definir limites de tempo para sondagem e leitura; exigir autorização específica antes de hidratar arquivo indisponível.
5. Cobrir sucesso e falha com fixtures/mocks de metadados: volume ausente, identidade divergente, pasta local válida, placeholder, estado desconhecido e timeout. Não desmontar volume nem hidratar mídia real para testar.

**Aceite:** nenhuma leitura de conteúdo antes do controle de disponibilidade; nenhuma aprovação de volume baseada apenas em existência de diretório.

## Task 3: Fechar contratos de integridade e delegação

**Modificar:** scripts/handoff.py, scripts/stdout_task.py; references/orquestracao.md e references/contratos-e-conclusao.md; tests/test_handoff.py e tests/test_stdout_task.py.

1. Exigir algoritmo junto ao checksum remoto e comparar apenas algoritmos compatíveis; metadados isolados permanecem verificação parcial.
2. Vincular formato esperado e hash do prompt efetivo à evidência verificável antes do despacho, evitando dependência circular entre hashes do contrato e do prompt.
3. Verificar adulteração entre preparação, execução e auditoria com fixtures locais.
4. Usar identificadores relativos no conteúdo enviado ao provedor; manter mapeamento absoluto necessário somente no controle local. Conferir o payload efetivo, não só o template.
5. Aplicar a regra de fontes como dados em todas as rotas, preservando o bloqueio de achados graves e a distinção entre verificação mecânica e aprovação de conteúdo.

**Aceite:** alterações de prompt/formato detectadas; checksum sem algoritmo não aprova integridade; revisão textual não recebe caminhos pessoais desnecessários.

## Task 4: Consolidar documentação e estados

**Modificar:** SKILL.md, referências, docs/uso.md, docs/seguranca.md, docs/revisao.md, docs/compatibilidade.md, CHANGELOG.md e documentos raiz afetados.

1. Padronizar gerada/revisada/certificada e pendente/bloqueado com critérios verificáveis; manter escuta acústica separada.
2. Esclarecer modo offline e proibição de download implícito.
3. Separar estado atual de histórico de login/testes, eliminando ambiguidades sem apagar a proveniência das tentativas anteriores.
4. Atualizar diagramas se o fluxo mudar, com fontes e blocos sincronizados; só declarar renderização caso realmente executada.
5. Manter versão 1.0.1 enquanto preparação não publicada e atualizar catálogo apenas onde o conteúdo exigir; não criar tag ou release.

**Aceite:** instruções, scripts e auditoria descrevem o mesmo comportamento e os mesmos limites.

## Task 5: Ensaiar e revisar independentemente

**Verificar:** testes da unidade e raiz; layouts de projeto .agents/.claude/.grok; cenários AUL; companions atuais.

1. Rodar suítes e helpers em cópias isoladas com nomes contendo espaços, preservando os hashes das fontes.
2. Executar cenários locais de sucesso e falha das novas proteções, incluindo comandos reais de fixtures quando necessário; não usar mídia pessoal.
3. Conferir autenticação e disponibilidade atuais dos companions. Não reutilizar sucesso de outubro como prova atual nem contornar bloqueios de confiança.
4. Solicitar revisão independente ao Claude e ao Grok com ferramentas restritas, pacote público e resultados compactos; pedir achados concretos, evidências e distinção entre defeito e limite.
5. Corrigir achados confirmados e repetir somente as verificações afetadas; registrar também indisponibilidades. Se descoberta/invocação nativa puder ser ensaiada em escopo de projeto, verificar origem exata; caso contrário, manter não comprovada.

**Aceite:** nenhum achado grave aberto no escopo entregue; achados menores/limites explícitos. Sem ambas as revisões concluídas, não declarar revisão dupla aprovada.

## Task 6: Auditar e preparar entrega

**Criar/atualizar:** auditoria datada em docs/reviews, documento de preparação da release e pacote privado de evidências.

1. Exportar somente o conteúdo público pretendido para árvore limpa; preservar dados privados preexistentes e manter o scanner restritivo.
2. Rodar `python3 scripts/validate.py` e `python3 scripts/validate.py --publication` sobre a exportação limpa; conferir links, catálogo, licença e hashes.
3. Produzir ZIP privado com checksum e verificar leitura dos membros; não incluir logs pessoais no pacote público.
4. Apresentar diff, resultados atuais, matriz de compatibilidade, achados resolvidos/abertos e limites.
5. Apresentar decisão de prontidão e material para uma aprovação posterior de commit/PR/publicação.

**Aceite:** pacote reproduzível, auditoria rastreável e nenhum resultado anunciado sem evidência.

## Impacto, reversibilidade e estimativa

- Impacto: scripts e documentação da candidata no repositório; nenhuma substituição da instalação pessoal.
- Riscos: diferenças de sistemas/provedores na detecção de disponibilidade, mudança de flags/autenticação das CLIs e falsos positivos nas novas proteções. Cobrir explicitamente com testes e limites documentados.
- Reversibilidade: recuperar somente arquivos desta rodada a partir do snapshot verificado; preservar alterações anteriores e toda evidência de revisão. Não executar reset/clean ou exclusão em massa.
- Estimativa: 4–7 horas de trabalho, dependendo de disponibilidade das CLIs e de novos achados; não é garantia de duração.
- Ponto de parada: entrega local auditada para avaliação do usuário; publicação, Hermes e homologação acústica continuam decisões separadas.
