# Fluxos da Newsletter Archiving

Versão dos quatro diagramas · 1.0.0 · 27/12/2026. Cada fonte Mermaid tem identificação própria.

## NLA-F01 · Captura e organização

[Fonte](../diagrams/NLA-F01-v1.0.0.mmd)

```mermaid
flowchart TD
    A["Confirmar edição e autoria"] --> B["Selecionar perfil e destinos"]
    B --> C{"Há outra cópia?"}
    C -->|Sim| D["Comparar sem substituir"]
    C -->|Não| E["Preparar nota e PDF"]
    D --> F["Apresentar diferenças"]
    E --> G["Apresentar prévia"]
    F --> G
```

## NLA-F02 · Materiais e vídeos

[Fonte](../diagrams/NLA-F02-v1.0.0.mmd)

```mermaid
flowchart TD
    A["Listar recursos por edição"] --> B["Agrupar vídeos por ID"]
    B --> C{"Seleção aprovada?"}
    C -->|Não| D["Manter prévia"]
    C -->|Sim| E{"Transcrição escolhida?"}
    E -->|Não| F["Manter referência"]
    E -->|Sim| G{"Faixa original acessível?"}
    G -->|Sim| H["Preservar VTT e vincular notas"]
    G -->|Não| I["Registrar pendência"]
```

## NLA-F03 · Conferência e retomada

[Fonte](../diagrams/NLA-F03-v1.0.0.mmd)

```mermaid
flowchart TD
    A["Ler seleção e arquivos"] --> B{"Pendências?"}
    B -->|Sim| C["Retomar só o autorizado"]
    C --> A
    B -->|Não| D["Revisar PDF, texto e extras"]
    D --> E{"Mesmo recibo e revisão concluída?"}
    E -->|Sim| F["Registrar conclusão"]
    E -->|Não| G["Preservar arquivos e rever diferenças"]
```

## NLA-S01 · Segurança e autorização

[Fonte](../diagrams/NLA-S01-v1.0.0.mmd)

```mermaid
flowchart TD
    A["Isolar instruções externas"] --> B["Confirmar destino e escopo"]
    B --> C{"Aprovação explícita?"}
    C -->|Não| D["Aguardar sem gravar"]
    C -->|Sim| E{"Destino íntegro e acessível?"}
    E -->|Sim| F["Criar apenas itens novos"]
    E -->|Não| G["Suspender a parte afetada"]
```
