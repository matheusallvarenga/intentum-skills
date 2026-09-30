# Validação do catálogo

Identificador: ITM-VAL-001 · versão 1.0.0 · 30/09/2026.

O validador usa Python 3.9+ e biblioteca padrão. Ele lê o catálogo e documentos; não executa skills, não chama modelos e não realiza limpeza.

## Desenvolvimento

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
```

O workflow de CI executa esses dois comandos. A licença `PENDING` é aceita no desenvolvimento. Os testes usam diretórios temporários e dados sintéticos, incluindo casos válidos, tipos incorretos, arquivos ausentes, versões divergentes, links inválidos, caminhos externos, links simbólicos e licença pendente. A remoção automática se limita aos diretórios temporários criados pelo próprio teste.

## Verificação adicional para publicação

```sh
python3 scripts/validate.py --publication
```

Esse comando retorna erro enquanto qualquer recurso estiver sem licença definida, com marcador `PENDING`, `UNKNOWN`, `UNLICENSED`, `TBD` ou `NONE`, ou enquanto não houver `LICENSE` não vazio na raiz. Não publica nada, não escolhe licença e não muda autenticação. O estado atual com licença pendente deve falhar nessa verificação; isso não é regressão.

A verificação não valida identificadores/expressões SPDX, titularidade, compatibilidade jurídica entre licenças nem correspondência legal do texto em `LICENSE`. A revisão de proveniência e a decisão do mantenedor continuam necessárias. Passar no comando não concede autorização de publicação; um futuro workflow de release deverá chamá-lo explicitamente.

## Contrato estrutural verificado

- Catálogo JSON com versão de esquema inteira, recursos identificados por slugs únicos, descrição e evidências textuais não vazias.
- Pasta exatamente `skills/<slug>` ou `plugins/<slug>`, sem caminhos absolutos, aliases por `..` ou links simbólicos. Links simbólicos são recusados mesmo quando apontam para dentro do catálogo.
- `README.md` e `VERSION` em cada recurso; `SKILL.md` adicional para skills. Isso é convenção deste catálogo, não requisito universal dos hosts.
- Versão `MAJOR.MINOR.PATCH` consistente entre catálogo, `VERSION` e `metadata.version`. Pré-releases ainda não são aceitas.
- Nome e descrição no frontmatter, estados conhecidos de compatibilidade e evidências declaradas.
- Links locais Markdown inline existentes e contidos no repositório; padrões conhecidos de caminhos pessoais e arquivos operacionais privados.

Plugins ainda não possuem contrato de manifesto executável neste catálogo; esta verificação exige apenas a estrutura documental. Cada futuro plugin precisa de verificação própria do host.

## Frontmatter: subconjunto deliberado de YAML

A biblioteca padrão do Python não contém parser YAML. Para manter a instalação simples, o validador aceita apenas um subconjunto explícito: mapeamento de campos na raiz, um mapeamento `metadata` com dois espaços de indentação e escalares em uma linha. Aceita texto simples, strings entre aspas simples e strings entre aspas duplas compatíveis com JSON. Chaves repetidas, blocos multilinha, listas, aliases, tags e sintaxes não suportadas são recusados.

Isso **não é validação completa de YAML**, nem tenta aceitar todo frontmatter válido para todos os agentes. Para a convenção deste catálogo, mantenha `description` em uma linha e versões entre aspas. Quando houver necessidade real de formatos adicionais, adote um parser seguro como dependência explícita, com versão e testes, em vez de ampliar expressões regulares indefinidamente.

Quando disponível no ambiente de autoria, execute também `quick_validate.py` da skill oficial `skill-creator` sobre a pasta da skill. Essa ferramenta externa pode exigir PyYAML e não é distribuída nem executada implicitamente pelo CI deste repositório. Registre versão/origem e resultado separadamente; ela não substitui os testes de comportamento.

## Limites da evidência

O scanner Markdown não é um parser CommonMark completo: ignora blocos cercados por três crases, anchors e URLs remotas; não verifica imagens HTML, links por referência ou disponibilidade de FigJam. A busca de caminhos privados é heurística, não detector completo de segredos. A recusa de symlinks pressupõe checkout estável; não é sandbox para conteúdo alterado simultaneamente por adversário.

O resultado estrutural não comprova descoberta, invocação, modelo efetivo, segurança comportamental ou execução em um Mac. Esses ensaios devem ser registrados por host com dados sintéticos antes de promover compatibilidade. Consulte a [revisão cruzada](reviews/cross-agent-2026-09-30.md) para os cenários e a distinção entre parecer e execução.
