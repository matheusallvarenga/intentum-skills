# Instalação

1. Copie a pasta `video-downloader` para o diretório de skills do host, sem sobrescrever uma pasta homônima.
2. Copie `scripts/dl` para um diretório do `PATH`, com permissão de execução. O nome do comando é `dl`.
3. Instale, fora deste repositório, o yt-dlp noturno com o extra default, o gallery-dl, o streamlink, o ffmpeg e o Deno. Não instale um segundo yt-dlp pelo gerenciador do sistema enquanto o noturno for o escolhido.
4. Abra uma conversa nova e invoque a skill pelo nome `video-downloader`.

O script usa `$HOME`. A configuração global do yt-dlp, se existir, fica só com o caminho de saída. Formato, cookies e archive não entram nela.

Atualização dos motores, quando você decidir: o atualizador de cada instalador, não o atualizador embutido do binário standalone do yt-dlp.

A origem publicada é a tag `video-downloader-v2.2.2`. Pasta `skills/video-downloader` em https://github.com/matheusallvarenga/intentum-skills. O Claude Code teve uma verificação manual estreita em 12/10/2026, sobre o `scripts/dl` que esta versão conserva. Os outros hosts não carregaram este pacote. O ramo esperar-VOD não entrou nesse ensaio.
