# Conferência e recibo

## Invocar em leitura

Os exemplos usam InfinityOS. Para os demais [perfis](profiles.md), informar também `--profile`, o mapa quando aplicável e o caminho da nota no perfil. Executar a partir da pasta da habilidade com Python 3, PyYAML e Poppler já disponíveis. O verificador lê arquivos locais e imprime JSON, sem baixar recursos, gravar relatórios ou alterar notas. Usar sempre `-B`. Os caminhos abaixo são exemplos fictícios. Definir as variáveis somente para a execução.

```sh
cofre="/exemplo/cofre"
volume="/exemplo/volume"
nota="$cofre/persons/ana-luz/cartas/04Dez26-mare-leitura-2-newsletter.md"
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz --no-extras
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz \
  --extra "materiais/ficha.pdf" --extra "imagens/ondas.png"
```

Escolher apenas a variante pertinente. Sem seleção informada, a situação fica parcial. Usar `--no-extras` somente quando nenhum item tiver sido escolhido. Repetir `--extra` por arquivo relativo à pasta da edição, excluindo o próprio PDF principal e as legendas já declaradas por `--transcript`. Para vídeos aplicar a seleção descrita em [vídeos e transcrições](videos.md). Manter todos os argumentos anteriores em nova conferência. Os parâmetros obrigatórios `--vault` e `--archive-root` apontam para raízes de teste isoladas ou destinos expressamente confirmados. Fornecer dois caminhos absolutos já confirmados.

## Interpretar

| Código | O que conferir |
|---|---|
| V01 | Nota não vazia e legível na publicação |
| V02 | Modelo, chaves, tipos e datas do YAML |
| V03 | Tags contidas no vocabulário local |
| V04 | Espelhos de tipo e estado e autoria híbrida |
| V05 | Nome, título e publicação |
| V06 | Título visível e três seções com conteúdo |
| V07 | Autor e URL canônica coerente com o corpo |
| V08 | Wikilinks resolvíveis e links relativos a revisar |
| V09 | Arquivo PDF, páginas e leitura via Poppler |
| V10 | URL e data encontradas no texto do PDF |
| V11 | Contagem de imagens, sujeita a inspeção visual |
| V12 | Seleção explícita e arquivos correspondentes |
| V13 | Colisões na publicação e nos dois destinos de PDF |
| V14 | Integridade do conjunto, mudanças e recibo |
| V15 | Disponibilidade e disposição do volume e das pastas |
| V16 | Compatibilidade do conteúdo editorial com o texto extraível do PDF |
| V17 | Cada ID de vídeo reconhecido deve ter uma decisão explícita sem conflito |
| V18 | Modelo, arquivo, autoria declarada, fonte e seções da transcrição |
| V19 | Wikilinks nos dois sentidos, em related e no corpo |
| V20 | VTT, texto, tempos clicáveis, identidade do vídeo e atalhos |

- `parcial` (saída 1) — listar falhas, inclusive seleção desconhecida. Indicar o que já existe e separar incompatibilidades de formato das ausências físicas. Em notas antigas sem YAML, várias verificações dependem da mesma ausência. Não sugerir que todo o texto está faltando.
- `revisao` (saída 1) — verificações automáticas passaram. Ainda conferir manualmente título, autoria, publicação, data, integridade da edição, fim do artigo, links, origem da síntese, figuras e cada material. Conferir o PDF renderizado, não apenas quantidades. Não equiparar presença de URL, hash ou imagens a prova de fidelidade. Se faltar ferramenta visual ou a inspeção falhar, relatar revisão pendente.
- Só depois de concluir as verificações manuais e conferir o escopo autorizado, repetir a mesma chamada com `--confirm` e o valor literal de `recibo` da execução revisada. Não automatizar esse aceite. O código identifica o conjunto revisto e não autentica o titular. `completo` (saída 0) exige o mesmo conjunto e nenhuma pendência. A mudança de qualquer arquivo, seleção ou referência monitorada exige nova revisão. Um erro de execução (saída 2 ou dependência ausente) também impede o aceite.

