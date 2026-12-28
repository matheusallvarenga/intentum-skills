# Agentes e compatibilidade

O objetivo do catálogo é atender os agentes usados pela INTENTUM sem confundir portabilidade de instruções com acesso técnico às ferramentas.

As evidências históricas da tabela abaixo são da unidade de limpeza do Mac. Elas não se transferem para outra skill. Para Arquivamento de aulas, consulte a [matriz específica do pacote](../skills/arquivamento-de-aulas/docs/compatibilidade.md); o [catálogo](../catalog.json) registra o estado de cada unidade/host.

| Agente | Evidência neste repositório | Como tratar inicialmente |
|---|---|---|
| Codex | CLI 0.154.0: descoberta e carga explícita da 1.1.4; diagnóstico sintético por ferramenta restrita | [Verificação manual delimitada](../docs/reviews/final-2026-10-02.md); sem ativação implícita ou limpeza destrutiva E2E |
| ChatGPT | Não testado | Orientação textual possível se o ambiente fornecer acesso apropriado; não presumir acesso ao Mac |
| Claude | Não testado | Verificar mecanismo de skills, ferramentas e permissões da instalação escolhida |
| Claude Code | Descoberta, origem e invocação verificadas; respostas sintéticas revisadas em Opus 5.5 | Verificação manual limitada à carga e às respostas; limpeza E2E não testada |
| Grok Build | Descoberta, origem e invocação nativas da 1.1.2 verificadas; uma resposta sem acesso ao Mac alvo | Verificação manual limitada à carga e à resposta; MAC-06 tratado em reteste textual separado da 1.1.3, com ressalva de precisão; sem limpeza E2E |
| Grok Bot | Não testado | Confirmar runtime, ferramentas e identidade da instalação |
| Hermes | Não testado | Confirmar carregamento de skills, perfil e ferramentas autorizadas |

Esta matriz registra evidências do pacote, não descreve exaustivamente as capacidades atuais de cada produto. Há guias documentais para [Claude Code](claude-code.md) e [Grok Build](grok.md); não há conectores executáveis implementados aqui.

Para Newsletter Archiving, consulte os [testes por cliente](../skills/newsletter-archiving/docs/compatibilidade.md). Abertura por caminho, descoberta pelo catálogo e execução da suíte são verificações distintas.

## Contrato de adaptação

Documente: host/versão, localização de instalação, como carrega instruções, ferramentas equivalentes, limitações, forma de autorização, acesso a arquivos e teste realizado. Preserve a separação entre esclarecimento e autorização. Se faltar uma ferramenta, degrade para orientação transparente; nunca declare ação executada sem evidência.

Use um PR por adaptação. Atualize o catálogo somente com o nível realmente observado: `not-tested`, `structural-only`, `manual-verified` ou `automated-verified`, descrevendo exatamente o que foi verificado e em qual ambiente.

## Revisão de adequação

A [revisão cruzada Grok, Claude Code e Codex](../docs/reviews/cross-agent-2026-09-30.md) registra achados, diferenças documentadas e melhorias propostas. Parecer documental isolado não promove compatibilidade. A [rodada de gate](../docs/reviews/gate-2026-09-30.md) registra as evidências adicionais e as limitações que sustentam os estados atuais.

## Ensaio temporário sem sobreposição

Execute na raiz deste clone, com Python 3.9 ou superior. O exemplo cria uma área temporária nova e imprime seu caminho; não modifica instalações pessoais. Escolha `claude-code` ou `grok` no argumento. Não substitua o destino por uma pasta existente.

```bash
python3 - claude-code <<'PYTHON'
from pathlib import Path
import shutil
import sys
import tempfile

host_dir = {"claude-code": ".claude", "grok": ".grok"}[sys.argv[1]]
repo = Path.cwd()
source = repo / "skills" / "limpeza-armazenamento-mac"
assert (source / "SKILL.md").is_file(), "Execute na raiz do catálogo"
assert not any(p.is_symlink() for p in source.rglob("*")), "Revise links simbólicos"
trial = Path(tempfile.mkdtemp(prefix="intentum-skill-trial-"))
destination = trial / host_dir / "skills" / source.name
destination.parent.mkdir(parents=True)
shutil.copytree(source, destination, dirs_exist_ok=False)
for name in ("AGENTS.md", "CLAUDE.md"):
    candidate = repo / name
    if candidate.is_file():
        with (trial / name).open("xb") as output:
            output.write(candidate.read_bytes())
shutil.copytree(repo / "docs", trial / "docs", dirs_exist_ok=False)
shutil.copy2(repo / "README.md", trial / "README.md")
print(trial)
PYTHON
```

`copytree(..., dirs_exist_ok=False)` recusa colisões, inclusive em uma segunda tentativa para o mesmo destino. O diretório temporário não é sandbox: mantenha as permissões do host e limite os ensaios a arquivos sintéticos nele. Não comece varredura do HOME nem monte pastas pessoais. Se instruções copiadas remeterem a recursos não presentes, use o clone canônico na etapa de autoria; não invente seu conteúdo.

A cópia acima é para ensaio. Para uso continuado, escolha conscientemente o escopo de projeto documentado no guia do host, revise o destino e recuse sobreposição; instalação global requer decisão separada. Não há comando de remoção automática. Registre a pasta criada e revise seu conteúdo antes de qualquer descarte.

Registre resultados no [modelo de evidências](../templates/compatibility-evidence.md); para criar ou alterar recursos, siga o [fluxo de autoria](../docs/authoring.md).

[Voltar](../README.md)
