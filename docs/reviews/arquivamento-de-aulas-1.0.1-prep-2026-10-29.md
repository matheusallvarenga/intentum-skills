# Adequação de Arquivamento de aulas ao catálogo

AUL-CAT-001 · v1.0.0 · 29/10/2026 · preparação local, sem publicação.

## Base e objetivo

A unidade foi preparada a partir da skill local 1.0.0 e dos critérios já aplicados à primeira skill do catálogo: documentação pública completa, perguntas guiadas, diagramas identificados/versionados, portabilidade por host, proveniência, licenciamento e separação entre teste e autorização.

O clone foi conferido contra origin/main no commit base 48309e254bfab0d8645fac67721e6be473ca8896. A branch local estava limpa antes da adequação. O objetivo desta mudança é preparar fonte, documentação e evidências, não autorizar commit, push, tag, release ou instalações globais. Não foi reaproveitada autorização de publicação de outra unidade.

## Matriz de requisitos

| Requisito | Artefato e tratamento |
|---|---|
| Unidade autocontida | skills/arquivamento-de-aulas com SKILL.md, VERSION, README, LICENSE, NOTICE e recursos. |
| Núcleo portátil | Mesmos quatro scripts locais e contratos sem caminho pessoal fixo; agents/openai.yaml continua apresentação Codex, não dependência de outro host. |
| Documentação para qualquer pessoa | Guias de instalação, uso, segurança, FAQ, manutenção, compatibilidade, revisão e diagramas. |
| Perguntas com intenção | references/triagem-guiada.md, uma decisão ausente por vez; sem API exclusiva de perguntas ou consentimento presumido. |
| Fluxos e processos identificados | AUL-F01/F02/F03/S01 v1.0.0, fontes Mermaid e blocos delimitados. Sem alegar renderização que não foi executada. |
| Marca e comunidade | Aplicação de docs/brand-application.md, orientação por evidências e convite voluntário a contribuir/dar estrela só na documentação. |
| Outros agentes | Locais de projeto, limites de web/API/Bot, descoberta versus invocação versus comportamento e degradação quando faltar acesso. |
| Autoria revisável | Cenários sintéticos, revisão Codex, versão e changelog; autorização humana de publicação permanece separada. |
| Privacidade e origem | Não distribui mídia, logs, configurações ou memórias pessoais; pesos/motores são externos. |
| Catálogo e CI | Entrada 1.0.1, README/changelog, etapa de CI para a suíte da unidade e validações existentes preservadas. |
| Conclusão técnica e áudio | Rascunho verificável pode ser entregue com incertezas; nenhuma certificação de fala por hash, consenso ou exit code. |

## Evidência e limites atuais

A [revisão específica da unidade](../../skills/arquivamento-de-aulas/docs/revisao.md) registra a suíte de 98 testes locais, instalação sem sobreposição e três casos textuais sintéticos no Codex CLI 0.165.0. Claude Code não autenticado e Grok sem confiança de projeto não foram apresentados como descoberta bem-sucedida. O campo de modelo efetivo do ensaio JSONL permaneceu desconhecido.

A revisão independente aprovou as correções de interrupção do handoff, de resolução grave autodeclarada e de descrição das ferramentas por provedor. A conferência final dos testes raiz e da unidade, validação normal/--publication, frontmatter e instalação é registrada na seção de resultados ao final. Esses comandos não publicam nada. CI remoto, clone a partir de release, instalação global e execução E2E por todos os hosts não foram declarados testados.

A árvore de trabalho original contém estado operacional privado preexistente e ignorado em .remember. O validador deve continuar recusando esse material; não foi relaxado para esconder o problema. A exportação limpa do conteúdo pretendido é validada separadamente e não inclui esses arquivos. Os registros privados foram preservados, não apagados ou anexados.

## Escopo de licença e distribuição

Apache-2.0 para conteúdo original, conforme licença e decisão já vigentes do catálogo; titularidade declarada Matheus Allvarenga. Não há mudança de marca, licença raiz, confiança, login ou autorização de publicação. O pacote não redistribui modelos, FFmpeg ou CLIs.

A instalação pessoal antecedente e os conjuntos privados das aulas ficam fora deste diff e não são migrados ou sobrescritos. Ensaios históricos são antecedente metodológico; não equivalem a validação do novo pacote por sete hosts.

## Fontes de padrão

