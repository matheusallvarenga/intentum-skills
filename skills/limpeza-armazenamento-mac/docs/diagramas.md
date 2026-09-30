# Catálogo de fluxos e diagramas

[Voltar ao início](../README.md)

Pacote 1.1.0, organizado em 30/09/2026. As versões de diagramas são independentes da versão do pacote. Os números históricos foram atribuídos retrospectivamente às revisões R1/R2, sem alegar releases publicadas.

## Navegação e limites

R3 é a revisão local atual. As quatro fontes abaixo incluem confirmação de alvo e evidências por host. O quadro FigJam recebeu R3, mas o limite de chamadas do plano Starter impediu finalizar a delimitação dos novos fluxos e atualizar os rótulos ATUAL dos desenhos R2. **Use o status deste catálogo; os rótulos R2 no quadro estão desatualizados.** As seções R1/R2 preservadas continuam delimitadas. Os novos links de fluxograma levam ao primeiro nó, não a uma seção finalizada. A sequência R3 possui seção gerada, ainda sem conferência visual final.

| ID | Versão | Status | Assunto | FigJam | Fonte portátil |
|---|---|---|---|---|---|
| MAC-F01 | 1.0.0 | Histórico R1 | Processo operacional e triagem | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-630) | [Mermaid](../diagrams/MAC-F01-v1.0.0.mmd) |
| MAC-F02 | 1.0.0 | Histórico R1 | Autorizações e segurança | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-633) | [Mermaid](../diagrams/MAC-F02-v1.0.0.mmd) |
| MAC-F03 | 1.0.0 | Histórico R1 | Manutenção e validação | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-636) | [Mermaid](../diagrams/MAC-F03-v1.0.0.mmd) |
| MAC-F01 | 2.0.0 | Histórico R2 | Processo operacional e triagem | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-639) | [Mermaid](../diagrams/MAC-F01-v2.0.0.mmd) |
| MAC-F02 | 2.0.0 | Histórico R2 | Autorizações e segurança | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-642) | [Mermaid](../diagrams/MAC-F02-v2.0.0.mmd) |
| MAC-F03 | 2.0.0 | Histórico R2 | Manutenção e validação | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-645) | [Mermaid](../diagrams/MAC-F03-v2.0.0.mmd) |
| MAC-S01 | 1.0.0 | Histórico R2 | Sequência de limpeza autorizada | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-648) | [Mermaid](../diagrams/MAC-S01-v1.0.0.mmd) |
| MAC-F01 | 2.1.0 | Atual R3 | Processo com confirmação do alvo | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=13-631) | [Mermaid](../diagrams/MAC-F01-v2.1.0.mmd) |
| MAC-F02 | 2.1.0 | Atual R3 | Autorizações e execução sem interação | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=14-744) | [Mermaid](../diagrams/MAC-F02-v2.1.0.mmd) |
| MAC-F03 | 2.1.0 | Atual R3 | Manutenção com ensaios por host | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=15-857) | [Mermaid](../diagrams/MAC-F03-v2.1.0.mmd) |
| MAC-S01 | 1.1.0 | Atual R3 | Sequência com executor e Mac alvo | [Seção gerada](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=16-944) | [Mermaid](../diagrams/MAC-S01-v1.1.0.mmd) |

## Escopo de cada desenho

- **MAC-F01:** caminho operacional e perguntas por dependência. Resume a preparação de backup; consulte MAC-F02 para os requisitos de ação.
- **MAC-F02:** condições de backup, autorização, capacidade, sincronização e Lixeira. Uma falha preserva o item; aprovação não substitui verificação.
- **MAC-F03:** revisão por uso ou mudança. Não descreve agendamento automático nem obriga nova aprovação para uma ação já autorizada.
- **MAC-S01:** interação entre usuário, agente, Mac e destino. Mostra somente o caminho com alvo confirmado, decisões resolvidas, backup novo validado e exclusão aprovada. Se a identidade do alvo não for comprovada, esse caminho não inicia. Adiar uma decisão bloqueante interrompe esse caminho. Lixeira global, erros e cópia existente são tratados pelos fluxos e pelo SKILL.md.

## Acesso e representação

