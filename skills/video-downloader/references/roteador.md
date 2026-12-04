# Roteador

`scripts/dl` escolhe o motor. Não o adivinha pelo erro.

| Pedido já autorizado | Comando | Motor |
|---|---|---|
| Vídeo | `dl "URL"` | yt-dlp, melhor vídeo e áudio, MKV, um item |
| Teto de altura | `dl "URL" -f "bv*[height<=720]+ba/b"` | yt-dlp, MKV; 720 é a altura escolhida: 360, 720, 1080, 1440 ou 2160 |
| Áudio | `dl "URL" -x` | yt-dlp, sem merge MKV |
| Galeria | `dl --gallery "URL"` | gallery-dl, dentro da pasta de destino |
| Live | `dl --live "URL"` | streamlink, arquivo novo |
| Live desde o início | `dl --live-from-start "URL"` | yt-dlp |

A pasta padrão é `$HOME/Movies/yt-downloaded-videos`. O nome do vídeo e do áudio é `%(title)s [%(id)s].%(ext)s`.

Antes de arquivo grande, o espaço é medido no volume dessa pasta. «Melhor qualidade» e o teto não escolhem a linha Live. Um caminho `/live/` só segue a linha de vídeo depois de confirmado como VOD. Leftover `.part` não entra no roteador: só some com «sim».

Um valor de opção não troca o motor. Playlist só com a flag explícita. Cookies de navegador não vão para o streamlink. A configuração global do yt-dlp guarda o caminho de saída e não o formato.
