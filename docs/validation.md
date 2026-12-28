# Validação do catálogo

Identificador: ITM-VAL-001 · versão 1.1.0 · 30/09/2026.

O validador usa Python 3.9+ e biblioteca padrão. Ele lê o catálogo e documentos; não executa skills, não chama modelos e não realiza limpeza.

## Desenvolvimento

```sh
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s skills/arquivamento-de-aulas/tests -v
python3 scripts/validate.py
```

O workflow de CI executa os testes raiz, a suíte dos helpers de Arquivamento de aulas e a validação do catálogo. A suíte da unidade usa fixtures/subprocessos locais, não modelos nem mídia pessoal; seus resultados e limites pertencem à versão testada. A licença `PENDING` é aceita no desenvolvimento. Os 27 testes usam diretórios temporários e dados sintéticos, incluindo casos válidos, tipos incorretos, arquivos ausentes, versões divergentes, links inválidos ou com capitalização incorreta, caminhos externos, links simbólicos, privacidade e licença pendente. As asserções de rejeição conferem a mensagem pertinente, não apenas a presença de algum erro. A remoção automática se limita aos diretórios temporários criados pelo próprio teste.

## Newsletter Archiving

A suíte da unidade requer Python 3.10+, PyYAML e Poppler. Execute na raiz do catálogo. Os testes usam arquivos sintéticos, diretórios temporários e uma simulação do coletor de legendas. A partir da candidata 1.3.0, o trabalho separado `newsletters` na CI prepara Poppler e PyYAML no executor Linux e testa a unidade e o guia offline. O validador do catálogo continua usando a biblioteca padrão. Confira as tarefas `validate` e `newsletters` na aba Checks do pull request para o commit em revisão.

```sh
python3 -B -m unittest discover -s skills/newsletter-archiving/tests -v
node skills/newsletter-archiving/tests/test_guide.cjs
```

Consulte o [escopo por cliente](../skills/newsletter-archiving/docs/compatibilidade.md) antes de atribuir compatibilidade.

## Verificação adicional para publicação

```sh
python3 scripts/validate.py --publication
```

Esse comando retorna erro enquanto qualquer recurso estiver sem licença definida, com marcador `PENDING`, `UNKNOWN`, `UNLICENSED`, `TBD` ou `NONE`, ou enquanto não houver `LICENSE` não vazio na raiz. Não publica nada, não escolhe licença e não muda autenticação. Uma unidade com licença pendente deve falhar nessa verificação; isso não é regressão. O catálogo atual adotou Apache-2.0 por decisão do mantenedor, registrada no relatório de licenciamento.

A verificação não valida identificadores/expressões SPDX, titularidade, compatibilidade jurídica entre licenças nem correspondência legal do texto em `LICENSE`. A revisão de proveniência e a decisão do mantenedor continuam necessárias. Passar no comando não concede autorização de publicação; um futuro workflow de release deverá chamá-lo explicitamente.

## Contrato estrutural verificado

