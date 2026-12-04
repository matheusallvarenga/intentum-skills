# Catálogo de fluxos e diagramas

[Voltar ao início](../README.md) · [Contrato operacional](../SKILL.md)

Revisão documental de 29/10/2026 para a skill **1.0.1**. Cada desenho começa na versão **1.0.0**, independente da versão da skill. Estado: fontes locais portáteis, revisão inicial documental; sem execução de lote ou certificação representada pelo desenho.

## Inventário e delimitação

| ID | Versão | Estado | Escopo | Fonte portátil |
|---|---|---|---|---|
| AUL-F01 | 1.0.0 | Atual local; renderização pendente | Processo operacional e triagem | [Mermaid](../diagrams/AUL-F01-v1.0.0.mmd) |
| AUL-F02 | 1.0.0 | Atual local; renderização pendente | Contratos, revisão e gates | [Mermaid](../diagrams/AUL-F02-v1.0.0.mmd) |
| AUL-F03 | 1.0.0 | Atual local; renderização pendente | Retomada e manutenção | [Mermaid](../diagrams/AUL-F03-v1.0.0.mmd) |
| AUL-S01 | 1.0.0 | Atual local; renderização pendente | Sequência de delegação e arquivo | [Mermaid](../diagrams/AUL-S01-v1.0.0.mmd) |

Cada fonte `.mmd` e cada bloco abaixo tem delimitadores `BEGIN DIAGRAM <ID> v<versão>` e `END DIAGRAM <ID> v<versão>`. O ID identifica o assunto; a versão identifica aquela revisão. Os blocos são cópias das fontes locais, sem sincronização automática.

## Escopo e leitura

- **AUL-F01:** Caminho da fonte à entrega, com captura opcional, ASR local, derivados e conferência individual dos destinos.
- **AUL-F02:** Contrato por tentativa, pins observados pelo supervisor, revisão independente e estados de integridade, conteúdo e fidelidade.
- **AUL-F03:** Reconciliação de processos e efeitos antes de repetir; preservação de tentativas e invalidação da cadeia afetada.
- **AUL-S01:** Interação de usuário, orquestrador, ferramentas locais, produtor, revisor independente e cada destino.

Leia os fluxos de cima para baixo e a sequência de cima para baixo entre participantes. A seta indica dependência ou ação, não aprovação implícita. Ramos negativos preservam evidências e deixam pendência; timeout, silêncio e falta de recursos não resolvem achados. AUL-F01 resume a entrega; AUL-F02 detalha os gates e AUL-F03 rege novas tentativas. A sequência é um roteiro condicional: cada etapa só se aplica ao escopo solicitado e aos recursos realmente disponíveis.

## Fontes canônicas e limites

O [SKILL.md](../SKILL.md) é o contrato operacional. As referências de [orquestração](../references/orquestracao.md), [contratos e conclusão](../references/contratos-e-conclusao.md), [semântica e chunks](../references/semantica-e-chunks.md) e [terminal e recursos](../references/terminal-e-recursos.md) detalham as condições resumidas aqui. Em divergência, siga o contrato e registre a correção documental necessária; o desenho não amplia autorização.

As fontes preservam a cadeia mídia → áudio → ASR bruto → transcrição normalizada → derivados → revisões/destinos. Hashes e validação mecânica demonstram integridade no alcance examinado. Leitura textual, consenso entre modelos e saída de processo não comprovam fidelidade acústica. Registre separadamente quem percebeu o áudio, intervalos e nível de revisão. A conclusão técnica pode coexistir com rascunho anotado, achados e homologação acústica pendentes. Major/critical não se fecha por esgotamento de tentativas. Nada é excluído ou certificado automaticamente.

As mensagens do destino na sequência representam evidências observadas pelo orquestrador, não garantias de um provedor. Em Drive, nome/pasta sincronizada não prova objeto remoto; registre IDs, checksums e limites do método. Uma conferência em um destino não confirma os demais. Sem todos os destinos e etapas solicitados verificados, não declare o lote integralmente concluído.

Codex, Claude e Grok são opções de transporte/agente a descobrir e testar no host; CLIs de análise textual podem usar inferência remota. O diagrama não comprova disponibilidade, autenticação, isolamento ou equivalência entre hosts. ASR local e delegação textual são etapas distintas. Captura de portal e Drive são integrações assistidas, sem cliente universal embutido.

