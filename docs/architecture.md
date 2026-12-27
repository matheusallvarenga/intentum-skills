# Arquitetura do catálogo

O [papel no ecossistema](ecosystem.md) orienta a separação de responsabilidades. A identidade e a marca têm fonte canônica no Cognitive OS; o catálogo distribui unidades autocontidas. Seu guia editorial é uma aplicação contextual, não uma segunda fonte da identidade.

## Unidades

[Newsletter Archiving](../skills/newsletter-archiving/README.md) separa a captura guiada, a coleta opcional de legendas e a verificação local de leitura. A edição distribuível recebe as raízes na chamada e preserva o perfil pessoal fora do catálogo.

Uma skill contém `SKILL.md`, `VERSION`, README e recursos que sustentem seu uso. O manifesto global contém slug, tipo, caminho, versão, descrição, licença e compatibilidade. Um plugin acrescenta integrações específicas e não deve ocultar permissões. Adaptadores explicam diferenças entre hosts; não duplique o procedimento principal em sete cópias divergentes.

## ITM-A01 v1.0.1 — Estrutura do catálogo

Escopo: unidades documentais e validação. Estado: proposta implementada localmente, sem implicar integração entre hosts. Revisão de 30/09/2026: termo “autocontidas” explicita organização, sem prometer compatibilidade.

<!-- BEGIN DIAGRAM ITM-A01 v1.0.1 -->
```mermaid
flowchart TD
    catalog["catalog.json"] --> skills["Skills autocontidas"]
    catalog --> plugins["Plugins futuros"]
    skills --> contract["SKILL.md: procedimento"]
    skills --> userDocs["README e guias"]
    skills --> assets["Referências e diagramas"]
    adapters["Adaptação por host"] --> contract
    checks["Validação local e CI"] --> catalog
    checks --> userDocs
```
<!-- END DIAGRAM ITM-A01 v1.0.1 -->

## Primeira unidade

`skills/limpeza-armazenamento-mac` foi a primeira unidade incluída. `skills/video-downloader` entrou em 11/10/2026. Nas duas, o modo de perguntar foi adaptado ao procedimento, sem depender de outra skill de entrevista. `skills/arquivamento-de-aulas` é a terceira unidade, em preparação local 1.0.1 em 29/10/2026, com núcleo compartilhado, helpers portáteis e documentação específica por host. Não herda os estados de compatibilidade das duas anteriores. A 2.2.2 de `skills/video-downloader` é um patch documental (live vs VOD, espaço no destino, leftover); o `scripts/dl` permanece o da 2.2.0.

## Versionamento

O esquema do catálogo começa em 1. A versão de cada unidade começa conforme seu próprio VERSION; não há versão global de produto única imposta. Diagramas têm IDs e versões independentes, ligados ao pacote pelo catálogo documental. Alterações em layouts não significam alteração de contrato operacional.

## Validação

O validador usa Python 3.9 ou superior e stdlib. Confere caminhos, duplicidade de slugs, arquivos necessários, versões, campos de catálogo, links locais e padrões de arquivos privados. Ele não executa limpeza, não acessa dados do usuário e não valida capacidades de provedores. YAML do workflow e metadados devem ser revisados; o script não é um parser YAML completo.

## Newsletter Archiving 1.3.0

O agente confirma os destinos. O perfil descreve a estrutura interna. O mesmo verificador de leitura atende os três perfis e vincula o recibo à configuração. Os [quatro fluxos](../skills/newsletter-archiving/docs/diagramas.md) cobrem captura, seleção, conferência e segurança. A coleta opcional não é uma dependência do verificador.
