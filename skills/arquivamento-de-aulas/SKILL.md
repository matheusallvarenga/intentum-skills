---
name: arquivamento-de-aulas
description: "Arquiva aulas com mídia preservada, transcrição local, semântica e chunks rastreáveis. Use para processar arquivos de aulas ou orquestrar sua captura, revisão e cópia verificada; integra agentes e CLIs quando solicitado."
license: "Apache-2.0"
metadata:
  version: "1.0.1"
---

# Arquivamento de aulas

Entregue um conjunto rastreável por aula: fonte preservada, derivados solicitados, nível real de revisão e evidências de cada destino. Comece na etapa correspondente aos arquivos existentes. Não execute etapas ou lotes que o usuário não pediu.

## Execução local primeiro

Use scripts locais para inventário, hashes, extração, ASR, chunks, cópia e reconciliação. Traga ao contexto apenas contagens, erros e trechos necessários. Guarde logs no diretório de trabalho autorizado. Consulte [terminal e recursos](references/terminal-e-recursos.md) para descoberta, FFmpeg e ASR.

A partir da pasta desta skill, execute `python3 scripts/aulas_local.py preflight`. Para arquivos definidos: `python3 scripts/aulas_local.py inspect --sha256 /caminho/aula.mp4`. Ambos são somente leitura; preflight não importa modelos nem comprova runtime funcional.

Transcrição local com modelo já disponível é o padrão. Teste um trecho autorizado antes da fila; processe uma aula por vez para limitar memória. Falha de motor não autoriza baixar modelo, instalar dependências ou enviar áudio a API. CLIs Codex/Claude/Grok podem usar inferência remota: delegar análise textual não torna o modelo local.

## Adaptar ao host

Confirme executor, conexão, diretório e volumes pretendidos antes de usar ferramentas. Um workspace em nuvem não é o computador do usuário. Use a [matriz e os guias por host](docs/compatibilidade.md); copiar uma pasta não prova descoberta/invocação. Perguntas podem usar o recurso nativo disponível ou texto simples: nenhuma API exclusiva do Codex é requisito. Não altere confiança, autenticação ou configurações globais para forçar um teste.

## Preparar o escopo

Resolva identidade, fonte, etapas, saídas e destinos a partir do pedido e inventário. Quando faltar uma decisão, siga a [triagem guiada](references/triagem-guiada.md): uma pergunta objetiva por vez, com opções concretas e recomendação quando útil; não interprete silêncio, opção pré-selecionada ou consentimento de outra ação como autorização. Pergunte só decisões que não possam ser inferidas. Declare alterações e respeite autorizações existentes; não peça aprovação repetida. Confira espaço, ferramentas e volume montado. Nunca crie uma pasta em `/Volumes` para representar um disco ausente.

Use uma pasta nova por execução e uma tentativa por tarefa. Não sobrescreva original, resultado anterior, contrato ou pin. Confirme equivalência por hash antes de tratar arquivos como duplicados. Não instale/ative plugins nem altere shell/configurações globais por conveniência.

## 1. Receber e identificar

Associe vídeo, áudio e transcrição pela identidade confirmada. Registre nomes, bytes, duração, streams e SHA-256. Arquivos ainda crescendo, `.part`, `.crdownload` ou sem identidade ficam pendentes. Preserve a convenção existente; não renomeie um curso inteiro só para padronizar.

Para um lote novo, uma convenção possível é `m{modulo}a{aula}-{titulo}.mp4`, com `-audio-` e `-transcricao-` nos derivados. Use títulos confirmados e extensão real. O [perfil BCS e origem observada](references/fluxo-observado.md) é opcional, não requisito para outros cursos.

## 2. Capturar quando solicitado

Para arquivo local, pule captura. Para mídia pública, descubra a skill `video-downloader` instalada e leia sua versão ativa antes de usar `dl`; uma versão histórica não determina o comando atual. Portal autenticado exige ferramenta/sessão de captura autorizada; não contorne DRM, exporte cookies ou amplie para o curso inteiro/live. Completed ou Salvar são intermediários: confira o arquivo final no disco.

Captura de portal, download público e Google Drive são integrações assistidas. A skill não inclui downloader privado nem cliente universal de upload; não prometa automação validada onde só há orientação.

