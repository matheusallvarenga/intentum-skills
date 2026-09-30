# INTENTUM Skills

**Procedimentos claros para ampliar o trabalho com IA — com contexto, intenção e controle humano.**

Repositório de Matheus Allvarenga / INTENTUM para skills, plugins e recursos de operação, produtividade e desenvolvimento usados no INTENTUM InfinityOS e em iniciativas profissionais e pessoais.

A direção do projeto é apoiar Codex, ChatGPT, Claude, Claude Code, Grok, Grok Bot e Hermes. Isso é o escopo do catálogo, **não uma afirmação de compatibilidade já testada com todos eles**.

## Comece com uma skill

| Recurso | Finalidade | Estado |
|---|---|---|
| [Limpeza de armazenamento do Mac](skills/limpeza-armazenamento-mac/README.md) | Diagnóstico do disco, perguntas guiadas, backups e limpeza por lotes aprovados | v1.0.0; estrutura e instalação por cópia verificadas; sem teste destrutivo E2E |

> Use $limpeza-armazenamento-mac para diagnosticar meu armazenamento. Não mova nem exclua arquivos nesta etapa.

[Instalação da skill](skills/limpeza-armazenamento-mac/docs/instalacao.md) · [Diagramas](skills/limpeza-armazenamento-mac/docs/diagramas.md) · [Dúvidas](skills/limpeza-armazenamento-mac/docs/faq.md)

## Como o repositório está organizado

- [`skills/`](skills/): procedimentos autocontidos, documentação e referências próprias.
- [`plugins/`](plugins/README.md): pacotes de integração por host; nenhum plugin executável distribuído inicialmente.
- [`adapters/`](adapters/README.md): critérios de adaptação e matriz dos agentes; sem conectores implícitos.
- [`catalog.json`](catalog.json): inventário legível por máquina, com versões e evidências de compatibilidade.
- [`docs/`](docs/architecture.md): arquitetura, governança, releases e configuração do repositório.
- [`scripts/validate.py`](scripts/validate.py): validação local e de CI sem dependências Python externas.

## Princípios

Investigar antes de perguntar. Recomendar sem presumir consentimento. Declarar limites e incertezas. Reutilizar o que é portátil e adaptar ferramentas explicitamente. Não distribuir dados pessoais, segredos ou registros reais de operação.

Uma skill instrui o agente; não substitui permissões do host, sandbox ou aprovação de ações sensíveis. Instalar uma skill não autoriza suas operações. Leia seu escopo antes de usar.

## Para usuários e contribuidores

- [Compatibilidade por agente](adapters/README.md)
- [Governança e decisões](docs/governance.md)
- [Contribuir](CONTRIBUTING.md)
- [Segurança](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Abrir issue](https://github.com/matheusallvarenga/intentum-skills/issues)

## Apoie o projeto

Se um recurso ajudou você a trabalhar com mais clareza ou segurança, considere dar uma **estrela neste repositório**: [intentum-skills](https://github.com/matheusallvarenga/intentum-skills). Relatos de problemas, melhorias de documentação e exemplos anonimizados também são contribuições valiosas. O uso e o suporte não dependem de estrelas ou avaliações positivas.

## Licença

Decisão do mantenedor pendente. A visibilidade pública não deve ser apresentada como concessão de uma licença de reutilização. Não importamos skills/plugins de terceiros em lote; cada inclusão exige revisão de licença, origem e dados privados.
