# Decisão de licença e confiança temporária

ITM-LIC-001 · versão 1.1.1 · 30/09/2026 · pacote 1.1.2.

## Decisão do mantenedor

Após a recomendação e confirmação do titular como Matheus Allvarenga, o mantenedor autorizou prosseguir com Apache-2.0 e confiança temporária estritamente no projeto sintético do Grok, condicionada ao sandbox funcional, com backup do registro e revogação ao final. Push e publicação continuam decisões separadas.

## Implementação

- Texto oficial Apache-2.0 sem alterações em LICENSE na raiz e na pasta instalável da skill.
- NOTICE informativo: Copyright 2026 Matheus Allvarenga; sem obrigações promocionais adicionais.
- Campo license em SKILL.md e catálogo, documentação de contribuição e READMEs coerentes.
- Versão 1.1.2 identifica a mudança de empacotamento/licença; corpo operacional e diagramas não foram alterados. As baterias anteriores seguem associadas a 1.1.0/1.1.1; o ensaio nativo posterior da 1.1.2 é identificado separadamente no gate.
- Termos e avisos específicos de conteúdo de terceiros continuam aplicáveis; não houve importação de plugins ou relicenciamento automático de seus conteúdos.

Fonte: [texto oficial da Apache Software Foundation](https://www.apache.org/licenses/LICENSE-2.0.txt), consultado em 30/09/2026. SHA-256 das duas cópias: `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`.

## Confiança temporária

A autorização não é confiança geral no repositório de produção, no HOME ou em outros projetos. Antes de conceder a entrada, é necessário confirmar que o sandbox está funcional e revisar o conteúdo do projeto sintético. O procedimento prevê backup do registro, concessão restrita, teste sem limpeza real, revogação e comparação das demais entradas. Revogar confiança não apaga a fixture.

O bloqueio documentado de sandbox do Grok não é resolvido pela escolha da licença nem pela autorização de confiança. Enquanto a condição não for atendida, a confiança não deve ser concedida. A decisão de licença não autorizava alterar Docker, remover proteções ou mudar credenciais como efeito colateral. A autorização específica posterior e seu resultado estão registrados abaixo.

## Gate de publicação

O check de publicação verifica requisitos estruturais de licença; não concede autorização de push/release nem substitui revisão de segurança. A ressalva comportamental do Grok, sua descoberta nativa e o acabamento FigJam continuam documentados em [ITM-GATE-001](gate-2026-09-30.md).

## Verificação inicial da condição do Grok (histórico)

Nova checagem com sandbox somente leitura falhou antes da sessão: `endpoint is a symlink` ao resolver o socket Docker. O registro de confiança foi comparado byte a byte antes/depois e permaneceu intacto; nenhuma entrada foi concedida, portanto não há concessão desta rodada a revogar.

## Validação

Na cópia limpa candidata, os 27 testes, a validação estrutural e `--publication` passaram. O validador externo de frontmatter também aprovou a skill. As duas cópias da licença correspondem ao hash do texto oficial; o corpo operacional, descontado o frontmatter, foi comparado à versão 1.1.1 e permaneceu idêntico. O PASS estrutural de publicação não autoriza push nem comprova os ensaios operacionais pendentes.

## Execução posterior da confiança autorizada

Após autorização específica para alteração temporária do socket padrão Docker, o sandbox somente leitura iniciou com sucesso. O projeto sintético foi inspecionado, o registro de confiança recebeu backup verificado, e a confiança foi concedida somente a esse projeto para descoberta e invocação da skill 1.1.2. Ao final, o registro original foi restaurado byte a byte e a consulta nativa confirmou projeto não confiável. A opção Docker foi reativada e a conexão pelo socket padrão original foi verificada.

O [ensaio nativo posterior](gate-2026-09-30.md#ensaio-nativo-posterior-do-grok--pacote-112) detalha evidência, modelo, escopo e limites. MAC-06 não foi repetido naquela etapa; o tratamento posterior das omissões está em [ITM-GATE-002](mac06-2026-09-30.md). Nenhuma confiança permanente, mudança de credencial ou publicação foi realizada por essa etapa.
