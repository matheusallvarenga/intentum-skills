# INTENTUM™ Skills

**Intenção clara. Execução orientada. Resultados verificáveis.**

Catálogo da INTENTUM™ para transformar objetivos em procedimentos de trabalho com IA. Cada skill reúne instruções reutilizáveis, critérios de decisão e formas de verificar a entrega. O usuário mantém o governo das ações sobre seus dados e sistemas.

Criado e mantido por **Matheus Allvarenga**, o repositório reúne recursos para o INTENTUM InfinityOS e para iniciativas profissionais e pessoais. A estrutura contempla skills, plugins e adaptações por agente; o inventário abaixo mostra o que já está disponível.

A expansão prevista contempla Codex, ChatGPT, Claude, Claude Code, Grok, Grok Bot e Hermes. Consulte a [matriz de compatibilidade](adapters/README.md) para distinguir o que foi verificado do que ainda precisa de adaptação e teste.

## Clareza → Conhecimento → Atitude

A sequência do Método ITM™ orienta a experiência deste catálogo:

| Etapa | O que fazer aqui | Evidência esperada |
|---|---|---|
| Clareza | Escolher o objetivo e conferir o escopo da skill | Problema, limites e decisões identificados |
| Conhecimento | Entender requisitos, riscos e procedimento | Instruções acessíveis e critérios de verificação |
| Atitude | Executar o próximo passo autorizado e revisar o resultado | Entrega registrada, limites e pendências explícitos |

Essa organização é uma aplicação editorial ao catálogo. Cada procedimento mantém suas próprias verificações de segurança.

## Comece com uma skill

| Recurso | Finalidade | Estado |
|---|---|---|
| [Limpeza de armazenamento do Mac](skills/limpeza-armazenamento-mac/README.md) | Diagnóstico do disco, perguntas guiadas, backups e limpeza por lotes aprovados | v1.1.5; estrutura e instalação por cópia verificadas; sem teste destrutivo E2E |
| [Video Downloader](skills/video-downloader/README.md) | Download público com pergunta só quando falta link, modo ou pasta | v2.2.2; tag `video-downloader-v2.2.2`; Claude Code com verificação manual estreita em 12/10/2026 |
| [Arquivamento de aulas](skills/arquivamento-de-aulas/README.md) | Mídia preservada, transcrição local, semântica, chunks e arquivo por destinos conferidos | v1.0.1; preparação local, evidências e limites por host na documentação |
| [Newsletter Archiving](skills/newsletter-archiving/README.md) | Notas no Obsidian, PDFs, recursos e transcrições com perfis Universal, InfinityOS e Personalizado | [v1.3.0](https://github.com/matheusallvarenga/intentum-skills/releases/tag/newsletter-archiving-v1.3.0) · [Testes em oito clientes e limites](skills/newsletter-archiving/docs/compatibilidade.md) |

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
- [Autoria e revisão por agentes](docs/authoring.md)
- [Validação e testes](docs/validation.md)
- [Governança e decisões](docs/governance.md)
- [Papel no ecossistema INTENTUM](docs/ecosystem.md)
- [Comunicação e critérios editoriais](docs/brand-application.md)
- [Contribuir](CONTRIBUTING.md)
- [Segurança](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Abrir issue](https://github.com/matheusallvarenga/intentum-skills/issues)

## Apoie o projeto

Usou uma skill e conseguiu avançar? Conte o que funcionou e o que precisa melhorar. Você também pode dar uma **estrela no [intentum-skills](https://github.com/matheusallvarenga/intentum-skills)** para ajudar outras pessoas a encontrar o catálogo. O uso e o suporte não dependem de estrelas ou avaliações positivas.

## Licença

O conteúdo original deste catálogo é distribuído sob [Apache-2.0](LICENSE), com titularidade declarada de Matheus Allvarenga e [avisos de autoria](NOTICE). A licença permite uso comercial e derivados fechados, cumpridas suas condições; não concede endosso nem autorização geral de uso da marca INTENTUM. Materiais de terceiros preservam termos e avisos próprios. A inclusão de novos recursos exige revisão de origem, licença e dados privados. A adoção da licença não significa que uma release já foi publicada.