## Renderização e verificação desta revisão

As quatro fontes e seus blocos foram conferidos quanto a IDs, versões, delimitadores, igualdade textual e links locais. Em 29/10/2026 não foi encontrado `mmdc`, Mermaid ou Mermaid CLI nos caches npm e no runtime de dependências do Codex examinados. **Parse Mermaid e renderização visual não foram executados; versão de renderizador não disponível.** Não há SVG publicado nem alegação de revisão visual nesta revisão. Não foram instalados pacotes, enviados conteúdos a serviços ou criados quadros remotos.

Leitores com suporte a Mermaid, como o GitHub, podem renderizar os blocos abaixo. Essa capacidade não foi testada remotamente e não é evidência de execução operacional. Em leitores sem suporte, abra a fonte `.mmd` em um renderizador de sua escolha; qualquer instalação ou envio a serviço depende do escopo autorizado.

## Manutenção

Ao mudar contrato, recursos ou critérios de aceite, revise o trecho afetado e seus fluxos dependentes. Preserve revisões anteriores quando já houver uma versão registrada, crie a próxima fonte com ID e versão no nome, e atualize inventário, delimitadores, blocos e links. Registre a relação com a versão da skill sem presumir que as versões devem coincidir. Mudança de política exige revisão explícita.

Após editar, confira fontes/blocos/links, execute o validador do repositório e registre o alcance das verificações. Quando houver renderizador local disponível, registre versões e comandos, renderize sem upload, examine cada desenho e anote limitações; só então acrescente SVGs derivados. Não promova um teste de sintaxe a teste de comportamento. A manutenção é acionada por uso ou mudança, sem agenda automática.

## Fontes atuais

### AUL-F01 v1.0.0 — Processo operacional e triagem

<!-- BEGIN DIAGRAM AUL-F01 v1.0.0 -->
```mermaid
%% BEGIN DIAGRAM AUL-F01 v1.0.0
%% AUL-F01 v1.0.0 | 2026-10-29 | Contrato documental da skill 1.0.1
flowchart TD
    start(["Pedido e arquivos existentes"])
    scope["Confirmar aula, etapas, saídas e destinos; registrar autorizações"]
    ready{"Identidade e recursos confirmados?"}
    pending(["Preservar fonte e registrar bloqueio ou decisão pendente"])
    capture{"Captura solicitada e necessária?"}
    get["Captura autorizada; conferir arquivo final no disco"]
    media["Inventariar mídia, streams, duração e SHA-256; validar decodificação"]
    valid{"Mídia íntegra e identificada?"}
    steps{"Transcrição ou derivados solicitados?"}
    audio["Extrair sem sobrescrita; preservar áudio de arquivo e offsets"]
    asr["Descobrir motor e modelo locais; testar trecho; uma aula por vez"]
    available{"Runtime local funciona?"}
    raw["ASR local: salvar JSON bruto, parâmetros, versões e hash"]
    review["Registrar revisão real contra áudio e intervalos; sem escuta: rascunho"]
    derived{"Semântica ou chunks solicitados?"}
    know["Normalizar; gerar derivados com texto e segmentos rastreáveis"]
    gates["Aplicar AUL-F02: contratos, revisão independente e gates"]
    accepted{"Gates solicitados satisfeitos?"}
    draft["Delimitar rascunho técnico e achados abertos; não certificar"]
    archive["Copiar somente destinos autorizados, sem substituir; conferir cada um"]
    destinations{"Todas as etapas e destinos solicitados verificados?"}
    partial(["Entrega parcial: índice, evidências, pendências e próxima ação"])
    done(["Conclusão técnica no escopo; declaração acústica separada e fundamentada"])
    start --> scope --> ready
    ready -->|"Não"| pending
    ready -->|"Sim"| capture
    capture -->|"Sim"| get --> media
    capture -->|"Não: arquivo existente"| media
    media --> valid
    valid -->|"Não"| pending
    valid -->|"Sim"| steps
    steps -->|"Não"| archive
    steps -->|"Sim"| audio --> asr --> available
    available -->|"Não: sem baixar ou enviar áudio por fallback"| pending
    available -->|"Sim"| raw --> review --> derived
    derived -->|"Sim"| know --> gates
    derived -->|"Não"| gates
    gates --> accepted
    accepted -->|"Sim"| archive
    accepted -->|"Não"| draft
    draft -->|"Entrega anotada dentro do escopo autorizado"| archive
    archive --> destinations
    destinations -->|"Não"| partial
    destinations -->|"Sim"| done
%% END DIAGRAM AUL-F01 v1.0.0
```
<!-- END DIAGRAM AUL-F01 v1.0.0 -->

