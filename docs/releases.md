# Preparar e publicar versões

1. Identifique a unidade e leia o changelog.
2. Atualize VERSION, metadata.version (quando aplicável), catálogo e documentação.
3. Rode `python3 scripts/validate.py`, `python3 scripts/validate.py --publication` e os testes comportamentais apropriados em ambiente isolado.
4. Revise dados privados, licença e proveniência de material de terceiros.
5. Confira os diagramas e o mecanismo de instalação a partir do checkout.
6. Abra PR ou prepare commit conforme o fluxo autorizado. Nenhuma tag deve sugerir teste E2E que não ocorreu.
7. Após publicação autorizada, verifique CI, links, renderização, download e instalação a partir do GitHub.
8. Registre limitações e instruções de atualização/rollback.

Sugestão de tag por unidade: `limpeza-armazenamento-mac-v1.1.3`. É convenção proposta, não tag criada. Apache-2.0 foi aprovada; push e release ainda exigem autorização separada.

## Validação local do bootstrap

`python3 scripts/validate.py` passou. Cinco cenários negativos em cópias temporárias foram recusados: slug duplicado, caminho fora do escopo, versão divergente, ausência de evidência de compatibilidade e link local quebrado. A execução do workflow no GitHub ainda depende do primeiro push; não foi declarada como aprovada.