- [Instruções do catálogo](../../AGENTS.md).
- [Autoria e revisão](../authoring.md).
- [Validação e privacidade](../validation.md).
- [Comunicação](../brand-application.md).
- [Estados de compatibilidade](../../adapters/README.md).
- [Modelo de evidência](../../templates/compatibility-evidence.md).
- [Preparação de release da unidade](../releases/arquivamento-de-aulas-v1.0.1.md).

Os critérios extraídos da conversa de referência foram aplicados sem publicar sua transcrição, caminhos pessoais ou decisões operacionais de outro lote.

## Achados e tratamento

| Achado | Tratamento |
|---|---|
| P1: Ctrl-C podia deixar CLI filha ativa | stop_process encerra/aguarda o grupo, registra interrupted/pin e CLI retorna falha; teste simulado revisado e regressão posterior com processo real de fixture local. |
| P2: resolved grave autodeclarado passava | Recibo com major/critical permanece bloqueado mesmo com resolved/waived; histórico não é reescrito e nova revisão/tarefa auditada é requerida. |
| P2: Codex read-only tratado como ferramentas desativadas | Guias distinguem --tools vazio em Claude/Grok de restrição de escrita/instrução no Codex; nenhuma garantia de sandbox forte. |

Nenhuma dessas correções altera a instalação pessoal antecedente ou concede permissão para publicar.

## Resultado consolidado da preparação

- 27 testes raiz e 98 testes da unidade aprovados no Python 3.9, sem rede/modelos nos unitários.
- Validação normal e --publication, frontmatter e paridade dos quatro diagramas passaram em exportação limpa. O validador não foi alterado nem relaxado.
- Dois links locais que escapavam da pasta isolada foram substituídos por referência canônica/informativa; o teste de instalação agora confere todos os links relativos da cópia.
- O quick_validate instalado não reconhece o campo opcional compatibility; ele foi retirado do header. Nome, descrição, versão e corpo operacional testado permanecem iguais, e o hash do arquivo efetivamente ensaiado é distinguido do header final.
- Revisão independente: três achados tratados e delta aprovado; teste posterior de interrupção com subprocesso local de fixture também passou.
- A instalação pessoal antecedente permaneceu byte a byte intacta. Projeto de ensaio e arquivos operacionais ficam fora do Git.
- O modelo efetivo do teste Codex JSONL não foi exposto; nenhuma compatibilidade de modelo ou seleção automática foi inferida.
- Fontes Mermaid e blocos exatos verificados, sem parse/render não executados ser promovidos a resultado.

A publicação desta unidade continua pendente de decisão humana. Passar no modo --publication significa satisfazer os checks desse comando, não autorizar envio ou afirmar que existe uma release.

## Complemento de compatibilidade por companions

O [ensaio complementar](../../skills/arquivamento-de-aulas/docs/revisao.md) promove Grok para manual-verified limitado: quatro leituras explícitas da fonte final 1.0.1 e sete cenários textuais, com metadados grok-4.7-build/medium conferidos. Descoberta automática e E2E continuam sem comprovação. A resposta AUL-12 preservou o bloqueio de remoto não verificado, mas omitiu a alternativa de verificação parcial prevista no contrato.

Claude Code Companion retornou pré-requisito não atendido, e o status direto confirmou ausência de login. Hermes e Linux local não estavam disponíveis para execução; superfícies web/Bot não são exercitadas por esses companions. Evidência negativa foi registrada sem instalar ou reconfigurar ambientes. Fonte operacional, testes, originais e homologação acústica não foram alterados.

Nova conferência após o usuário relatar autorização no navegador: o status direto continuou loggedIn=false e o Companion authenticated:no. O processo de login permanecia aguardando código; a [auditoria da unidade](../../skills/arquivamento-de-aulas/docs/revisao.md) registra horário e limites. Não houve teste nativo Claude nem promoção de compatibilidade nesta rodada.

## Parecer Claude autenticado

O [ensaio Claude Code Companion](arquivamento-de-aulas-claude-2026-10-29.md) confirmou sete respostas textuais e carga explícita da fonte final 1.0.1, com metadados claude-opus-5-5. Autenticação funciona fora do sandbox externo; descoberta da origem, invocação nativa, ASR e E2E permanecem sem prova. Novas ressalvas foram registradas e não foram encerradas. O parecer recomenda resolvê-las antes da publicação; a aprovação anterior de outro delta não cobre esses achados.
