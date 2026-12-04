# Instalação local e atualização

[Início](../README.md) · [Compatibilidade](compatibilidade.md)

A pasta da skill é autocontida: copie scripts, referências, testes, licença e avisos. Não há dependência da instalação pessoal do mantenedor. A versão 1.0.1 está em preparação local; este guia não oferece link de release inexistente.

## Obter e conferir a fonte

Use um checkout do [repositório canônico](https://github.com/matheusallvarenga/intentum-skills), em `skills/arquivamento-de-aulas`, ou um artefato de release quando realmente disponível e conferido. Confirme que a revisão desejada contém a pasta e leia `VERSION`, `SKILL.md`, `LICENSE` e `NOTICE`. Um clone público anterior à integração pode ainda não conter esta preparação.

Não copie gravações ou diretórios operacionais junto com a skill. Confira `python3 --version`: os scripts próprios usam Python 3.9+ e biblioteca padrão. FFprobe/FFmpeg, motor ASR, modelo em cache e CLIs são necessários somente nas etapas que os usam. Não são instalados por este guia.

## Escolher projeto e host

| Host | Destino relativo ao projeto |
|---|---|
| Codex | `.agents/skills/arquivamento-de-aulas` |
| Claude Code | `.claude/skills/arquivamento-de-aulas` |
| Grok CLI/Build | `.grok/skills/arquivamento-de-aulas` |

Confirme a convenção na documentação e versão atual do host. Sintaxe e diretório reconhecido podem variar. Pasta copiada não comprova descoberta, invocação ou execução. Consulte [compatibilidade](compatibilidade.md).

## Copiar sem sobreposição

Execute no terminal local, ajustando os dois caminhos de exemplo para diretórios existentes. Use `codex`, `claude` ou `grok` no terceiro argumento. O exemplo recusa destino existente, inclusive link simbólico; não mescla nem substitui instalações.

```bash
python3 - "/caminho/intentum-skills/skills/arquivamento-de-aulas" "/caminho/projeto" codex <<'PY'
from pathlib import Path
import hashlib
import shutil
import sys

source = Path(sys.argv[1]).expanduser().resolve(strict=True)
project = Path(sys.argv[2]).expanduser().resolve(strict=True)
host_dirs = {"codex": ".agents", "claude": ".claude", "grok": ".grok"}
if sys.argv[3] not in host_dirs or not source.is_dir() or not project.is_dir():
    raise SystemExit("Confirme pasta fonte, projeto e host.")
if (source / "VERSION").read_text().strip() != "1.0.1":
    raise SystemExit("Versão diferente de 1.0.1: confira o guia correspondente.")
for name in ("SKILL.md", "LICENSE", "NOTICE", "scripts", "references"):
    if not (source / name).exists():
        raise SystemExit("Fonte incompleta: " + name)
if any(path.is_symlink() for path in source.rglob("*")):
    raise SystemExit("Fonte contém links simbólicos: revise antes de copiar.")
destination = project / host_dirs[sys.argv[3]] / "skills" / "arquivamento-de-aulas"
for parent in (destination.parent.parent, destination.parent):
    if parent.is_symlink():
        raise SystemExit("Diretório de instalação é link: revise o alvo antes de copiar.")
if source == destination or source in destination.parents:
    raise SystemExit("Destino dentro da fonte: escolha outro projeto.")
if destination.exists() or destination.is_symlink():
    raise SystemExit("Destino já existe. Preserve a instalação e siga Atualização.")
def inventory(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}
before = inventory(source)
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copytree(source, destination)
if before != inventory(destination) or before != inventory(source):
    raise SystemExit("Cópia não confirmada. Preserve ambas e investigue.")
print("Cópia 1.0.1 conferida por SHA-256. Descoberta nativa requer ensaio.")
PY
```

A cópia usa só Python e não chama modelo/rede. Se falhar por permissão ou espaço, preserve o destino parcial e investigue; não rode novamente por cima. O exemplo não configura o host, não instala dependências e não seleciona modelo.

## Verificar carregamento

Abra sessão nova no projeto. Peça leitura do `SKILL.md` instalado, versão encontrada e limites de acesso. No Codex a referência pode ser `$arquivamento-de-aulas`; Claude Code e Grok podem oferecer `/arquivamento-de-aulas`. Confirme no host: reconhecer a expressão não comprova leitura da pasta certa.

Solicite o inventário somente leitura do [guia de uso](uso.md). A partir da pasta instalada, `python3 scripts/aulas_local.py preflight` identifica recursos sem carregar ASR. Não prova funcionamento do motor ou execução nativa pelo agente. Registre descoberta, invocação e comportamento separadamente.

## Atualizar e voltar

1. Confira a versão ativa e preserve a pasta inteira, incluindo alterações locais. Não copie a nova por cima.
2. Prepare o novo pacote em staging fora dos diretórios de descoberta do host; use destino novo e compare inventário/hashes.
3. Encerre tarefas antes da troca. Com a mudança autorizada, mova a pasta ativa para um destino de preservação novo, fora da descoberta. Confira a versão anterior completa.
4. Instale a pasta nova no caminho ativo agora ausente, com cópia sem sobreposição. Abra sessão nova e verifique carregamento.
5. Para voltar, preserve a instalação nova fora da descoberta em outro destino novo; restaure a anterior no caminho ativo ausente, confira seus hashes e abra sessão nova.

Não deixe cópias com o mesmo nome nos diretórios descobertos. Não apague versões para resolver conflito. Se houver cópia parcial, preserve-a em destino separado antes de tentar novamente. Instalação e rollback não alteram arquivos de aula.

## Web, API e outros executores

ChatGPT web, Claude web/API, GrokBot e Hermes podem receber orientação ou usar acesso separado a ferramentas. Copiar a pasta local não instala a skill nesses ambientes nem concede acesso ao computador. Esses fluxos permanecem `not-tested` nesta integração. Anexar arquivos pode transferi-los ao provedor e exige decisão própria; não envie áudio a APIs por fallback.
