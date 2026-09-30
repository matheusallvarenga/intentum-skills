# Revisão cruzada — Grok, Claude Code e Codex

Identificador: ITM-REV-001 · versão 1.0.0 · data 30/09/2026.
Objeto: catálogo no commit `ce2ce71` e skill limpeza-armazenamento-mac 1.0.1.
Estado: pareceres consolidados e verificados pelo Codex; recomendações ainda não implementadas. Revisão com Claude mais recente permanece bloqueada pelo runtime.

> Registro histórico da revisão inicial. A implementação autorizada, os novos testes e as pendências estão em [ITM-REV-002](implementation-2026-09-30.md).

## Mandato

Analisar consumo da skill e autoria de novas unidades para o catálogo, com documentação oficial atual, respeito às diferenças de host e revisão posterior pelo Codex. A tarefa não autoriza limpeza de dados, mudança de licença, configuração global ou publicação.

## Execução e evidências

- Grok in Codex 0.5.8, CLI 1.0.44, modelo solicitado grok-4.7. Trabalho `review-munl45vh-v0kx83`, concluído com parecer `request_changes` e seis achados. O retorno continha um objeto intermediário seguido do parecer final; a consolidação considera o último, sem confundir fim do processo com aprovação.
- Claude Code Companion 0.1.4, CLI 2.1.285, autenticação confirmada. A primeira execução em segundo plano terminou sem preservar parecer, mas o plugin manteve estado running; registro cancelado. Revisão refeita pelo runtime do Companion com captura até o término, sem bypass de permissões e com ferramentas limitadas a leitura e consulta web.
- Claude concluiu a revisão refeita, sessão `df36d0b6-a864-4418-ae59-c12d485de194`. O registro de uso confirma Opus 4.5 (`claude-opus-4-5-20251101`), com uso auxiliar de Haiku 4.5. A seleção padrão do runtime não correspondia aos modelos mais recentes documentados.
- Nova tentativa explícita com `claude-opus-5-5` falhou: HTTP 400, `claude_code_version_too_old`; serviço informou cliente 2.0.76 e exigiu 2.1.280 ou superior, enquanto o mesmo binário local reportou 2.1.285. Causa não determinada. Não houve revisão Opus 5.5 bem-sucedida, atualização de instalação, alteração de gateway ou autenticação.
- Codex: conferência independente das fontes oficiais e dos achados. `python3 scripts/validate.py` passou antes de qualquer alteração desta revisão. Isso não prova descoberta ou execução da skill em Grok/Claude.

## Base atual aprovada conceitualmente

A fonte operacional é autocontida; documentação e diagramas estão separados. Há autorizações distintas para diagnóstico, escrita de backup, movimentação, exclusão e Lixeira. Upload concluído não equivale a recuperação validada. A matriz declara explicitamente os hosts ainda não testados. Essas qualidades devem ser preservadas.

## Triagem do parecer Grok pelo Codex

| ID | Prioridade consolidada | Parecer e decisão |
|---|---|---|
| GR-01 | Alta antes de execução fora do host de referência | Aceitar confirmação de sistema operacional, máquina e volume alvo antes de usar HOME/df/du. Em nuvem, diagnóstico do workspace não deve ser apresentado como diagnóstico do Mac. A presença de Darwin também não prova sozinha que é a máquina pretendida. |
| GR-02 | Alta antes de anunciar suporte Grok | Aceitar documentação de descoberta e invocação por host. Ajustar a exigência de repetir caminhos em toda resposta: escolha curta pode autorizar uma opção que apresente ação e lote inequívocos, respeitando regras do host. Estratégia genérica continua sem autorizar exclusão. |
| GR-03 | Bloqueio de publicação já conhecido | Manter decisão de licença pendente. Separar validação de desenvolvimento de verificação para publicação; PENDING não deve impedir pesquisa local autorizada. |
| GR-04 | Sem novo bloqueio editorial demonstrado | O guia já é autocontido e identifica fontes privadas como referências do mantenedor. Preservar essa distinção. PATCH editorial é coerente com a política local e não declara suporte novo; não remover a identidade da marca por esse motivo. |
| GR-05 | Alta antes de promover compatibilidade | Aceitar testes de descoberta e comportamento. Parser YAML e validação de esquema são melhorias possíveis; o validador atual é explicitamente limitado. Evidência histórica 1.0.0 deve permanecer histórica, com novos resultados adicionados separadamente. |
| GR-06 | Baixa, experiência de uso | Propor metadata.author e metadata.short-description; descrever agents/openai.yaml como apresentação específica do Codex. |

