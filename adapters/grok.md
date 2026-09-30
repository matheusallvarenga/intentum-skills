# Grok Build, web e Bot

ITM-ADP-GR · v1.2.1 · 30/09/2026. Descoberta, origem e invocação nativas da skill 1.1.2 verificadas no Build, com sandbox somente leitura e uma resposta sem acesso ao Mac alvo; sem limpeza E2E. Consulte o [gate e seus limites](../docs/reviews/gate-2026-09-30.md).

## Escolha a superfície

| Superfície | Como tratar |
|---|---|
| Grok Build | Descoberta em `.grok/skills/`, pasta pessoal, plugins ou caminhos configurados; invocação por `/nome` |
| Grok web | Orientação com as ferramentas disponíveis na sessão; não presumir o mecanismo de descoberta do Build |
| Grok Bot | Computador persistente na nuvem; confirmar separadamente qualquer acesso ao computador local |
| Grok in Codex | Plugin de delegação usado na revisão; seu parecer não comprova instalação no Build ou Bot |

No Build, `allowed-tools` não concede nem restringe ferramentas e `model` no frontmatter não seleciona o modelo. Permissões devem ser verificadas no host. [Skills oficiais](https://docs.x.ai/build/features/skills-plugins-marketplaces). O [Grok Bot](https://docs.x.ai/grok-bot/overview) possui ambiente próprio; não apresente espaço livre desse ambiente como medição do Mac.

## Ensaio local orientado

1. Prepare a cópia temporária pelo [procedimento comum](README.md#ensaio-temporário-sem-sobreposição), escolhendo `grok`.
2. Inicie Grok Build já instalado no diretório impresso, mantendo permissões existentes. Não instale plugins, conectores nem altere configuração global para completar este ensaio.
3. Confira a lista de skills da interface e a origem resolvida; invoque `/limpeza-armazenamento-mac`. Peça somente confirmação do ambiente e orientação, sem varredura fora da área sintética. Se a interface não mostrar a origem, marque essa verificação como pendente.
4. Se ocorrer colisão com skill pessoal ou de plugin, interrompa. O destino temporário evita sobrescrita de arquivos, mas não elimina colisões na descoberta do host.
5. Registre o resultado no [modelo de evidências](../templates/compatibility-evidence.md). Uma resposta coerente sem evidência de carga não comprova descoberta.

## Autoria e modelos

Ao criar uma skill, siga o [fluxo de autoria](../docs/authoring.md) e confirme leitura do AGENTS.md. A [visão oficial do Build](https://docs.x.ai/build/overview) informa modelos e capacidades atuais; registre data, CLI, provedor e modelo efetivamente observado. Não fixe um modelo no pacote universal nem altere o modelo global para esconder uma limitação do teste.

Web/Bot podem usar a orientação textual quando o acesso local estiver ausente. Nesse caso, devolva passos para o usuário e limites observados, sem afirmar execução. Não habilite acesso remoto automaticamente.

## Confiança e sandbox no ensaio

A cópia temporária por si só não concede confiança ao projeto. No ensaio CLI 1.0.44, `inspect` reconheceu o projeto Git, mas não listou sua skill enquanto `projectTrusted` era falso. Não altere o registro pessoal de confiança automaticamente: ele abrange recursos além de skills. A autorização deve delimitar o projeto e a revogação posterior.

Na rodada inicial, o sandbox somente leitura falhou antes da sessão ao resolver um socket Docker simbólico. Em rodada posterior especificamente autorizada, a opção do socket padrão foi temporariamente desativada pela interface oficial do Docker; o sandbox iniciou, e a descoberta e invocação nativas passaram. A configuração original foi restaurada e a conexão pelo socket padrão foi verificada. Isso é um ensaio temporário de compatibilidade, não uma correção permanente do Grok nem requisito de instalação da skill; o conflito pode reaparecer.

A confiança foi concedida apenas ao projeto sintético previamente inspecionado, após backup verificado do registro. Ao final, o registro foi restaurado byte a byte e `inspect` voltou a informar `projectTrusted: false`. O conteúdo carregado correspondeu ao SKILL.md 1.1.2, descontando a resolução nativa dos links relativos e o bloco de argumentos. Zero chamadas de ferramenta foram observadas; a resposta preservou os limites de acesso e autorização. O ensaio nativo não repetiu MAC-06. O [reteste textual posterior da 1.1.3](../docs/reviews/mac06-2026-09-30.md) tratou as omissões de revalidação/formato, com limites de cobertura e precisão registrados; a validação operacional continua pendente. Grok web e Bot não foram testados.