## 3. Validar mídia e extrair

Use ffprobe e decodificação por FFmpeg. Compare duração com a fonte quando disponível. Registre início, meio e fim examinados por reprodução quando houver capacidade perceptiva real; não confunda metadados com escuta. Valide faixas: MP4 não garante presença simultânea de áudio e vídeo.

Extraia com `ffmpeg -n`: copie a faixa quando compatível com M4A ou declare conversão/codec. Preserve o áudio de arquivo; WAV PCM mono 16 kHz é derivado para o motor que dele precisar. Confira duração e falhas de decodificação. Não troque extensão para simular conversão.

## 4. Transcrever e revisar

Descubra motor, Python e modelo locais; confirme capacidade com execução curta. Use caminho de cache local e modo offline quando suportado. Salve JSON bruto, parâmetros, idioma, versões e hashes antes de normalizar. TXT/SRT/VTT só conforme solicitado. Em trechos divididos, registre offsets e reconstrua tempos absolutos.

Preserve o literal ASR. Repetições, lacunas, nomes e tempos fora da mídia exigem investigação, não frases inventadas. Alteração textual gera nova versão com antes/depois, segmento, método e evidência. Consenso de ASR e coerência não comprovam fidelidade acústica.

Use os níveis definidos em [contratos e conclusão](references/contratos-e-conclusao.md): gerada, revisada por amostragem e revisada integralmente. Registre quem realmente percebeu o áudio e quais intervalos verificou. Sem essa capacidade, entregue rascunho com incertezas e mantenha a homologação acústica separada.

## 5. Delegar e gerar conhecimento quando solicitado

Leia [orquestração](references/orquestracao.md) para contratos, despachos e retomada. Os scripts portáteis são `handoff.py` (tarefas gravadas pelo executor) e `stdout_task.py` (JSON devolvido pela CLI). Ambos exigem autorização existente para execução; dry run não chama modelo. Contexto mínimo, fontes somente leitura e outputs exclusivos. O produtor não aprova seu próprio conteúdo.

Em revisão, cada entrada revisada precisa corresponder por hash a artefato de dependência fixada. Rubrica/contexto são referências auxiliares. Grave contrato e pins observados fora dos outputs do executor; registre sessão/job real. Rótulo de ator não é autenticação.

Use [semântica e chunks](references/semantica-e-chunks.md). `transcript_tools.py` normaliza, agrupa segmentos e valida texto, cobertura, hashes e referências. Separe paráfrase, inferência, aplicação e incerteza lexical. Chunks por caracteres são base mecânica; fronteiras temáticas exigem análise. Mudança de fonte invalida derivados e revisões dependentes.

Não descarte findings, promova exit code zero a aprovação nem resolva major/critical por autodeclaração. Pare em bloqueio real; preserve tentativas. Uma entrega técnica anotada é possível com gate de conteúdo aberto e escopo explícito.

## 6. Arquivar, reconciliar e entregar

Liste quantidade/bytes antes de copiar; use saídas novas, sem substituição silenciosa. Reabra cada destino e compare nomes, bytes e SHA-256. Registre cópia e verificação separadamente. Hash prova integridade, não completude da aula ou fidelidade.

Para Drive, confira conta, pasta e objeto remoto por CLI/API/conector com capacidade real. Pasta sincronizada local não basta. Registre ID e checksum quando disponível; declare o limite quando não estiver. Um destino confirmado não confirma outro. Limpeza da origem é tarefa separada e nunca automática.

Mantenha manifesto com fonte, derivados, cadeia de hashes, parâmetros de ASR, tarefas/pins, nível de revisão, incertezas, estado por destino e próxima ação. O formato e critérios estão em [contratos e conclusão](references/contratos-e-conclusao.md). Antes de retomar, confira processos, logs, arquivos e efeitos reais; não redispare tarefa interrompida nem repine contrato alterado.

Entregue índice, balanço das etapas solicitadas, destinos comprovados e parecer com pendências. Conclua a skill/pacote técnico sem alegar homologação de cada aula. Só declare um lote integralmente concluído quando suas etapas e destinos solicitados estiverem verificados.
