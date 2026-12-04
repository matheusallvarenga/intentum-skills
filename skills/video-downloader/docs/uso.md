# Uso

O agente olha a mensagem antes de perguntar.

| A mensagem já tem | O agente não pergunta |
|---|---|
| Um URL | O link |
| Melhor qualidade, só áudio, galeria, live ou um teto como 720p | O modo |
| Uma pasta | O destino |

Sem pasta na mensagem, vale `~/Movies/yt-downloaded-videos`. O agente não pergunta. Pergunta o destino só quando a pessoa pede outro lugar sem dizer qual, e recomenda a padrão.

O que ainda falta, fora essa pasta omitida, entra numa pergunta, com a recomendação primeiro. A pergunta de modo é a única com cinco opções fechadas. As outras ficam em duas ou três.

Modos fechados: vídeo na melhor qualidade em MKV; só áudio; teto de 360p a 2160p; galeria; live, ou live desde o início.

Um item público não autoriza cookies, a playlist inteira, gravar uma live nem outra pasta. «Melhor qualidade» e o teto não gravam live. Um caminho `/live/` ou «ao vivo» na mensagem é indício. O agente confirma que já é VOD antes do plano de vídeo. Se não der para confirmar, pergunta se espera o VOD (recomendado), grava agora ou desde o início. Cada um desses pedidos é uma pergunta separada. Recusa ou silêncio não dispara o download. Cookies ou live recusados param. Playlist recusada fica em um item, ou para.

Antes de arquivo grande, o espaço é medido no volume da pasta de destino. Um leftover `.part` só some com «sim». Se a escolha for esperar o VOD, o agente não executa `dl`.

Exemplos:

> Baixa https://www.youtube.com/watch?v=jNQXAC9IVRw na melhor qualidade.

O agente confirma vídeo MKV na pasta padrão e executa.

> Quero baixar um vídeo.

O agente pede o link. O modo fica para a pergunta seguinte. Sem pasta indicada, vale a padrão.
