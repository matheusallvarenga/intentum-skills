# Pesquisa de licenciamento — proposta para decisão

Data da consulta: 30/09/2026. Estado histórico da pesquisa: **proposta**. A recomendação foi posteriormente aprovada em 30/09/2026; consulte a [decisão e implementação](reviews/licensing-2026-09-30.md). O texto normativo adotado está em LICENSE; esta pesquisa não o substitui. Orientação prática de projeto, não parecer jurídico.

## Recomendação

Adotar **Apache-2.0 para o conteúdo original publicado neste catálogo**, incluindo skills, scripts, plugins, documentação e diagramas que os acompanham. Preservar licenças e avisos específicos de materiais de terceiros. Manter procedimentos privados, dados de clientes e componentes comerciais exclusivos em repositórios privados separados.

Esta recomendação interpreta a intenção do mantenedor como ampliar adoção, colaboração e portabilidade entre agentes, com possibilidade de uso empresarial. Se a intenção incluir impedir revenda ou exigir a abertura de toda adaptação, a recomendação precisa mudar antes de publicar.

## Evidências consultadas

| Fonte primária | Observação | Implicação |
|---|---|---|
| [Anthropic Skills](https://github.com/anthropics/skills) | Muitas skills Apache-2.0; docx/pdf/pptx/xlsx têm termos source-available próprios | Um catálogo não autoriza copiar todos os componentes sob uma única licença |
| [Vercel Skills LICENSE](https://github.com/vercel-labs/skills/blob/main/LICENSE) | MIT, confirmado pela API de licenças do GitHub | Alternativa permissiva presente no ecossistema; licença da ferramenta não determina a de skills instaladas |
| [Hermes Agent LICENSE](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE) | MIT, confirmado pela API do GitHub | O host pode ter licença distinta dos recursos distribuídos para ele |
| [OpenAI Skills](https://github.com/openai/skills) | README direciona à licença dentro de cada skill; catálogo está marcado como deprecated e aponta para OpenAI Plugins | Conferir a licença na unidade distribuída e consultar exemplos atuais |
| [Discussão oficial MCP #1995](https://github.com/modelcontextprotocol/modelcontextprotocol/discussions/1995) | Anúncio de 19/12/2025: novas contribuições de código/especificação Apache-2.0, documentação CC-BY-4.0, legado MIT preservado | Exemplo de migração sem tratar contribuições anteriores como automaticamente relicenciadas |
| [Blog da equipe Shields.io](https://img.shields.io/blog/mit-apache-license) | Em 21/06/2026 anunciou licenciamento duplo MIT/Apache após CC0 | Há diferentes políticas válidas; não existe uma única escolha universal |
| [GitHub: uso de licenças](https://github.blog/open-source/open-source-license-usage-on-github-com/) | Amostra de 2015: MIT 44,69%, Apache 11,19% | Dado histórico; não é ranking atual de 2026 nem de skills |

A pesquisa encontrou recorrência de MIT e Apache-2.0, mas não estabeleceu um censo atual do universo de skills. Não usar estrelas, resultados de busca ou tamanho desta amostra como prova de participação de mercado ou efeito causal da licença na adoção.

## Comparação prática

| Critério | MIT | Apache-2.0 |
|---|---|---|
| Uso comercial e adaptações fechadas | Permitidos, cumpridas as condições | Permitidos, cumpridas as condições |
| Preservação de licença e avisos | Sim | Sim, com condições específicas de redistribuição |
| Concessão expressa de patentes | Não expressa no texto | Sim, limitada às reivindicações abrangidas pelas contribuições; não garante ausência de patentes de terceiros |
| Aviso em arquivos modificados | Sem exigência equivalente explícita | Exigido na redistribuição |
| Marcas | Não é autorização geral de marca | Exclusão expressa, com exceções de identificação da origem |
| Complexidade | Texto curto | Mais detalhada |

Fontes normativas: [MIT](https://choosealicense.com/licenses/mit/) e [Apache-2.0, seções 2–6](https://www.apache.org/licenses/LICENSE-2.0). As duas não exigem contribuição de melhorias ao projeto, pagamento, estrela ou destaque promocional. Apache não impede concorrentes de usar ou vender derivados. A concessão sobre versões já distribuídas não deve ser tratada como revogável por simples mudança futura de LICENSE.

## Por que uma licença principal inicialmente

Skills combinam instruções em Markdown, exemplos e código. Manter Apache-2.0 também nos documentos e diagramas originais que acompanham o pacote simplifica a distribuição de uma pasta isolada. O texto Apache inclui documentação e configuração na definição de fonte.

CC-BY-4.0 é uma opção futura para materiais editoriais independentes, com fronteiras explícitas. A [Creative Commons](https://creativecommons.org/faq/index.html) aceita seu uso em documentação, mas recomenda licenças próprias para software. Não aplicar CC automaticamente a todo Markdown: SKILL.md é parte funcional do pacote. Licença dupla MIT OR Apache-2.0 também é possível, porém permite escolher MIT e não assegura que todo redistribuidor siga as condições adicionais de Apache; não identificamos necessidade dessa complexidade inicial.

## Plano concreto, condicionado à escolha do mantenedor

1. Incluir o texto oficial Apache-2.0 sem alterações em LICENSE na raiz e nas unidades instaláveis que precisem funcionar separadamente.
2. Declarar escopo e exceções no README; registrar Apache-2.0 no catálogo e no campo license de SKILL.md. A [especificação Agent Skills](https://agentskills.io/specification) prevê esse campo.
3. Preservar autoria e avisos aplicáveis; usar NOTICE informativo se apropriado, sem inserir obrigações promocionais. Confirmar o titular real antes de atribuir direitos a uma pessoa jurídica.
4. Registrar materiais incorporados de terceiros, origem, versão/revisão, licença e avisos. Não relicenciar automaticamente skills de plugins instalados. Referência conceitual não equivale a autorização para copiar texto/código.
5. Esclarecer contribuições sob a licença aplicável ao componente e exigir que o contribuidor tenha direitos para enviá-las. Não introduzir cessão de direitos ou CLA sem necessidade definida.
6. Explicar que nomes/logos INTENTUM não autorizam alegar endosso ou distribuição oficial. A política de marca deve respeitar usos permitidos e não alterar o texto da licença.
7. Validar presença e coerência dos arquivos de licença, avisos e metadados antes de gerar pacotes; depois publicar e verificar CI.

Conteúdo público pode ser reutilizado comercialmente conforme a licença. Material que precise continuar exclusivo deve permanecer fora desse catálogo. A licença não torna públicos outros repositórios do InfinityOS, dados de clientes ou sistemas que apenas utilizem estes recursos.

## Decisão necessária

O mantenedor deve confirmar se aceita **uso comercial e derivados fechados por terceiros, preservadas as obrigações Apache-2.0**. A pesquisa recomenda essa opção; não a aplica. Licença, publicação inicial e execução remota do CI continuam pendentes neste momento.
