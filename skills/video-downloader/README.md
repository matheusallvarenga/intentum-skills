# Video Downloader

**Diga o que quer baixar. O agente resolve o resto e pergunta só o que falta.**

Skill para um agente baixar vídeo, áudio, galeria ou live pública com o comando `dl`. O agente investiga a mensagem antes de perguntar. Você escolhe o modo e, quando quiser, a pasta. Cookies, playlist e gravação de live são autorizações à parte.

Na abordagem INTENTUM, **clareza** é o link, o modo e a pasta. **Conhecimento** é o que cada modo grava e o que ele não alcança. **Atitude** é executar o comando já decidido e conferir o arquivo.

**Versão do pacote: 2.2.2 · preparação local · 27/10/2026.** A release publicada continua a tag `video-downloader-v2.2.1` até haver autorização de push. Autor: Matheus Allvarenga / INTENTUM.

[Repositório oficial](https://github.com/matheusallvarenga/intentum-skills) · [Issues](https://github.com/matheusallvarenga/intentum-skills/issues)

## Comece aqui

1. [Siga o guia visual](docs/guia.html): Terminal sem gastar token, ou uma conversa com o agente. Abra o HTML no navegador. No GitHub, o mesmo arquivo aparece como código.
2. [Instale a pasta e o comando `dl`](docs/instalacao.md).
3. Abra uma conversa. Se você já souber o link e o modo, diga os dois. Exemplo: «Baixa este URL na melhor qualidade.»
4. Se faltar o link ou o modo, o agente pergunta uma coisa por vez e recomenda uma opção.
5. A pasta padrão é `~/Movies/yt-downloaded-videos`. Ela vale quando você não indicar outra.

## O que você recebe

Um arquivo na pasta escolhida. Vídeo em MKV, com o id no nome. Áudio extraído sem esse container. Galeria em subpastas do extrator. Live em arquivo novo, sem abrir um player.

## O que esta skill não faz

Não baixa Netflix, Disney+, Prime Video, Max nem outro fluxo com DRM. Não lê cookies do navegador por conta própria. Não transforma um erro de vídeo em galeria. Não instala um segundo yt-dlp. Não altera a configuração global do yt-dlp além do caminho de saída, e não edita o shell. Não sobe um servidor de download. O guia em HTML é documentação, não uma interface que baixa no lugar do `dl`.

## Requisitos

| Recurso | Necessidade |
|---|---|
| Comando `dl` desta pasta | Obrigatório |
| yt-dlp noturno com extra default, gallery-dl, streamlink, ffmpeg e Deno | Dependências externas, cada uma com a licença dela |
| Pasta de destino com espaço livre | Obrigatório antes de arquivo grande, playlist, live ou VOD longo; conferir o volume dessa pasta |
| macOS no computador da pessoa | Onde o fluxo foi operado; o procedimento de decisão vale em outro host que tenha os mesmos comandos |

A compatibilidade por agente está em [docs/revisao.md](docs/revisao.md). Em 12/10/2026 o Claude Code carregou esta pasta numa sessão. Os outros hosts continuam sem esse ensaio.

## Documentação

| Preciso… | Leia |
|---|---|
| Instalar | [Instalação](docs/instalacao.md) |
| Baixar sem gastar token, ou ensaiar o agente | [Guia](docs/guia.html) |
| Saber o que será perguntado | [Uso](docs/uso.md) |
| Entender o comando | [Roteador](references/roteador.md) |
| Ver o fluxo | [Diagrama](docs/diagrama.md) |
| Limites e cookies | [Segurança](docs/seguranca.md) |
| Casos do protocolo | [Cenários](tests/scenarios.json) |

## Licença

Conteúdo original sob [Apache-2.0](../../LICENSE), com [avisos](NOTICE). Os programas chamados por `dl` permanecem de fora e conservam as licenças deles.
