# Changelog do repositório

## Newsletter Archiving 1.3.0 · 28/12/2026

- Oito clientes concluíram os 101 testes sintéticos por caminho explícito com a mesma assinatura operacional. A revisão visual cobriu quatro larguras do guia e os quatro diagramas.
- V15 confere a montagem do disco também para subpastas em `/Volumes`. Quatro testes novos simulam os limites dessa verificação.
- Três perfis, modelos portáteis, validação dos mapas e novos recibos.
- Guia HTML offline, quatro diagramas, documentação por cliente e testes isolados de CI.
- [Notas da versão](docs/releases/newsletter-archiving-v1.3.0.md) e [pacote com SHA-256](https://github.com/matheusallvarenga/intentum-skills/releases/tag/newsletter-archiving-v1.3.0).

## Newsletter Archiving 1.2.1 · 26/12/2026

- Novo [diagnóstico de acesso](skills/newsletter-archiving/docs/diagnostico.md) para distinguir descoberta, leitura da instalação e execução dos testes.
- Quatro novos cenários sintéticos. O formato de recibo permanece em 1.2.

## Newsletter Archiving 1.2.0 · 26/12/2026

- Nova unidade para arquivar newsletters no Obsidian, preservar o PDF e conferir os materiais autorizados.
- Coleta opcional de legendas WebVTT e transcrições com vínculos recíprocos.
- Verificador local de leitura. O pacote exige raízes explícitas e inclui [testes e limitações por cliente](skills/newsletter-archiving/docs/compatibilidade.md).

## Arquivamento de aulas 1.0.1 — 2026-10-29 — preparação local

- Claude Code Companion autenticado: sete casos textuais e fonte explícita conferidos com claude-opus-5-5; novas ressalvas documentadas, pendentes antes da publicação. Sem ASR/E2E ou invocação nativa comprovados.

- Ensaio complementar Grok via companion: carga explícita e sete casos textuais; Claude Companion bloqueado por ausência de login. Evidências e limites documentados, sem promover descoberta automática ou E2E.

- Nova unidade autocontida, derivada da versão local 1.0.0 com testes antecedentes preservados e correções de supervisão/gates identificadas na revisão.
- Documentação pública, triagem guiada, matriz de hosts, diagramas identificados e critérios de homologação acústica separados.
- Licença Apache-2.0 e avisos; nenhum modelo, mídia, gravação ou log pessoal distribuído.
- Compatibilidade descrita por evidência do pacote, sem herdar automaticamente ensaios da instalação pessoal. Sem commit, push, tag ou release nesta preparação.

## Video Downloader 2.2.2 — 2026-11-05 — publicação

- Patch documental: URL ao vivo vs VOD, `df` no volume de destino, leftover `.part` só com «sim», resume sem cravar format id.
- O `scripts/dl` não muda. Tag `video-downloader-v2.2.2`. ZIP e SHA-256 na release, fora do Git. Não reetiqueta 2.2.0 nem 2.2.1.
- Claude Code permanece `manual-verified` no ensaio de 12/10/2026; o ramo esperar-VOD não entrou nesse ensaio. Os outros hosts desta unidade continuam `not-tested`.

## Video Downloader 2.2.1 — 2026-10-20 — publicação

- Patch documental: guia visual (`docs/guia.html` + `docs/mesa.jpg`), evidência estreita do Claude Code e o validador passa a varrer `.html`.
- O protocolo e o `scripts/dl` não mudam. Tag `video-downloader-v2.2.1`. ZIP e SHA-256 na release, fora do Git.
- Claude Code: `manual-verified` no ensaio de 12/10/2026. Os outros hosts desta unidade continuam `not-tested`.

## Video Downloader 2.2.0 — 2026-10-11 — publicação

- Segunda unidade: `skills/video-downloader`, com protocolo de pergunta e o roteador `scripts/dl`.
- Compatibilidade registrada como não testada neste pacote. A auditoria anterior do comando permanece na instalação local.
- Publicação autorizada nesta versão, tag `video-downloader-v2.2.0`. Nenhum host carregou o pacote. Os hosts permanecem `not-tested`.

## Preparação da primeira publicação — 2026-10-03

- ITM-GATE-003 v1.1.0 registra exclusão autorizada de quatro arquivos sintéticos e autenticação GitHub restabelecida.
- Pacote 1.1.5 preservado; atualização apenas dos registros do catálogo.
- [Escopo proposto de publicação](docs/releases/limpeza-armazenamento-mac-v1.1.5.md); envio e release aguardam autorização.

## Gate final local — 2026-10-02 — preparação local

- Pacote documental 1.1.5 com quatro SVGs e correções de segurança/portabilidade nos guias.
- Codex promovido a verificação manual delimitada: carga explícita nativa 1.1.4 e diagnóstico sintético restrito, sem limpeza destrutiva E2E.
- Doze verificações de mecanismos de backup/recuperação e revisão visual independente; [evidências e limites](docs/reviews/final-2026-10-02.md).
- Publicação e acabamento FigJam permanecem pendentes.

## Diagramas R4 — 2026-10-01 — preparação local

- Pacote documental 1.1.4, três novas fontes versionadas, histórico preservado e plano de acabamento remoto.
- FigJam ainda informa limite Starter; nenhuma edição remota nem publicação nesta rodada.

## Correção MAC-06 — 2026-09-30 — preparação local

- Skill 1.1.3 explicita revalidação antes da cópia e validação compatível com o formato confirmado.
- Quatro variações adicionais; nove casos textuais em duas revisões (12 respostas). MAC-06/15/17 retestados após correção; limites e ressalva de precisão preservados.
- Estrutura e 27 testes do validador aprovados na cópia limpa; [evidência e limites](docs/reviews/mac06-2026-09-30.md).

## Evidência nativa do Grok — 2026-09-30 — preparação local

- Catálogo e matriz atualizados para verificação manual de descoberta, origem e invocação da skill 1.1.2 no Grok Build, com uma resposta sem acesso ao Mac alvo.
- Confiança temporária revogada e registro original conferido byte a byte; socket Docker restaurado e conexão verificada.
- ITM-GATE-001 e ITM-LIC-001 v1.1.0; ITM-ADP-GR v1.2.0. Histórico preservado e estado vigente destacado.
- MAC-06 parcial, ausência de limpeza E2E, acabamento FigJam e publicação permanecem pendentes. Contrato da skill e versão 1.1.2 inalterados.

## Licença aprovada — 2026-09-30 — preparação local

- Apache-2.0 para conteúdo original; titular Matheus Allvarenga.
- LICENSE/NOTICE na raiz e no pacote 1.1.2; documentação e metadados atualizados.
- Confiança Grok autorizada somente para projeto sintético com sandbox funcional, backup e revogação; nenhuma confiança ampla concedida.
- [Decisão e limites](docs/reviews/licensing-2026-09-30.md); push/release não autorizados por essa decisão.

## Gate de compatibilidade — 2026-09-30 — preparação local

- Parecer final Opus 5.5 obtido com contexto reduzido; descoberta/origem/invocação verificadas no Claude Code.
- Skill 1.1.1 explicita precedência de formatos de autorização do host após ressalva observada.
- 14 respostas por modelo na 1.1.0 e oito regressões por modelo na 1.1.1; Grok mantém um caso parcial e bloqueios de descoberta/sandbox.
- Validador ampliado e 27 testes; diagnóstico real limitado a três arquivos sintéticos preservados.
- [Evidências, escopo e decisões pendentes](docs/reviews/gate-2026-09-30.md).

## Implementação da revisão — 2026-09-30 — preparação local

- Skill 1.1.0 com confirmação de alvo e tratamento de execução sem interação.
- Adaptadores Claude/Grok, autoria revisada e modelo de evidências.
- Validação defensiva, 19 testes e check separado para publicação.
- Quatro diagramas R3; fontes anteriores preservadas. Acabamento FigJam pendente por limite do plano.
- [Resultados, evidências e pendências](docs/reviews/implementation-2026-09-30.md); sem promoção de compatibilidade ou publicação.

## Revisão cruzada — 2026-09-30 — preparação local

- Pareceres Grok 4.7 e Claude Opus 4.5 consolidados com conferência independente do Codex.
- Falsos positivos e limitações de runtime explicitados; tentativa Opus 5.5 recusada pelo serviço.
- Propostas de adaptação, autoria e testes documentadas; nenhum status de compatibilidade promovido.

## Comunicação INTENTUM — 2026-09-30 — preparação local

- Pacote limpeza-armazenamento-mac atualizado para 1.0.1 por revisão editorial.
- Apresentação e navegação alinhadas à sequência Clareza → Conhecimento → Atitude.
- Guia editorial e mapa do ecossistema, com fontes, limites públicos e manutenção.
- Aplicação contextual dos registros metodológico, didático e prático, preservando terminologia técnica.
- Nenhuma importação do acervo privado, alteração de licença ou integração automática entre hosts.

## Bootstrap — 2026-09-30 — preparação local

- Estrutura de catálogo para skills, plugins e adaptação por agente.
- Primeira unidade: limpeza-armazenamento-mac 1.0.0.
- Documentação, templates de contribuição e CI de validação estrutural.
- Licença e publicação pendentes de confirmação.