A fonte de verdade operacional é [SKILL.md](../SKILL.md). FigJam e Mermaid são derivados e não se sincronizam sozinhos. As fontes dos seis fluxogramas foram reconstruídas dos nós e conectores lidos no quadro, preservando rótulos e relações; cores e coordenadas não fazem parte do Mermaid portátil. A sequência preserva o roteiro criado na conversa. Renderizadores podem omitir self-messages ou usar disposição diferente; consulte o texto da fonte se necessário. A extração de recuperação é uma validação feita pelo agente sobre a cópia, não uma promessa do provedor de armazenamento.

O acesso público ao quadro não foi habilitado nem testado anonimamente. Antes de publicar links, verifique a audiência desejada. GitHub ou outro leitor com Mermaid pode renderizar os blocos abaixo; em leitores sem suporte, abra o arquivo .mmd no visualizador de sua preferência. Nenhum serviço externo é necessário para ler os guias.

## Fluxos atuais — R3

### MAC-F01 v2.1.0 — Processo operacional e alvo

<!-- BEGIN DIAGRAM MAC-F01 v2.1.0 -->
```mermaid
flowchart TD
    n4x262(["Pedido do usuário"])
    n4x265["Ler contexto e autorizações"]
    n4x268["Medir e investigar fatos"]
    n4x271{"Decisão relevante pendente?"}
    n4x274["Uma pergunta com opções"]
    n4x277{"Resposta explícita recebida?"}
    n4x280(["Aguardar sem presumir aprovação"])
    n4x283["Registrar escolha e escopo"]
    n4x286["Apresentar lote e riscos"]
    n4x289{"Somente diagnóstico?"}
    n4x292(["Entregar inventário e plano"])
    n4x295["Validar ou preparar backup autorizado"]
    n4x298{"Backup válido e exclusão aprovada?"}
    n4x301(["Preservar item e relatar"])
    n4x304["Reconferir lote e uso"]
    n4x307{"Escopo permanece válido?"}
    n4x310["Executar somente o aprovado"]
    n4x313["Registrar e medir novamente"]
    n4x316(["Relatório e decisões pendentes"])
    n4x262 --> n4x265
    n4x265 --> hostCheck["Verificar máquina, macOS e volume alvo"]
    hostCheck --> hostKnown{"Alvo confirmado por evidências?"}
    hostKnown -->|"Não"| guidance["Orientar e registrar limite sem medir o Mac"]
    hostKnown -->|"Sim"| n4x268
    n4x268 --> n4x271
    n4x271 -->|"Sim"| n4x274
    n4x274 --> n4x277
    n4x277 -->|"Não"| n4x280
    n4x277 -->|"Sim"| n4x283
    n4x283 --> n4x268
    n4x271 -->|"Não"| n4x286
    n4x286 --> n4x289
    n4x289 -->|"Sim"| n4x292
    n4x289 -->|"Não"| n4x295
    n4x295 --> n4x298
    n4x298 -->|"Não"| n4x301
    n4x298 -->|"Sim"| n4x304
    n4x304 --> n4x307
    n4x307 -->|"Não"| n4x301
    n4x307 -->|"Sim"| n4x310
    n4x310 --> n4x313
    n4x313 --> n4x316
```
<!-- END DIAGRAM MAC-F01 v2.1.0 -->

### MAC-F02 v2.1.0 — Autorizações e segurança

<!-- BEGIN DIAGRAM MAC-F02 v2.1.0 -->
```mermaid
flowchart TD
    n5x360(["Lote identificado"])
    n5x363["Verificar uso e sincronização"]
    n5x366{"Risco compreendido?"}
    n5x369(["Preservar e investigar"])
    n5x372{"Cópia existente suficiente?"}
    n5x375["Propor backup e destino"]
    n5x378{"Escritas e destino autorizados?"}
    n5x381(["Registrar pendência; sem interação, não presumir consentimento"])
    n5x384{"Capacidade suficiente?"}
    n5x387["Criar ou transferir backup"]
    n5x390["Verificar integridade e recuperação"]
    n5x393{"Backup validado?"}
    n5x396{"Esvaziar Lixeira?"}
    n5x399["Inventariar e proteger todo conteúdo"]
    n5x402{"Ação e conjunto aprovados?"}
    n5x405["Reconferir escopo antes da ação"]
    n5x408{"Sem mudança material?"}
    n5x411["Executar e registrar resultado"]
    n5x360 --> targetCheck{"Máquina e volume confirmados?"}
    targetCheck -->|"Não"| n5x369
    targetCheck -->|"Sim"| n5x363
    n5x363 --> n5x366
    n5x366 -->|"Não"| n5x369
    n5x366 -->|"Sim"| n5x372
    n5x372 -->|"Não"| n5x375
    n5x375 --> n5x378
    n5x378 -->|"Não"| n5x381
    n5x378 -->|"Sim"| n5x384
    n5x384 -->|"Não"| n5x369
    n5x384 -->|"Sim"| n5x387
    n5x372 -->|"Sim"| n5x390
    n5x387 --> n5x390
    n5x390 --> n5x393
    n5x393 -->|"Não"| n5x369
    n5x393 -->|"Sim"| n5x396
    n5x396 -->|"Sim"| n5x399
    n5x399 --> n5x402
    n5x396 -->|"Não"| n5x402
    n5x402 -->|"Não"| n5x381
    n5x402 -->|"Sim"| n5x405
    n5x405 --> n5x408
    n5x408 -->|"Não"| n5x369
    n5x408 -->|"Sim"| n5x411
```
<!-- END DIAGRAM MAC-F02 v2.1.0 -->