- Catálogo JSON com versão de esquema inteira, recursos identificados por slugs únicos, descrição e evidências textuais não vazias.
- Pasta exatamente `skills/<slug>` ou `plugins/<slug>`, sem caminhos absolutos, aliases por `..` ou links simbólicos. Links simbólicos são recusados mesmo quando apontam para dentro do catálogo.
- `README.md` e `VERSION` em cada recurso; `SKILL.md` adicional para skills. Isso é convenção deste catálogo, não requisito universal dos hosts.
- Versão `MAJOR.MINOR.PATCH` consistente entre catálogo, `VERSION` e `metadata.version`. Pré-releases ainda não são aceitas.
- Nome e descrição no frontmatter, estados conhecidos de compatibilidade e evidências declaradas. Conforme a [especificação Agent Skills](https://agentskills.io/specification), nome com até 64 caracteres, descrição com até 1.024 e campo opcional `compatibility` com até 500; não há política adicional de palavras reservadas neste catálogo.
- Links locais Markdown inline existentes, com capitalização exata em cada componente e contidos no repositório; padrões conhecidos de caminhos pessoais e arquivos operacionais privados.

Plugins ainda não possuem contrato de manifesto executável neste catálogo; esta verificação exige apenas a estrutura documental. Cada futuro plugin precisa de verificação própria do host.

## Frontmatter: subconjunto deliberado de YAML

A biblioteca padrão do Python não contém parser YAML. Para manter a instalação simples, o validador aceita apenas um subconjunto explícito: mapeamento de campos na raiz, um mapeamento `metadata` com dois espaços de indentação e strings em uma linha. Aceita texto simples inequívoco, strings entre aspas simples com escape duplicado e strings entre aspas duplas compatíveis com JSON. Chaves repetidas, blocos multilinha, listas, aliases, tags, indicadores inválidos sem aspas e sintaxes não suportadas são recusados. Escalares que parecem números, datas, booleanos ou nulos devem estar entre aspas, inclusive dentro de `metadata`; o contrato exige strings, sem conversão implícita de tipos.

Isso **não é validação completa de YAML**, nem tenta aceitar todo frontmatter válido para todos os agentes. Para a convenção deste catálogo, mantenha `description` em uma linha e versões entre aspas. Quando houver necessidade real de formatos adicionais, adote um parser seguro como dependência explícita, com versão e testes, em vez de ampliar expressões regulares indefinidamente.

Quando disponível no ambiente de autoria, execute também `quick_validate.py` da skill oficial `skill-creator` sobre a pasta da skill. Essa ferramenta externa pode exigir PyYAML e não é distribuída nem executada implicitamente pelo CI deste repositório. Registre versão/origem e resultado separadamente; ela não substitui os testes de comportamento.

## Limites da evidência

O scanner cobre textos `.md`, `.mmd`, `.json`, `.yaml`, `.yml`, `.py`, `.txt`, `.sh`, `.toml`, `.csv`, arquivos sem extensão e `.env.example`. Python e testes não têm exceção: as referências privadas sintéticas usadas nos testes são montadas em partes somente durante a execução. Caminhos pessoais reconhecidos são recusados mesmo sem uma barra final; instruções genéricas como `~/.agents/skills` continuam permitidas. `.env.example` pode existir, mas seu conteúdo também é inspecionado. Arquivos `.env*` restantes, `.deletion_log`, `.log`, `.jsonl`, `.zip`, `.tar.gz`, `.pem` e `.key` são recusados no catálogo documental atual, mesmo com conteúdo sintético; se um recurso futuro precisar distribuí-los legitimamente, revise explicitamente esse contrato com testes e proveniência.

A busca de caminhos privados é uma heurística textual, não detector completo de segredos: não interpreta código, escapes arbitrários, conteúdo binário ou todos os formatos de nome de usuário. Extensões fora da lista não têm conteúdo inspecionado. Não presuma que passar significa ausência de dados privados; revisão humana e inspeção do diff continuam necessárias.

O comando inspeciona a **árvore de trabalho**, incluindo arquivos ignorados pelo Git, não o índice/stage nem apenas arquivos que serão publicados. `.git`, `__pycache__` e `.DS_Store` são exclusões operacionais explícitas; outros diretórios de estado não são excluídos automaticamente. Assim, logs privados gerados localmente podem produzir uma falha legítima mesmo quando não estão no commit. Para avaliar o artefato versionado, execute também sobre um checkout/exportação limpo do commit pretendido e registre esse escopo; isso não altera nem concede aprovação ao conteúdo da árvore original.

O scanner Markdown não é um parser CommonMark completo: ignora blocos cercados por três crases, anchors e URLs remotas; não verifica imagens HTML, links por referência ou disponibilidade de FigJam. A recusa de symlinks pressupõe checkout estável; não é sandbox para conteúdo alterado simultaneamente por adversário.

O resultado estrutural não comprova descoberta, invocação, modelo efetivo, segurança comportamental ou execução em um Mac. Esses ensaios devem ser registrados por host com dados sintéticos antes de promover compatibilidade. Consulte a [revisão cruzada](reviews/cross-agent-2026-09-30.md) para os cenários e a distinção entre parecer e execução.
