# Como contribuir

Leia os princípios do README e a documentação da unidade afetada. Para uma nova skill, proponha o problema, o público e a diferença em relação às existentes antes de adicionar dependências ou cópias de conteúdo.

Use o [guia de comunicação](docs/brand-application.md): contexto, diagnóstico, próximo passo e verificação. Escreva para quem precisa concluir uma tarefa. Explique jargões, preserve os nomes reais dos comandos e mantenha afirmações de compatibilidade vinculadas a evidências.

## Mudança mínima verificável

Inclua instruções, exemplos, versão e limites. Atualize `catalog.json` e rode `python3 scripts/validate.py`. Testes devem usar ambiente isolado e dados sintéticos. Use commits convencionais e PR com problema, mudança, validação e riscos. Não marque todos os agentes como compatíveis com base em um teste em apenas um host.

## Autoria por Grok, Claude ou Codex

Siga o [fluxo de autoria e revisão](docs/authoring.md): autor → testes sintéticos → revisão Codex → decisão humana de publicação. Use o [modelo de evidências](templates/compatibility-evidence.md) e o [guia do host](adapters/README.md). Confirme que AGENTS.md foi carregado e registre o modelo efetivamente usado; uma revisão documental não promove compatibilidade.

## Reportar

Use [Issues](https://github.com/matheusallvarenga/intentum-skills/issues) e informe unidade/versão, host/versão, esperado, observado e passos anonimizados. Não inclua arquivos pessoais, logs brutos, tokens ou screenshots com dados sensíveis. Para segurança, leia SECURITY.md.

## Apoiar

Melhorar um exemplo ou esclarecer uma pergunta já ajuda. Uma estrela é opcional, nunca condição para suporte. Não solicite avaliações artificiais nem copie estatísticas de outros projetos.

Contribuições originais intencionalmente enviadas para inclusão são recebidas sob [Apache-2.0](LICENSE), salvo acordo explícito diferente aceito pelo mantenedor. Envie apenas material que você tenha direito de contribuir; identifique conteúdo de terceiros, fonte, revisão, licença e avisos. Não há cessão de direitos ou exigência de estrelas como condição para contribuir.
