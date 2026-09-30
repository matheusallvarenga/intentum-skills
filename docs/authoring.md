# Criar e revisar uma skill

ITM-P01 · v1.0.0 · 30/09/2026. Processo de contribuição; não é automação instalada nem proteção de branch configurada.

## Clareza: definir o contrato

Leia [AGENTS.md](../AGENTS.md), o [guia de comunicação](brand-application.md) e unidades semelhantes. Identifique problema, público, gatilhos, entradas, entregáveis, riscos, acesso necessário e decisões que pertencem ao usuário. Verifique que o host realmente carregou as instruções; peça leitura explícita quando não houver evidência.

## Conhecimento: preparar a unidade

Grok, Claude ou Codex podem criar a fonte em `skills/<slug>/`. Inclua SKILL.md, VERSION, README, origem e documentação necessária. VERSION e README são requisitos deste catálogo, não requisitos universais dos provedores. Use metadados portáveis; `agents/openai.yaml` é apresentação específica do Codex. Diferenças de instalação, ferramentas e perguntas ficam em adaptadores, sem cópias divergentes do procedimento.

Atualize catalog.json, changelog e diagramas afetados com IDs e versões. Confira licenças e proveniência antes de incorporar conteúdo de terceiros. Não importe memórias, configurações globais, dados pessoais ou prompts privados.

## Atitude: testar, revisar e entregar

<!-- BEGIN PROCESS ITM-P01 v1.0.0 -->
1. **Autor:** apresenta contrato, diff e decisões; identifica host e versão pretendidos.
2. **Testes:** executa `python3 scripts/validate.py` e cenários sintéticos aplicáveis. Registra descoberta, invocação e comportamento separadamente no [modelo de evidências](../templates/compatibility-evidence.md).
3. **Codex revisor:** confere implementação, documentação oficial e evidências; aceita ou contesta achados e identifica correções. Se Codex também escreveu, a revisão deve ser uma etapa explícita; casos sensíveis precisam de revisão humana ou independente adicional.
4. **Autor:** corrige achados e repete somente os testes afetados e verificações obrigatórias. Entrega riscos e pendências sem promover compatibilidade por inferência.
5. **Mantenedor:** decide licença, limites de distribuição e publicação. Aprovação do revisor não autoriza upload, limpeza, release ou mudanças de acesso.
<!-- END PROCESS ITM-P01 v1.0.0 -->

O PR deve conter problema, resultado, versão, arquivos afetados, fontes consultadas, testes, limitações e decisões pendentes. Use commits convencionais. Falhas de autenticação ou divergências de modelo são evidências de limitação; não autorizações para reconfigurar o ambiente.

## Critérios para compatibilidade

- `not-tested`: documentação ou parecer sem teste aplicável do pacote.
- `structural-only`: estrutura/cópia validada; não prova execução pelo agente.
- `manual-verified`: comportamento observado por ensaio manual, com escopo, host, versão e limitações explícitos.
- `automated-verified`: cenários automatizados reproduzíveis, com resultados e limites registrados.

Um teste restrito não autoriza afirmar suporte irrestrito. Sem acesso ao host ou modelo pretendido, registre bloqueio e preserve o estado anterior. [Guias por host](../adapters/README.md).