### AUL-F02 v1.0.0 — Contratos, revisão e gates

<!-- BEGIN DIAGRAM AUL-F02 v1.0.0 -->
```mermaid
%% BEGIN DIAGRAM AUL-F02 v1.0.0
%% AUL-F02 v1.0.0 | 2026-10-29 | Contrato documental da skill 1.0.1
flowchart TD
    start(["Etapa solicitada e escopo autorizado"])
    contract["Nova tentativa: contrato, inputs e dependências por hash; outputs exclusivos"]
    pin["Supervisor fixa contrato fora dos outputs; revisão usa artefato do produtor pinado"]
    dispatch["Agente nativo ou CLI disponível e autorizada; observar sessão ou processo real"]
    returned{"Retorno observável e interpretável?"}
    failure(["Preservar falha, timeout e efeitos; AUL-F03 antes de nova tentativa"])
    receipt["Guardar resposta bruta e recibo; supervisor fixa hash do processo CLI"]
    check["Verificar contrato, pins, artefatos, schema, findings e limitações"]
    mechanical{"Integridade mecânica válida?"}
    invalid(["Bloquear aceite; registrar evidência e nova tentativa sem editar histórico"])
    independent["Revisor independente recebe artefato/hash ou delta explícito; produtor não aprova conteúdo"]
    findings{"Achado grave atual ou resolução apenas autodeclarada?"}
    blocked["Gate de conteúdo aberto; preservar achados; falta de recurso não resolve"]
    correction{"Correção delimitada possível e autorizada?"}
    new["Nova versão e tentativa; invalidar derivados/revisões atingidos; revisar novo hash"]
    content["Registrar decisão de conteúdo separada: revisor, alcance e evidência"]
    acoustic{"Revisão perceptiva exigida foi realmente feita no alcance pedido?"}
    fidelity["Registrar nível: amostragem ou integral; intervalos, responsável e limites"]
    unverified["Fidelidade pendente; ASR, hash e consenso não certificam áudio"]
    result(["Parecer: estado técnico, gate de conteúdo e fidelidade separados"])
    start --> contract --> pin --> dispatch --> returned
    returned -->|"Não"| failure
    returned -->|"Sim"| receipt --> check --> mechanical
    mechanical -->|"Não"| invalid
    mechanical -->|"Sim: não é aceite de conteúdo"| independent --> findings
    findings -->|"Sim"| blocked --> correction
    correction -->|"Sim"| new --> contract
    correction -->|"Não"| result
    findings -->|"Não"| content --> acoustic
    acoustic -->|"Sim"| fidelity --> result
    acoustic -->|"Não ou não solicitada"| unverified --> result
%% END DIAGRAM AUL-F02 v1.0.0
```
<!-- END DIAGRAM AUL-F02 v1.0.0 -->

### AUL-F03 v1.0.0 — Retomada e manutenção