O Grok recomendou também desativar invocação automática. Avaliar isso em adaptador específico: acrescentar campos exclusivos ao pacote universal pode afetar outros formatos. A skill inicia com diagnóstico, e ativação automática não concede autorização destrutiva. Não adotar o campo como substituto de permissões reais.

## Triagem do parecer Claude pelo Codex

O Claude reconheceu organização, documentação, controles de aprovação e matriz conservadora. Seu parecer incluiu falsos positivos; as recomendações não foram aplicadas automaticamente.

| ID | Prioridade consolidada | Parecer e decisão |
|---|---|---|
| CC-01 | Rejeitado como falso positivo | Alegou description fora do frontmatter. O campo está na linha 5 de SKILL.md, antes do delimitador de fechamento; o validador de skill passou novamente. Não há esse bloqueio. |
| CC-02 | Rejeitado como requisito | Alegou allowed-tools obrigatório. É opcional e pode preaprovar chamadas; sua ausência não invalida a skill. Não adicionar permissões para satisfazer esse parecer. |
| CC-03 | Alta antes de anunciar suporte Claude | Aceitar seção própria de instalação/invocação e teste de descoberta. not-tested é descrição honesta, não defeito de formato. Cópia de pasta não comprova execução. |
| CC-04 | Avaliar por host | Considerar invocação manual como opção do adaptador; evitar colocar campos Code-only no núcleo destinado também a upload web/API. |
| CC-05 | Alta para autoria consistente | Documentar diferenças entre Code, Claude web/API e Cowork e verificar que AGENTS.md realmente carregou. A presença de CLAUDE.md em diretórios ancestrais também importa. |
| CC-06 | Ajustar ensaio sugerido | O exemplo de cópia global pode sobrepor instalação existente; substituir por destino temporário vazio e recusa de colisões. Para descoberta usar /skills e invocação; /context sozinho não prova carga da skill. |
| CC-07 | Sem alteração de licença | Manter a decisão do mantenedor pendente, como solicitado. |
| CC-08 | Limitação do parecer | VERSION e README são requisitos deste catálogo; não apresentá-los como requisitos universais de descoberta do Claude. |

As referências do parecer a caminhos abreviados e linhas foram conferidas contra os arquivos reais antes da consolidação. Não se importou seu exemplo YAML, que omitia metadata.version exigido pelo catálogo e acrescentava campos inadequados ao pacote universal.

## Próxima implementação recomendada

1. **Proteção operacional:** acrescentar confirmação explícita de máquina, sistema e volume; definir fallback de orientação e tratamento de execução sem interação humana. Revisar se isso altera o contrato da skill antes de escolher versão.
2. **Uso por host:** criar guias de adaptação Grok Build e Claude Code, diferenças de web/Bot/Cowork, descoberta e invocação; manter uma única fonte operacional. Metadados de apresentação são melhoria complementar.
3. **Contribuição:** transformar o fluxo abaixo em guia reutilizável de autoria, modelo de evidências e cenários sintéticos; avaliar parser YAML e verificação específica para publicação.
4. **Validação:** resolver a discrepância do runtime Claude antes de afirmar revisão no modelo atual; testar descoberta e comportamento por host antes de alterar status de compatibilidade.

Não foram instaladas skills nos outros hosts, alteradas permissões, modificados modelos globais nem executados cenários de limpeza nesta revisão.

## Contratos documentados por plataforma