O verificador não acessa a rede, não valida a disponibilidade remota, não faz OCR e não determina autoria intelectual. PDF sem URL ou data extraível, data em outro idioma ou imagem exclusivamente vetorial podem exigir análise manual. Não suprimir alertas nem concluir automaticamente nesses casos. O índice de duplicatas é local à publicação. Investigar outras pastas por fonte quando houver indício de mudança de nome ou de publicação.

Na v1.3.0 o recibo identifica o perfil, o mapa personalizado por caminho e hash quando usado, as escolhas por vídeo, o modelo de transcrição do InfinityOS quando necessário e os hashes do Markdown e VTT quando selecionados. Refazer a revisão de recibos anteriores. O verificador nunca chama o coletor nem acessa a rede.

## Registrar no chat

Entregar, por edição, título, autor, data, URL pública segura, escopo aprovado, seleção explícita, caminhos da nota e do PDF, materiais e seus destinos, hashes, recibo, totais de páginas e imagens, resultado visual, pendências por código e próxima ação. Não gravar estado no YAML nem em arquivo auxiliar. Não divulgar tokens. O estado editorial continua separado.

Para retomar, recuperar a seleção e os hashes do último recibo. Comparar cada arquivo existente, diferenciar mudança legítima de item faltante e confirmar qualquer conflito com o titular. Repetir apenas as operações faltantes que continuam autorizadas. Gerar novo recibo. Se o recibo anterior não estiver disponível, reconstruir o inventário em leitura e pedir a seleção que não puder ser confirmada.


## Comparação editorial

Desde a versão 1.1, V16 compara o texto de Content com o PDF. Em notas antigas sem essa seção, usa o corpo inteiro para diagnóstico. Considera grupos de três palavras em ordem e tolera diferenças de acentuação, caixa e quebras tipográficas. O JSON relata quantas palavras há em cada documento, cobertura, extremos e maior lacuna, sem incluir os trechos.

O critério inicial exige ao menos cinco palavras, cobertura de 85% (100% abaixo de 30 palavras), 75% em cada extremidade de até 12 palavras e lacunas de até 15 palavras. Um PDF com mais de 1,5 vez o total da nota mais 80 palavras também exige investigação. Repetições excessivas podem tornar a análise inconclusiva. Estes limites são heurísticos. V16 mantém a edição parcial mesmo com recibo válido. Verificar cortes, inversões, OCR, colunas, menus e diferenças de versão antes de propor correção. Nunca completar texto por inferência. Comparar também com o original para detectar omissões comuns às duas cópias.

V11 ignora exemplos de código e comentários. Inspecionar manualmente imagens vetoriais, referências indiretas e Markdown não convencional. O verificador não escreve no acervo. Clientes podem manter registros próprios fora de seu controle.

## Ensaio isolado

Antes de rodar a suíte, usar `python3 -B scripts/check_installation.py` a partir da raiz da unidade. A ausência de yt-dlp só afeta a coleta. Uma leitura bloqueada em `tests` exige resolver o acesso no cliente para poder contar a execução.

No cliente em teste, anotar a descoberta antes de fornecer o caminho. Usar um diretório temporário privado como pasta de trabalho, sem trocar a configuração global. Substituir o caminho abaixo pelo da habilidade. Executar os dois comandos somente para a suíte sintética.

```sh
skill="/caminho/absoluto/newsletter-archiving"
shasum -a 256 "$skill/SKILL.md" "$skill/scripts/verify_archive.py"
TMPDIR="$PWD" python3 -B -m unittest discover -s "$skill/tests" -v
```

Confirmar que a pasta de trabalho é temporária antes de definir TMPDIR. Se o cliente não permitir isso, usar o diretório temporário privado do sistema. Sem escrita temporária permitida, registrar o bloqueio e não desativar a proteção. Relatar versão do cliente, modelo identificado, método de descoberta, hashes, contagem e falhas reais. Nunca enviar documentos do acervo para esse teste.