<!-- BEGIN DIAGRAM AUL-F03 v1.0.0 -->
```mermaid
%% BEGIN DIAGRAM AUL-F03 v1.0.0
%% AUL-F03 v1.0.0 | 2026-10-29 | Contrato documental da skill 1.0.1
flowchart TD
    start(["Retomada, interrupção ou mudança de versão/ferramenta"])
    inspect["Ler checkpoint; conferir processo real, logs, arquivos e efeitos externos"]
    active{"Processo ainda ativo?"}
    observe(["Observar ou aguardar conforme escopo; não redisparar"])
    reconcile["Reconciliar pins confiáveis, fonte, contratos e saídas atuais"]
    uncertain{"Escrita externa incerta?"}
    remote["Conferir conta, pasta e objeto no destino antes de repetir por outro canal"]
    confirmed{"Efeito confirmado?"}
    pending(["Preservar estado; registrar bloqueio e próxima ação"])
    changed{"Fonte, derivado, contrato ou ferramenta mudou?"}
    invalidate["Preservar histórico; invalidar cadeia afetada e delimitar nova versão"]
    reuse["Reutilizar somente etapas verificadas e ainda válidas"]
    authorized{"Próxima ação coberta por recursos e autorização?"}
    attempt["Nova pasta/ID para correção, timeout ou interrupção; não repinar histórico"]
    run["Executar etapa delimitada e AUL-F02; gravar checkpoint antes e depois"]
    review["Rever SKILL e referências; atualizar docs e diagramas quando contrato mudar"]
    verify["Validar estrutura, links, versões e cenários por host; registrar limites"]
    end(["Estado reconciliado e entrega explícita; manutenção futura sem agendamento automático"])
    start --> inspect --> active
    active -->|"Sim"| observe
    active -->|"Não"| reconcile --> uncertain
    uncertain -->|"Sim"| remote --> confirmed
    confirmed -->|"Não"| pending
    confirmed -->|"Sim"| changed
    uncertain -->|"Não"| changed
    changed -->|"Sim"| invalidate --> reuse
    changed -->|"Não"| reuse
    reuse --> authorized
    authorized -->|"Não"| pending
    authorized -->|"Sim"| attempt --> run --> review --> verify --> end
%% END DIAGRAM AUL-F03 v1.0.0
```
<!-- END DIAGRAM AUL-F03 v1.0.0 -->

### AUL-S01 v1.0.0 — Sequência de delegação e arquivo

<!-- BEGIN DIAGRAM AUL-S01 v1.0.0 -->
```mermaid
%% BEGIN DIAGRAM AUL-S01 v1.0.0
%% AUL-S01 v1.0.0 | 2026-10-29 | Contrato documental da skill 1.0.1
sequenceDiagram
    actor U as Usuário
    participant O as Orquestrador/supervisor
    participant L as Ferramentas locais
    participant P as Produtor agente/CLI
    participant R as Revisor independente
    participant D as Cada destino autorizado
    U->>O: Pedido, fonte, etapas e destinos autorizados
    O->>L: Inventariar, preservar mídia e hashes; capturar apenas se solicitado
    L-->>O: Arquivo final e evidência observada
    opt Transcrição solicitada e runtime local verificado
        O->>L: Extrair áudio e executar ASR com modelo local
        L-->>O: Áudio, JSON bruto, parâmetros e hashes
        O->>L: Normalizar e gerar chunks solicitados
        L-->>O: Texto, segmentos, referências e validação mecânica
    end
    opt Delegação solicitada e recurso autorizado disponível
        O->>O: Contrato, entradas mínimas e pins fora dos outputs
        O->>P: Tarefa delimitada; fonte somente leitura; saída exclusiva
        P-->>O: Artefatos e resposta bruta ou falha/timeout
        O->>O: Observar processo/job e conferir recibo, hashes e schema
        alt Falha, timeout ou retorno inválido
            O->>O: Preservar tentativa e reconciliar efeitos conforme AUL-F03
        else Retorno mecânico válido
            O->>R: Contrato de revisão do artefato/hash ou delta e dependências fixadas
            R-->>O: Parecer independente, findings, limites e evidências
            O->>O: Conferir cadeia e decidir conteúdo separadamente
        end
    end
    O->>O: Registrar nível real de escuta, incertezas e gates abertos
    Note over O,R: Major/critical não fecha por timeout, consenso ou falta de recurso
    loop Cada destino solicitado, com alcance da entrega delimitado
        O->>D: Copiar arquivos autorizados sem substituição silenciosa
        O->>D: Reabrir e conferir objeto/arquivos, bytes e hashes disponíveis
        D-->>O: Evidência daquele destino ou limite/falha observado
        O->>O: Registrar estado individual; um destino não confirma outro
    end
    O-->>U: Índice, estado técnico, revisão acústica e pendências separados
    Note over U,D: Originais preservados; limpeza separada; nenhuma certificação automática
%% END DIAGRAM AUL-S01 v1.0.0
```
<!-- END DIAGRAM AUL-S01 v1.0.0 -->