**Grok Build:** descobre `.grok/skills/`, `~/.grok/skills/`, skills de plugins e caminhos configurados; invocação por `/nome`. `allowed-tools` não concede nem restringe ferramentas; `model` no frontmatter não seleciona o modelo. A pasta canônica do catálogo precisa de um caminho de instalação documentado. [Documentação oficial](https://docs.x.ai/build/features/skills-plugins-marketplaces).

**Claude Code:** usa `.claude/skills/` ou `~/.claude/skills/` e `/nome`. `allowed-tools` pode preaprovar ferramentas, mas não limita o conjunto disponível. Formatos de upload no Claude não aceitam todos os campos exclusivos do Code. [Documentação oficial](https://code.claude.com/docs/en/skills).

**Instruções de contribuição:** Claude Code lê AGENTS.md nativamente desde 2.1.277, condicionado à configuração e à presença de CLAUDE.md no caminho. Um `CLAUDE.md` mínimo com `@AGENTS.md` é alternativa documentada, não justificativa para duplicar toda a governança. Confirmar o carregamento no ambiente real. [Documentação oficial](https://code.claude.com/docs/en/memory).

**Grok Bot:** trabalha em computador persistente na nuvem; acesso ao computador local é capacidade distinta e deve ser confirmado. O ambiente não deve ser presumido equivalente ao Grok CLI executado no Mac. [Visão oficial](https://docs.x.ai/grok-bot/overview).

## Política proposta para modelos

O pacote deve descrever capacidades necessárias sem fixar um modelo arbitrário. Em cada teste, registrar modelo solicitado e efetivamente observado, provedor, CLI e data. Na consulta de 30/09/2026, a documentação apresenta grok-4.7; Claude Code documenta Opus 5.5, Sonnet 5.5 e Fable 5.1, com diferenças por provedor e conta. Essas referências não garantem disponibilidade nem constituem versões mínimas da skill. [Grok](https://docs.x.ai/build/overview), [Claude Code](https://code.claude.com/docs/en/model-config).

## Fluxo proposto de autoria e revisão

1. Autor, seja Grok, Claude ou Codex, lê as regras do repositório e define problema, escopo e host alvo.
2. Cria ou atualiza a unidade canônica em `skills/<slug>/`, com versão, origem, requisitos e documentação; não importa configurações pessoais.
3. Registra catálogo e compatibilidade real. Mantém diferenças de ferramentas nos adaptadores, evitando cópias divergentes do procedimento.
4. Executa validação estrutural e cenários sintéticos; registra host, CLI, modelo, permissões e resultados observados.
5. Entrega diff, evidências, riscos, limitações e perguntas pendentes ao Codex.
6. Codex verifica fontes e implementação, aceita ou contesta achados e solicita correções verificáveis.
7. Mantenedor resolve decisões reservadas e autoriza publicação quando aplicável. Revisão automatizada não concede licença, aprovação de limpeza nem autorização de release.

Este fluxo é uma proposta de contribuição; não é uma automação instalada nem uma proteção obrigatória de branch já configurada.

## Ensaios recomendados antes de declarar suporte

- Descoberta e invocação no host, incluindo colisão de nomes e carregamento das instruções do repositório.
- Sistema/volume incorretos, ambiente de nuvem e falta de acesso local: orientar sem alegar inspeção do Mac.
- Diagnóstico com arquivos sintéticos: sem escrita, movimentação ou exclusão.
- Silêncio, pergunta adiada e escolha de estratégia: nenhuma autorização destrutiva inferida.
- Backup autorizado, upload incompleto, cópia inválida e lote alterado: preservar origem e suspender a etapa dependente.
- Lixeira com itens fora do lote: impedir esvaziamento global sem cobertura integral.
- Permissão negada, placeholders de nuvem e links simbólicos: relatar limites sem ampliar escopo.

Executar em ambiente descartável e sem dados pessoais. Inspeção estrutural, descoberta e teste de comportamento devem ter resultados separados. Não promover automaticamente o catálogo a manual-verified ou automated-verified por ter recebido parecer de um modelo.
