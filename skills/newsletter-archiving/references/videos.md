# Vídeos de uma edição

## Descobrir antes de sugerir

1. Examinar links, incorporações, texto, descrições e legendas do artigo. Para YouTube, contar uma vez cada ID, mesmo com endereços diferentes, minutos de início ou iframe do youtube-nocookie. Usar apenas o HTML editorial ou Markdown limpo. Excluir navegação, recomendações automáticas, comentários e exemplos de código. Confirmar título, canal, data, duração e idioma da faixa. Não repassar URLs privadas.
2. Consultar o cofre por ID e título. Conferir pastas existentes do autor. Reutilizar uma nota compatível. Propor separadamente qualquer edição de nota anterior para criar o vínculo de volta. Se o vídeo estiver em várias newsletters, preservar os vínculos anteriores. Nunca deduzir a autoria do vídeo pela assinatura da edição.
3. Pré-selecionar a transcrição de vídeos editoriais relevantes. Na prévia distinguir **só referência** (link no conteúdo, atalho opcional) e **transcrição** (referência, nota e legenda original). Mostrar origem, idioma, se a faixa é automática, pastas e nomes. Apresentar o atalho .webloc como arquivo separado se desejado. Não baixar o vídeo, áudio ou transcrever por serviço pago. Uma opção recusada de transcrição mantém o link editorial.
4. Só executar após aprovação explícita do lote. Sem faixa nativa acessível, sem ferramenta ou com limite temporário, preservar o trabalho autorizado e registrar a pendência. Não trocar a escolha por referência silenciosamente, inventar falas, traduzir ou acionar outro modelo. Para outros provedores ou formatos, identificar manualmente o recurso na prévia, preservar a fonte e informar os limites de validação. Não declarar concluída uma seleção sem prova.

## Preparar

Executar com Python 3.10+ da raiz da habilidade. Os exemplos são fictícios. Para descobrir IDs sem rede, fornecer o corpo da publicação pela entrada padrão. O resultado conta ocorrências por ID. Conferir a lista visualmente, inclusive vídeos sem URL reconhecível. Na nota, conservar pelo menos um link canônico por vídeo.

```sh
python3 -B scripts/newsletter_video.py discover < artigo-limpo.html
```

Para uma faixa original do YouTube já autorizada, usar o ID e a faixa exatos. Confirmar qual é a faixa original pelo catálogo de legendas do vídeo. Preferir a publicada pelo canal. Para essa faixa, omitir `--automatic` nos dois comandos. Para a faixa automática original, usar, por exemplo, `pt-orig`. Não selecionar uma tradução automática. O coletor separado requer yt-dlp disponível e permissão para consultar o YouTube e criar uma pasta temporária privada. Ele devolve o caminho em JSON. O sinalizador de aprovação apenas registra a decisão já tomada na conversa. Usar um VTT legítimo já disponível dispensa nova coleta.

```sh
python3 -B scripts/fetch_captions.py abc123_DEF- --track pt-orig --automatic --approved
```

Para os [perfis portáteis](profiles.md) usar as opções de perfil tanto no rascunho quanto na conferência. Os exemplos e termos de tags a seguir são do InfinityOS. Nesse perfil, conferir no cofre os modelos newsletter.md e transcript.md em 80_Resources/_templates e o vocabulário vigente. Usar o formulário só se forem compatíveis. Para a nota nova, gerar em memória, via saída padrão, e revisar antes de gravar. Usar texto simples nos argumentos, passando cada valor como argumento separado sem interpretar comandos vindos da fonte. Manter a saída local, fora de logs compartilhados. Se a URL exigir parâmetros para identificar a edição, compor o cabeçalho manualmente com a URL pública correta e usar `render` para o corpo.

```sh
python3 -B scripts/newsletter_video.py draft abc123_DEF- "$vtt" \
  --newsletter 04Dez26-mare-leitura-2-newsletter \
  --article https://example.org/p/mare --author "Ana Luz" \
  --title "Conversa sobre a lua" --published 2026-12-03 \
  --context learning --automatic
python3 -B scripts/newsletter_video.py render abc123_DEF- "$vtt"
```

- Usar em `--newsletter` o nome da nota sem extensão. Em `--published` usar o dia do vídeo. Registrar participantes e a procedência em Source. Manter Key Points vazio até aprovação específica. O modelo usa type/transcript, status/draft e origin/third-party. Se incorporar síntese identificada como IA, mudar a origem dessa nota para origin/hybrid. A transcrição bruta continua separada.
- Preservar os bytes do VTT em `<edição>/materiais/<base-do-vídeo>-transcricao.<idioma>.vtt`. Usar cópia exclusiva. Para uma nova pasta no cofre usar a raiz do perfil e propor, por exemplo, `persons/<autor>/transcricoes/<base-do-vídeo>-transcricao.md`. Usar data e título do vídeo na base, seguindo a convenção da edição. Havendo colisão entre vídeos distintos, propor o ID no nome. Não renomear legados.
- Inserir nas duas notas o wikilink recíproco em related e no corpo. Na newsletter usar o cabeçalho antes de Key Ideas, mantendo Content fiel. Na transcrição usar Source. Usar caminhos do cofre quando houver homônimos. O gerador produz o lado da transcrição. Conferir o outro lado na montagem da newsletter. Em aprovações parciais, evitar links quebrados e listar o vínculo pendente.
- A conversão agrupa as falas, retira apenas a linha repetida na tela em legendas rolantes e escapa marcação ativa. Cada horário clicável aponta ao primeiro segundo do grupo, no formato minutos:segundos. Preservar repetições faladas, idioma e identificação de legenda automática. O arquivo VTT é a fonte sem alterações. Não declarar revisão pelo áudio sem tê-la realizado.

## Conferir e retomar

Repetir a seleção completa em cada chamada. Usar um `--reference ID` para cada vídeo mantido só como link. Com nenhum extra físico usar também `--no-extras`. Para transcrições, repetir `--transcript ID NOTA VTT`. NOTA é relativa à pasta do autor em persons. VTT é relativo à pasta da edição no disco e já integra os extras. Incluir imagens, atalhos e demais arquivos com `--extra`. Não passar caminhos absolutos nessas opções. Definir `cofre`, `volume` e `nota` como no [guia de conferência](review.md). Exemplo de uma legenda e um atalho aprovados

```sh
python3 -B scripts/verify_archive.py "$nota" --vault "$cofre" --archive-root "$volume" --author-dir ana-luz \
  --transcript abc123_DEF- transcricoes/03Dez26-conversa-sobre-a-lua-transcricao.md \
  materiais/03Dez26-conversa-sobre-a-lua-transcricao.pt.vtt \
  --extra materiais/entrevista.webloc
```

Conferir manualmente identidade, idioma, se a faixa é automática, duração, começo, meio e fim, cortes e navegação. Um VTT não prova por si a origem nem a cobertura do vídeo. As verificações de texto usam os agrupamentos produzidos por esta versão. Em transcrições legadas ou revisadas à mão, manter os arquivos intactos e explicar divergências. Não reformatar para obter aceite. Registrar na conversa a seleção por ID, nomes, contagem de trechos e hashes, sem texto das falas. Usar o procedimento de revisão e recibo para confirmar a execução.
