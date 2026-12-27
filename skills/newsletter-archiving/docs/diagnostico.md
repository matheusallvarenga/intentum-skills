# Descoberta e diagnóstico por cliente

## Primeiro confirme o catálogo

Abra uma sessão nova no projeto. Antes de informar um caminho, pergunte se o catálogo inicial contém `newsletter-archiving`. Se a lista estiver truncada, registre descoberta inconclusiva. Uma resposta pelo nome pode indicar outra instalação. Confirme a origem separadamente.

## Depois confira a instalação

Na raiz da unidade que o cliente realmente consegue ler, execute o diagnóstico.

```sh
python3 -B scripts/check_installation.py
```

A saída lista hashes relativos e dependências detectáveis. O resultado `pre_requisitos_detectados` (saída 0) indica que os arquivos esperados puderam ser lidos e as dependências principais foram encontradas. A presença de PyYAML e dos binários no ambiente ainda precisa ser confirmada pela suíte. O coletor opcional pode estar ausente. Em `pendente` (saída 1), confira o nome do arquivo ou ferramenta em falta. Se o comando nem iniciar, registre que o cliente não conseguiu executá-lo.

O diagnóstico não busca outros projetos, não consulta o cofre, não chama ferramentas externas nem envia dados. Compare os hashes com os da unidade de referência da mesma distribuição. Prossiga com o [ensaio sintético](../references/review.md#ensaio-isolado) para testar comportamento. Só aceite uma edição real após a revisão própria dela.

## Como resolver as diferenças de acesso

| Cliente | Procedimento |
|---|---|
| Codex CLI | Abra a pasta do projeto que contém `.agents/skills/newsletter-archiving`. Fora dela, forneça o caminho se a descoberta falhar. |
| Claude Code e Grok CLI | Verifique a entrada do catálogo e a origem efetiva pelos hashes. Se houver duas instalações, indique a que deseja testar. |
| Antigravity CLI | Em uma sessão isolada, use `agy --add-dir "$skill"` com a raiz confirmada da unidade. Restrinja o pedido à leitura e ao ensaio sintético. |
| Antigravity Desktop | Abra somente a pasta da unidade como projeto de teste. Se o cliente permitir, autorize a leitura dessa pasta uma vez e verifique se inclui `scripts` e `tests`. Não desative o isolamento. |
| Claude Desktop, Grok Bot e Grok Build | Use uma conversa de teste sem rascunho. Confirme acesso aos arquivos e execução local antes de pedir a suíte. |
| Chat sem ferramentas locais | Prepare a prévia. Registre diagnóstico e conferência pendentes. A execução em outro cliente permanece atribuída ao cliente que a realizou. |

Quando a conta impedir o acesso, registre o bloqueio. Não altere credenciais, preferências globais ou permissões permanentes.
