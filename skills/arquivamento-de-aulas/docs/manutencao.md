# Manter, verificar e preparar publicação

[Início](../README.md) · [Contribuição](../CONTRIBUTING.md) · [Revisão](revisao.md)

## Fontes de verdade

`SKILL.md` define o contrato; referências detalham comandos e limites; scripts verificam invariantes mecânicas. README e guias explicam instalação/uso. `agents/openai.yaml` é apresentação específica do Codex. `VERSION`, `metadata.version`, catálogo e changelog precisam concordar. Diagramas têm IDs/versões próprios.

1.0.1 é preparação local para o catálogo. Preserve a instalação antecedente: não atualize a cópia pessoal do mantenedor como efeito colateral. Edição local não significa release publicada.

## Quando revisar

| Gatilho | Conferência |
|---|---|
| Novo host/CLI | Documentação oficial atual, descoberta, invocação, flags, autenticação e ensaio delimitado |
| Novo motor/modelo ASR | Cache, teste curto, recursos, parâmetros e artefatos; revisão acústica separada |
| Mudança em contratos | Pins, recibos, achados, falhas e recuperação sem repinar histórico |
| Mudança de transcrição | Nova versão/hash e invalidação de derivados/revisões afetados |
| Mudança de destino | Montagem, espaço, ausência de sobreposição e confirmação real |
| Falha ou dúvida recorrente | Reprodução sintética, correção mínima e documentos afetados |
| Preparação de publicação | Versões, privacidade, licença, links, cópia autocontida e evidências |

Não há atualizador ou rotina de descarte automática. Correção documental não comprova melhoria de fidelidade ASR.

## Validação local

Na raiz do repositório:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s skills/arquivamento-de-aulas/tests -p 'test_*.py'
```

Use fixtures sintéticas e cenários de sucesso/falha afetados. Confira cópia integral para destino temporário novo, recusa de sobreposição, versões e hashes. Isso não instala em host real. Não chame modelos ou use gravações pessoais para validar documentação.

Os 93 testes de 1.0.0 são histórico. Registre resultados efetivamente executados para 1.0.1 no [relatório](revisao.md), com data, comandos, ambiente e limites; não reutilize o número como evidência nova. Executáveis simulados testam transporte e falhas, não provedores reais.

## Cenários a preservar

- Fonte parcial/vazia/alterada fica pendente; original não é sobrescrito.
- Destino/tarefa existente é recusado; tentativas anteriores ficam preservadas.
- Hashes de entrada, produtor, contrato, processo e resultado correspondem ao artefato revisado.
- Review sem findings válidos, major/critical aberto, JSON conflitante ou dependência inválida bloqueia o aceite mecânico aplicável.
- Chunks preservam texto/segmentos e declaram sobreposição; capítulos temáticos são conferidos quando aplicável.
- Duração real da mídia e revisão acústica continuam externas ao validador textual.
- Falha/timeout exige reconciliação antes de nova tentativa; retorno não é fabricado.
- Falta de ferramenta/modelo/autorização não dispara instalação, áudio remoto, publicação ou exclusão.

## Compatibilidade com evidências

Registre descoberta, invocação e comportamento separadamente por host/versão. Use `not-tested`, `structural-only`, `manual-verified` ou `automated-verified` com escopo explícito. Identifique CLI, sistema, modelo solicitado/observado quando houver execução e permissões reais. Núcleo Python testado não certifica web/API, GrokBot, Hermes ou E2E Linux.

Mudança de flags exige documentação oficial e versão local observada. Não force modelo ou reconfigure autenticação para fazer teste passar. Sem acesso ao host, registre limite e preserve o estado anterior.

## Preparação de distribuição

1. Confira diff e exemplos contra o comportamento real; revise autorizações e preservação.
2. Confira ausência de dados pessoais, logs reais, gravações, transcrições privadas, segredos, caches e caminhos do mantenedor.
3. Preserve `LICENSE` e `NOTICE`: Apache-2.0 já adotada no repositório. Não incorpore modelos ou ferramentas externas sem análise de direitos/avisos.
4. Confira links e instalação autocontida. Não referencie release inexistente ou instalação pessoal.
5. Atualize catálogo, versões, changelog, compatibilidade, revisão e diagramas afetados. Distinga preparação, teste local e publicação.
6. Verifique `git remote -v` antes de commit e siga autorizações para commit/push/release. Revisão de agente não autoriza publicação.
7. Após publicação autorizada e realizada, confira artefato, links e instalação a partir da fonte publicada antes de anunciar disponibilidade.

Mantenha apoio voluntário na documentação. O procedimento não solicita estrelas durante tarefas nem condiciona suporte à avaliação.
