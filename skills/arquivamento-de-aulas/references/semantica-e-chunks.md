# Transcrição normalizada, semântica e chunks

Use após transcrição e revisão no nível exigido pelo usuário. Não substitua fonte por resumo. Mantenha JSON bruto do ASR, transcrição revisada e derivados separados, com hashes e histórico de correção.

## Preparação local

O helper `scripts/transcript_tools.py` usa somente a biblioteca padrão do Python, não chama modelo/rede e escreve arquivos novos sem sobrescrita:

```bash
python3 "$skill_dir/scripts/transcript_tools.py" normalize --input "$whisper_json" --output "$normalizada_nova"
python3 "$skill_dir/scripts/transcript_tools.py" chunk --input "$normalizada_nova" --output "$chunks_novos" --max-chars 2400 --overlap-segments 1
python3 "$skill_dir/scripts/transcript_tools.py" validate --transcript "$normalizada_nova" --chunks "$chunks_novos" --semantics "$semantica"
```

`normalize` aceita JSON com `segments[{start,end,text}]` de Whisper/MLX compatível e produz `version:1`, `source_sha256` (bytes do JSON recebido) e segmentos com IDs `s000001`, tempos absolutos e texto preservado. Rejeita entradas vazias e tempos inválidos. A normalização não corrige fala nem resolve alucinações. Se houver revisão textual, trate a versão revisada como nova fonte identificada; registre o vínculo e as correções antes de gerar derivados.

`chunk` agrupa segmentos inteiros por limite aproximado de caracteres; não é tokenizador nem segmentação semântica automática. A saída inclui hash da transcrição normalizada, parâmetros e chunks `c000001`, IDs de segmentos, tempos, texto exato, prefixo de sobreposição e marcador `oversized`. Um segmento longo não é truncado para caber. Sobreposição pode aumentar o tamanho; o marcador explicita o limite excedido.

Para chunks semânticos, um agente pode propor fronteiras temáticas a partir dos IDs; não pode reescrever o texto dos chunks. Materialize as fronteiras respeitando o mesmo formato e rode o validador. Use títulos/descrições semânticas separados do campo `text`. Decisões devem preservar contexto de exemplos, definições e relações causais. Quando o destino exigir tokens, use tokenizador local correspondente, se disponível/autorizado; não chame caracteres de tokens.

## Estrutura semântica

O executor recebe transcrição normalizada e instrução para produzir JSON com:

- `transcript_sha256`: hash dos bytes da transcrição normalizada.
- `items`: objetos com `id`, `kind`, `title`, `statement`, `segment_ids` e `inference` booleano.
- `kind` pode representar tópico, conceito, entidade, relação, definição, exemplo, procedimento ou dúvida; escolha vocabulário coerente com o curso.

Cada afirmação aponta aos segmentos que a sustentam. Diferencie reprodução da fala de inferência e aplicação proposta. Para relações, identifique os conceitos relacionados no enunciado ou em campos adicionais, sem inventar evidência. Preserve contradições e incertezas. Não promova o que o professor disse a fato externo verificado sem pesquisa específica autorizada. Não crie embeddings, banco vetorial, taxonomia global ou publicação por inferência do pedido de chunks.

## Validação e auditoria

O validador confere hash da transcrição, ordem, cobertura de todos os segmentos, texto exato, limites temporais, IDs e duplicação apenas no prefixo de sobreposição declarado, correspondente ao sufixo anterior. Para semântica, confere itens, relações from/to, rótulos, referências de segmentos e flags de inferência; não avalia se o significado foi fiel. Sobreposições temporais materiais do ASR são reportadas. Resíduos numéricos menores que 1e-6 s não são classificados como sobreposição; a tolerância não altera timestamps nem descarta fala.

Os relatórios retornam `fidelity_validated:false` e, ao conferir semântica, `semantic_accuracy_validated:false`. Um auditor separado deve verificar as afirmações contra os segmentos e a revisão de áudio correspondente. A cobertura de 100% significa todos os segmentos da transcrição fornecida; não comprova que o ASR transcreveu toda a fala da aula. O auditor também reconfirma o hash do JSON bruto indicado por `source_sha256` e sua correspondência à mídia/execução registrada.

Registre em relatório: critérios, arquivos/hashes examinados, trechos/IDs checados, achados com severidade, evidência e impacto, correções e limitações. Um conceito sem apoio é achado, não autorização para reescrever a fonte. Após correção da transcrição, normalize novamente e invalide semântica/chunks/revisões dependentes. Entrega integral depende de todos os gates solicitados, não apenas de `validate` terminar com código zero.

Quando houver divergência lexical entre ASRs, registre-a separadamente da flag inference: uma paráfrase pode ser literal à fonte primária e ainda herdar um token incerto. Campos como source_uncertainty_ids podem apontar ao catálogo do lote. Não substitua a fala por votação de modelos ou coerência contextual. Uma correção posterior da semântica exige revisão independente do novo hash ou de um delta explicitamente delimitado. source_sha256 na transcrição normalizada é o hash do JSON bruto recebido, não o hash do áudio; a cadeia mídia → ASR bruto → normalizado → derivados deve constar do manifesto.

## Capítulos temáticos e blocos mecânicos

Quando os chunks têm títulos temáticos, o CLI validate também confere que cada capítulo da semântica corresponde ao chunk na ordem, no título e nos IDs inicial/final. Títulos parciais e limites divergentes bloqueiam. O código não exige que capítulos tenham os mesmos IDs dos chunks: c04 e c000004 podem apontar ao mesmo intervalo.

Chunks gerados por caracteres não têm título; capítulos temáticos podem agrupar esses blocos de outra forma. Nesse caso a checagem de correspondência não se aplica, sem dispensar cobertura/texto/referências. O relatório declara chapter_chunk_alignment=not_applicable_to_mechanical_chunks. Não adicione títulos artificiais só para fazer o validador passar.

Na semântica, relations usam from/to de itens existentes, relation não vazio, segment_ids válidos e inference booleano. Campos adicionais podem separar source_paraphrase de editorial_hypothesis e source_uncertainty_ids. A validade desses vínculos estruturais não torna as afirmações verdadeiras; o relatório deve conservar a revisão de conteúdo separada.

## Duração da mídia é conferência separada

O CLI validate não recebe o arquivo de mídia nem sua duração. Ele valida tempos internos, cobertura e referências da transcrição fornecida; não impede sozinho que o último segmento ultrapasse a duração real do WAV. Compare início/fim dos segmentos com a duração observada pelo ffprobe e registre qualquer excesso ou lacuna. Não corte timestamps nem descarte palavras por palpite para caber na mídia. Um pequeno excesso, como 20 ms observado no teste real, permanece anotado até a conferência acústica.
