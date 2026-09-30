# Arquitetura do catálogo

## Unidades

Uma skill contém `SKILL.md`, `VERSION`, README e recursos que sustentem seu uso. O manifesto global contém slug, tipo, caminho, versão, descrição, licença e compatibilidade. Um plugin acrescenta integrações específicas e não deve ocultar permissões. Adaptadores explicam diferenças entre hosts; não duplique o procedimento principal em sete cópias divergentes.

```mermaid
flowchart TD
    catalog["catalog.json"] --> skills["Skills portáteis"]
    catalog --> plugins["Plugins futuros"]
    skills --> contract["SKILL.md: procedimento"]
    skills --> userDocs["README e guias"]
    skills --> assets["Referências e diagramas"]
    adapters["Adaptação por host"] --> contract
    checks["Validação local e CI"] --> catalog
    checks --> userDocs
```

## Primeira unidade

`skills/limpeza-armazenamento-mac` é a única skill inicialmente incluída. Não copiamos outras skills citadas na conversa; mecanismos de entrevista foram adaptados ao procedimento, sem dependência de um esquadrão ou dos arquivos privados dessas ferramentas.

## Versionamento

O esquema do catálogo começa em 1. A versão de cada unidade começa conforme seu próprio VERSION; não há versão global de produto única imposta. Diagramas têm IDs e versões independentes, ligados ao pacote pelo catálogo documental. Alterações em layouts não significam alteração de contrato operacional.

## Validação

O validador usa Python 3.9 ou superior e stdlib. Confere caminhos, duplicidade de slugs, arquivos necessários, versões, campos de catálogo, links locais e padrões de arquivos privados. Ele não executa limpeza, não acessa dados do usuário e não valida capacidades de provedores. YAML do workflow e metadados devem ser revisados; o script não é um parser YAML completo.
