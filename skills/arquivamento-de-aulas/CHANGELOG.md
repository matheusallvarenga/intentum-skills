# Changelog

Versões identificam os artefatos descritos; preparação local não implica tag ou release publicada.

## 1.0.1 — 2026-10-29 — adequação ao catálogo

- Claude Code Companion autenticado: sete casos textuais e fonte explícita conferidos com claude-opus-5-5; novas ressalvas documentadas, pendentes antes da publicação. Sem ASR/E2E ou invocação nativa comprovados.

- Ensaio complementar Grok via companion: carga explícita e sete casos textuais; Claude Companion bloqueado por ausência de login. Evidências e limites documentados, sem promover descoberta automática ou E2E.

- Unidade autocontida preparada para o catálogo, com instalação, uso, suporte, segurança e manutenção; autoria e avisos coerentes com Apache-2.0 já adotada no repositório.
- Revisão do catálogo corrigiu encerramento/registro de interrupção no handoff direto e bloqueou resolução grave apenas autodeclarada; limites de ferramentas por provedor estão explícitos.
- Instalação por projeto em Codex, Claude Code e Grok documentada sem sobrescrever a versão anterior ou alterar configuração global.
- Núcleo comum e limites de transportes separados da descoberta e execução nativa por host; web/API, GrokBot e Hermes permanecem orientação e acesso separado, sem teste desta integração.
- Inferência textual por provedor diferenciada de ASR local; conferência mecânica, revisão de conteúdo e homologação acústica têm critérios distintos.
- Diagramas, compatibilidade e revisão acompanham o pacote; resultados atuais e limites estão em [revisão](docs/revisao.md).
- Instalação local antecedente preservada. Esta preparação documental não publica release.

## 1.0.0 — origem local antecedente

- Procedimento com mídia preservada, ASR local, manifesto e cadeia de hashes; scripts de inspeção, normalização/chunks, supervisão de contratos e transporte de JSON textual.
- Histórico antecedente registra 93 testes unitários. Não constitui teste de 1.0.1, descoberta nativa em outros hosts ou certificação acústica.
- Experiência resumida em [fluxo observado](references/fluxo-observado.md), sem distribuir arquivos ou registros privados.
