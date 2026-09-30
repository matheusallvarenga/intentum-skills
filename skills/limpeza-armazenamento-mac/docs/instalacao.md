# Instalação, atualização e remoção

[Voltar ao início](../README.md)

## Instalação manual no Codex

1. Obtenha a pasta `limpeza-armazenamento-mac` do [repositório oficial](https://github.com/matheusallvarenga/intentum-skills), no caminho `skills/limpeza-armazenamento-mac`. Confira origem, versão e licença antes de instalar; a presença dos arquivos nesse destino deve ser verificada após a publicação.
2. Leia `SKILL.md`. Verifique que o conteúdo corresponde à versão esperada.
3. Copie a pasta inteira para o diretório de skills do seu Codex. Neste ambiente, usa-se `~/.codex/skills/`; se houver `CODEX_HOME` personalizado, use o diretório de skills dessa instalação.
4. Preserve a estrutura abaixo e evite duas cópias ativas com o mesmo nome.
5. Abra uma nova conversa ou recarregue o host conforme necessário e invoque `$limpeza-armazenamento-mac`.

```text
limpeza-armazenamento-mac/
  SKILL.md
  VERSION
  README.md
  CHANGELOG.md
  CONTRIBUTING.md
  agents/openai.yaml
  docs/
  diagrams/
  references/fluxo-observado.md
```

Para uma primeira instalação, a partir da pasta que contém a skill baixada, este exemplo usa Python 3 **somente como utilitário opcional de cópia**, abortando se o destino já existir:

```python
from pathlib import Path
import os
import shutil

source = Path.cwd() / "limpeza-armazenamento-mac"
base = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
target = base / "skills" / source.name
if not (source / "SKILL.md").is_file():
    raise SystemExit("Pasta de origem inválida")
if target.exists():
    raise SystemExit("Destino existente: revise a atualização antes de substituir")
target.parent.mkdir(parents=True, exist_ok=True)
shutil.copytree(source, target)
print(target)
```

Não execute de uma pasta aleatória: `source` precisa apontar para a cópia baixada. Também é possível copiar pelo Finder, sem Python. Não é necessário usar `sudo`, instalar um MCP ou adicionar chaves de API.

## Confirmar que foi reconhecida

Peça: “Use $limpeza-armazenamento-mac e descreva o escopo antes de iniciar, sem mover arquivos”. O agente deve reconhecer diagnóstico, perguntas guiadas e autorizações separadas. Se não reconhecer, indique explicitamente o caminho de `SKILL.md` e confirme suporte do host a skills locais. Se o host não puder acessar o Mac, a orientação será manual, não diagnóstico verificado.

## Claude Code e Grok Build

As instruções abaixo descrevem instalação manual; não são evidência de descoberta ou execução já testada nesses hosts. Obtenha a mesma pasta completa da skill, confira origem/versão/licença e escolha **um** destino por host. Antes de copiar, confira se já existe uma instalação com o mesmo nome; não a sobreponha.

| Host | Escopo do projeto | Escopo pessoal | Invocação |
|---|---|---|---|
| Claude Code | `.claude/skills/limpeza-armazenamento-mac/` | `~/.claude/skills/limpeza-armazenamento-mac/` | `/limpeza-armazenamento-mac` |
| Grok Build | `.grok/skills/limpeza-armazenamento-mac/` | `~/.grok/skills/limpeza-armazenamento-mac/` | `/limpeza-armazenamento-mac` |

Para um primeiro ensaio, prefira um projeto temporário vazio com o destino do host escolhido, sem dados pessoais. Copie a pasta inteira pelo Finder ou ferramenta equivalente que recuse colisões. Abra o host nesse projeto e verifique a listagem/autocompletar de skills; no Grok, consulte `/skills`. Invoque o nome acima e peça: “Confirme o ambiente e o alvo; apresente apenas o escopo, sem inventariar, escrever, mover ou excluir arquivos”. Guarde separadamente evidência de descoberta e da resposta. Conseguir copiar a pasta, ou ver `/context`, não comprova descoberta nem comportamento seguro. Caminho explícito de `SKILL.md` é fallback de leitura, não prova de descoberta automática.

O Grok também pode descobrir skills compartilhadas de outros diretórios; confira colisões antes de instalar outra cópia. `agents/openai.yaml` é apresentação específica do Codex. Não acrescente `allowed-tools` para fazer a skill “funcionar”: no Claude esse campo pode preaprovar chamadas; no Grok não concede nem restringe ferramentas. Este pacote preserva permissões do host e não fixa modelo nem altera sua configuração.

Fontes consultadas em 30/09/2026: [Claude Code Skills](https://code.claude.com/docs/en/skills) e [Grok Build Skills](https://docs.x.ai/build/features/skills-plugins-marketplaces). Reconfira as instruções quando o host mudar.

## Claude web/API, Cowork, Grok web/Bot e outros ambientes

Esses ambientes não devem ser tratados como instalações locais de CLI: upload, descoberta, campos aceitos e acesso a arquivos dependem do produto e da conta. Antes de usar, confira o mecanismo documentado do host e as ferramentas efetivamente disponíveis. Não envie arquivos pessoais ou backups para instalar esta skill; o pacote de instruções é suficiente. A documentação de CLI acima não promete compatibilidade com upload web/API, Cowork ou Bot.

Em nuvem, VM ou conexão remota, confirme a máquina e o volume que as ferramentas acessam. Sem acesso comprovado ao Mac pretendido, use orientação manual, sem alegar diagnóstico verificado. Não é necessário escolher o modelo “mais novo” para instalar: registre modelo solicitado e observado nos ensaios e só anuncie suporte com evidência do host real.

## Atualizar ou fazer rollback

Leia o changelog e compare a versão. Preserve uma cópia da pasta instalada fora do diretório de descoberta de skills, em destino privado, antes da substituição autorizada. Não sobreponha personalizações sem revisão. Após atualizar, abra nova conversa e repita o diagnóstico sem mutação. Para rollback, restaure a versão preservada após revisar o motivo da reversão; não restaure uma versão que reintroduza uma falha de segurança conhecida.

## Desativar ou remover

Encerre execuções em andamento. Mova a pasta da skill para um local de arquivo fora do diretório de descoberta e reabra o host; isso é reversível. Exclusão definitiva segue sua política de backup e aprovação. Remover a skill não desfaz limpezas executadas nem remove automaticamente relatórios ou backups. Não apague esses artefatos como parte da desinstalação sem analisá-los.
