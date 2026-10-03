# Catálogo de fluxos e diagramas

[Voltar ao início](../README.md)

Pacote 1.1.5, revisão documental de 02/10/2026. As versões de diagramas são independentes da versão do pacote. Os números históricos foram atribuídos retrospectivamente às revisões R1/R2, sem alegar releases publicadas.

## Navegação e limites

R4 é a revisão local atual: MAC-F01 v2.2.0, MAC-F02 v2.2.1, MAC-F03 v2.1.1 e MAC-S01 v1.2.0 representam o contrato vigente. Em 02/10/2026, a revisão local acrescentou bloqueio explícito de cobertura da Lixeira e orientação vertical na manutenção. Em 01/10/2026, foi possível ler a sequência R3, mas a tentativa seguinte de inspeção pelo MCP voltou a informar limite do plano Starter. Nenhuma edição remota foi concluída nesta rodada.

**R4 ainda não está no FigJam.** R3 está no quadro com delimitação incompleta, e os rótulos ATUAL de R2 continuam desatualizados. Use este catálogo para determinar a revisão vigente. As fontes históricas foram preservadas; títulos, versões e delimitadores dos blocos locais identificam cada desenho.

| ID | Versão | Status | Assunto | FigJam | Fonte portátil |
|---|---|---|---|---|---|
| MAC-F01 | 1.0.0 | Histórico R1 | Processo operacional e triagem | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-630) | [Mermaid](../diagrams/MAC-F01-v1.0.0.mmd) |
| MAC-F02 | 1.0.0 | Histórico R1 | Autorizações e segurança | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-633) | [Mermaid](../diagrams/MAC-F02-v1.0.0.mmd) |
| MAC-F03 | 1.0.0 | Histórico R1 | Manutenção e validação | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-636) | [Mermaid](../diagrams/MAC-F03-v1.0.0.mmd) |
| MAC-F01 | 2.0.0 | Histórico R2 | Processo operacional e triagem | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-639) | [Mermaid](../diagrams/MAC-F01-v2.0.0.mmd) |
| MAC-F02 | 2.0.0 | Histórico R2 | Autorizações e segurança | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-642) | [Mermaid](../diagrams/MAC-F02-v2.0.0.mmd) |
| MAC-F03 | 2.0.0 | Histórico R2 | Manutenção e validação | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-645) | [Mermaid](../diagrams/MAC-F03-v2.0.0.mmd) |
| MAC-S01 | 1.0.0 | Histórico R2 | Sequência de limpeza autorizada | [Abrir seção](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=11-648) | [Mermaid](../diagrams/MAC-S01-v1.0.0.mmd) |
| MAC-F01 | 2.1.0 | Histórico R3 | Processo com confirmação do alvo | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=13-631) | [Mermaid](../diagrams/MAC-F01-v2.1.0.mmd) |
| MAC-F02 | 2.1.0 | Histórico R3 | Autorizações e execução sem interação | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=14-744) | [Mermaid](../diagrams/MAC-F02-v2.1.0.mmd) |
| MAC-F03 | 2.1.0 | Histórico R3/R4 | Manutenção com ensaios por host | [Nó inicial; delimitação pendente](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=15-857) | [Mermaid](../diagrams/MAC-F03-v2.1.0.mmd) |
| MAC-S01 | 1.1.0 | Histórico R3 | Sequência com executor e Mac alvo | [Seção gerada](https://www.figma.com/board/9vks5g4Jz6U3VWx2XpEJrs?node-id=16-944) | [Mermaid](../diagrams/MAC-S01-v1.1.0.mmd) |
| MAC-F01 | 2.2.0 | Atual R4 local | Operação com referência ao gate de backup | Pendente | [Mermaid](../diagrams/MAC-F01-v2.2.0.mmd) |
| MAC-F02 | 2.2.0 | Histórico R4 local | Revalidação, formato e autorizações | Pendente | [Mermaid](../diagrams/MAC-F02-v2.2.0.mmd) |
| MAC-S01 | 1.2.0 | Atual R4 local | Cópia comum revalidada e exclusão separada | Pendente | [Mermaid](../diagrams/MAC-S01-v1.2.0.mmd) |
| MAC-F02 | 2.2.1 | Atual R4 local | Bloqueio explícito da Lixeira | Pendente | [Mermaid](../diagrams/MAC-F02-v2.2.1.mmd) |
| MAC-F03 | 2.1.1 | Atual R4 local | Manutenção em orientação vertical | Pendente | [Mermaid](../diagrams/MAC-F03-v2.1.1.mmd) |

## Escopo de cada desenho

- **MAC-F01:** caminho operacional e perguntas por dependência. Resume a preparação de backup; consulte MAC-F02 para os requisitos de ação.
- **MAC-F02:** condições de backup, autorização, capacidade, sincronização e Lixeira. Uma falha preserva o item; aprovação não substitui verificação.
- **MAC-F03:** revisão por uso ou mudança. Não descreve agendamento automático nem obriga nova aprovação para uma ação já autorizada.
- **MAC-S01:** interação entre usuário, agente, Mac e destino. Mostra somente o caminho de cópia comum local, com alvo confirmado, decisões resolvidas, backup novo validado e exclusão aprovada. Compactados seguem MAC-F02. As mensagens de verificação são ações do agente, não garantias oferecidas pelo destino. Se uma condição falhar, suspenda antes da escrita ou exclusão correspondente; o cenário não representa execução observada. Se a identidade do alvo não for comprovada, esse caminho não inicia. Adiar uma decisão bloqueante interrompe esse caminho. Lixeira global, erros e cópia existente são tratados pelos fluxos e pelo SKILL.md.

## Acesso e representação

A fonte de verdade operacional é [SKILL.md](../SKILL.md). FigJam e Mermaid são derivados e não se sincronizam sozinhos. As fontes dos seis fluxogramas foram reconstruídas dos nós e conectores lidos no quadro, preservando rótulos e relações; cores e coordenadas não fazem parte do Mermaid portátil. A sequência preserva o roteiro criado na conversa. Renderizadores podem omitir self-messages ou usar disposição diferente; consulte o texto da fonte se necessário. A extração de recuperação é uma validação feita pelo agente sobre a cópia, não uma promessa do provedor de armazenamento.

O acesso público ao quadro não foi habilitado nem testado anonimamente. Antes de publicar links, verifique a audiência desejada. GitHub ou outro leitor com Mermaid pode renderizar os blocos abaixo; em leitores sem suporte, abra o arquivo .mmd no visualizador de sua preferência. Nenhum serviço externo é necessário para ler os guias.

## Visualizações prontas para abrir

As quatro fontes atuais foram renderizadas localmente com Mermaid 11.12.0 e revisadas em 02/10/2026. Os SVGs abaixo são derivados estáticos; não exigem Mermaid instalado para leitura. Abra o tamanho original e amplie nos fluxos extensos, especialmente MAC-F02. A revisão local não comprova renderização idêntica no GitHub nem acabamento no FigJam.

| Desenho atual | Visualização independente |
|---|---|
| MAC-F01-v2.2.0 | [Abrir SVG](../diagrams/rendered/MAC-F01-v2.2.0.svg) |
| MAC-F02-v2.2.1 | [Abrir SVG](../diagrams/rendered/MAC-F02-v2.2.1.svg) |
| MAC-F03-v2.1.1 | [Abrir SVG](../diagrams/rendered/MAC-F03-v2.1.1.svg) |
| MAC-S01-v1.2.0 | [Abrir SVG](../diagrams/rendered/MAC-S01-v1.2.0.svg) |

## Fluxos atuais — R4 local

### MAC-F01 v2.2.0 — Processo operacional e alvo

<!-- BEGIN DIAGRAM MAC-F01 v2.2.0 -->
```mermaid
%% MAC-F01 v2.2.0 | R4 | 2026-10-01 | Visão operacional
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
    n4x295["Aplicar MAC-F02: revalidar e verificar backup autorizado"]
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
<!-- END DIAGRAM MAC-F01 v2.2.0 -->

### MAC-F02 v2.2.1 — Autorizações e segurança

<!-- BEGIN DIAGRAM MAC-F02 v2.2.1 -->
```mermaid
%% MAC-F02 v2.2.1 | R4 | 2026-10-02 | Autorizações e verificação de backup
flowchart TD
    batch(["Lote identificado"])
    target{"Máquina, conexão e volume confirmados?"}
    stop(["Preservar e registrar bloqueio"])
    inspect["Verificar uso, sincronização e risco"]
    known{"Risco compreendido?"}
    existing{"Cópia existente candidata?"}
    plan["Propor operação, conteúdo e destino"]
    approved{"Escritas e destino autorizados?"}
    pending(["Registrar pendência; silêncio não autoriza"])
    preflight["Revalidar alvo, lote, destino montado, resolução, capacidade, permissões e sobrescrita"]
    ready{"Condições atuais válidas?"}
    write["Executar somente escrita autorizada"]
    format{"Tipo e formato confirmados?"}
    identify["Identificar formato sem presumir tar.gz"]
    files["Cópia comum: inventário, tamanhos e bytes ou hashes locais"]
    archive["Compactado: ferramenta compatível; listar não comprova recuperação"]
    recovery["Conferir cobertura e recuperação; nova extração exige autorização e revalidação"]
    valid{"Backup válido cobre todo o lote?"}
    action{"Ação pretendida?"}
    copyDone(["Entregar cópia verificada e preservar origem"])
    trash["Inventariar e validar backup de todo o conjunto da Lixeira"]
    deleteApproved{"Ação exata e conjunto aprovados conforme host?"}
    recheck["Reconferir alvo, lote, uso e sincronização antes da ação"]
    unchanged{"Sem mudança material?"}
    execute["Executar apenas ação aprovada; registrar e medir"]
    batch --> target
    target -->|"Não"| stop
    target -->|"Sim"| inspect
    inspect --> known
    known -->|"Não"| stop
    known -->|"Sim"| existing
    existing -->|"Não"| plan
    plan --> approved
    approved -->|"Não"| pending
    approved -->|"Sim"| preflight
    preflight --> ready
    ready -->|"Não ou desconhecido"| stop
    ready -->|"Sim"| write
    write --> format
    existing -->|"Sim"| format
    format -->|"Desconhecido"| identify
    identify -->|"Identificado"| format
    identify -->|"Não confirmável"| stop
    format -->|"Cópia comum"| files
    format -->|"Compactado confirmado"| archive
    files --> recovery
    archive --> recovery
    recovery --> valid
    valid -->|"Não"| stop
    valid -->|"Sim"| action
    action -->|"Somente backup"| copyDone
    action -->|"Excluir origem"| deleteApproved
    action -->|"Esvaziar Lixeira"| trash
    trash --> trashCovered{"Todo o conjunto tem backup válido?"}
    trashCovered -->|"Não ou parcial"| stop
    trashCovered -->|"Sim"| deleteApproved
    deleteApproved -->|"Não"| pending
    deleteApproved -->|"Sim"| recheck
    recheck --> unchanged
    unchanged -->|"Não"| stop
    unchanged -->|"Sim"| execute
```
<!-- END DIAGRAM MAC-F02 v2.2.1 -->

### MAC-F03 v2.1.1 — Manutenção e validação

<!-- BEGIN DIAGRAM MAC-F03 v2.1.1 -->
```mermaid
%% MAC-F03 v2.1.1 | R4 | 2026-10-02 | Orientação vertical
flowchart TD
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
<!-- END DIAGRAM MAC-F03 v2.1.1 -->

### MAC-S01 v1.2.0 — Sequência com cópia revalidada

<!-- BEGIN DIAGRAM MAC-S01 v1.2.0 -->
```mermaid
%% MAC-S01 v1.2.0 | R4 | 2026-10-01 | Somente caminho com condições satisfeitas
sequenceDiagram
    title MAC-S01 v1.2.0 - Cópia comum nova e exclusão autorizada
    participant Usuario
    participant Agente
    participant MacAlvo
    participant Backup
    Usuario->>Agente: Pedir diagnóstico
    Agente->>MacAlvo: Confirmar máquina, conexão e volume
    MacAlvo-->>Agente: Alvo confirmado e inventário autorizado
    Agente->>Usuario: Resolver decisões e propor cópia
    Usuario-->>Agente: Autorizar operação, conteúdo e destino
    Agente->>MacAlvo: Revalidar alvo, lote e caminhos
    Agente->>Backup: Conferir montagem, resolução, capacidade e permissões
    Backup-->>Agente: Condições atuais válidas, sem sobrescrita
    Agente->>Backup: Criar somente a cópia autorizada
    Agente->>Backup: Comparar inventário e bytes ou hashes locais
    Backup-->>Agente: Evidências conferidas de integridade e recuperação
    Agente->>Usuario: Apresentar lote, riscos e pedir exclusão
    Usuario-->>Agente: Autorizar exclusão exata conforme host
    Agente->>MacAlvo: Revalidar alvo, lote e uso antes da ação aprovada
    Agente->>MacAlvo: Executar somente exclusão aprovada
    MacAlvo-->>Agente: Estado final e nova medição
    Agente-->>Usuario: Relatar execução, medição e pendências
```
<!-- END DIAGRAM MAC-S01 v1.2.0 -->

## Retomada do acabamento remoto

1. Quando o MCP estiver disponível, inventariar o quadro existente antes de criar novos nós.
2. Preservar R1/R2/R3 como histórico e corrigir seus rótulos; delimitar os três fluxogramas R3 sem seção.
3. Adicionar as quatro fontes atuais R4 a este mesmo quadro, com seções, título, ID, versão, data, escopo e estado. Marcar as versões anteriores como históricas.
4. Conferir conectores, ordem das mensagens, legibilidade e limites geométricos; atualizar links do catálogo somente com IDs retornados.
5. Registrar a revisão visual e verificar acesso da audiência antes de publicar. Não trocar de conta, conector ou plano para contornar o limite.