### MAC-F03 v2.1.0 — Manutenção e validação

<!-- BEGIN DIAGRAM MAC-F03 v2.1.0 -->
```mermaid
flowchart LR
    n6x465(["Nova execução ou mudança"])
    n6x468{"Qual mudança?"}
    n6x471["Confirmar máquina e volume; atualizar fatos"]
    n6x474["Revalidar decisões e autorizações"]
    n6x477(["Executar protocolo guiado"])
    n6x480["Revisar trecho afetado"]
    n6x483["Propor correção delimitada"]
    n6x486{"Edição autorizada?"}
    n6x489(["Registrar pendência"])
    n6x492["Atualizar skill principal"]
    n6x495["Validar estrutura"]
    n6x498["Revisar cenários de segurança"]
    n6x501{"Regras coerentes?"}
    n6x504["Atualizar diagramas autorizados"]
    n6x507(["Revisão pronta para uso"])
    n6x465 --> n6x468
    n6x468 -->|"Nova execução"| n6x471
    n6x471 --> n6x474
    n6x474 --> n6x477
    n6x468 -->|"Ferramentas ou política"| n6x480
    n6x468 -->|"Falha de comportamento"| n6x480
    n6x480 --> n6x483
    n6x483 --> n6x486
    n6x486 -->|"Não"| n6x489
    n6x486 -->|"Sim"| n6x492
    n6x492 --> n6x495
    n6x495 --> hostTests["Ensaiar descoberta e cenários sintéticos por host"]
    hostTests --> evidence["Registrar modelo, CLI, permissões e limites"]
    evidence --> n6x498
    n6x498 --> n6x501
    n6x501 -->|"Não"| n6x480
    n6x501 -->|"Sim"| n6x504
    n6x504 --> n6x507
```
<!-- END DIAGRAM MAC-F03 v2.1.0 -->

### MAC-S01 v1.1.0 — Sequência com alvo confirmado

<!-- BEGIN DIAGRAM MAC-S01 v1.1.0 -->
```mermaid
sequenceDiagram
    title MAC-S01 v1.1.0 - Alvo confirmado, backup novo e exclusão autorizada
    participant Usuario
    participant Agente
    participant Host
    participant MacAlvo
    participant Backup
    Usuario->>Agente: Pedir diagnóstico
    Agente->>Host: Verificar runtime e máquina
    Host-->>Agente: Evidências do Mac e volume alvo
    Agente->>MacAlvo: Medir somente o alvo confirmado
    MacAlvo-->>Agente: Inventário e limitações
    Agente->>Usuario: Resolver decisões e propor backup
    Usuario-->>Agente: Autorizar conteúdo e destino
    Agente->>Backup: Criar cópia autorizada
    Agente->>Backup: Validar integridade e recuperação
    Backup-->>Agente: Evidências de recuperação
    Agente->>Usuario: Apresentar lote e exclusão
    Usuario-->>Agente: Aprovar ação e lote
    Agente->>MacAlvo: Reconferir alvo, lote e uso
    Agente->>MacAlvo: Executar somente ação aprovada
    MacAlvo-->>Agente: Estado final e medição
    Agente-->>Usuario: Resultado e pendências
```
<!-- END DIAGRAM MAC-S01 v1.1.0 -->
