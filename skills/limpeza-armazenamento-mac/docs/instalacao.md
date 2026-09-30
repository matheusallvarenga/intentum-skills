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

## Outros agentes

O procedimento é texto portátil, mas descoberta de skills, diretórios, ferramentas de aprovação e controles de perguntas variam. Siga as instruções do seu host; preserve as regras de segurança e troque apenas os adaptadores de ferramenta. Compatibilidade automática com Claude, Gemini e outros hosts não foi testada neste pacote.

## Atualizar ou fazer rollback

Leia o changelog e compare a versão. Preserve uma cópia da pasta instalada fora do diretório de descoberta de skills, em destino privado, antes da substituição autorizada. Não sobreponha personalizações sem revisão. Após atualizar, abra nova conversa e repita o diagnóstico sem mutação. Para rollback, restaure a versão preservada após revisar o motivo da reversão; não restaure uma versão que reintroduza uma falha de segurança conhecida.

## Desativar ou remover

Encerre execuções em andamento. Mova a pasta da skill para um local de arquivo fora do diretório de descoberta e reabra o host; isso é reversível. Exclusão definitiva segue sua política de backup e aprovação. Remover a skill não desfaz limpezas executadas nem remove automaticamente relatórios ou backups. Não apague esses artefatos como parte da desinstalação sem analisá-los.
