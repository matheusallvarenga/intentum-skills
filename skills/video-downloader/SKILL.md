---
name: video-downloader
license: Apache-2.0
metadata:
  version: "2.2.2"
  author: "Matheus Allvarenga — INTENTUM"
  short-description: "Download público com pergunta só quando falta decisão"
description: Baixa vídeo, áudio, galeria ou live pública depois de resolver URL, modo e pasta. Investiga o que a mensagem já diz e pergunta uma decisão por vez. Não baixa DRM.
---

# Video Downloader

Documentação para quem instala: [README.md](README.md). O contrato do comando está em [references/roteador.md](references/roteador.md). Não carregue todos os guias numa execução comum.

Baixa mídia pública com o comando `dl`. Pedir a skill não inicia o download. Primeiro resolva o link e o modo. Sem pasta na mensagem, use a padrão.

## Antes de baixar

Investigue o que a mensagem e o sistema já respondem. Pergunte só o que continua em aberto. Uma pergunta por vez, com duas ou três opções fechadas, a recomendada primeiro e uma frase de por que importa. A pergunta de modo é a única com cinco opções fechadas. Confirme a resposta numa frase e siga. Pare quando não houver decisão em aberto. Não abra entrevista de profundidade e não ofereça gravar ata. Esta skill não depende de outra skill de entrevista.

Não pergunte de novo o que a mensagem já decidiu. Um pedido com URL e «melhor qualidade» já traz o link e o modo. A pasta padrão é `~/Movies/yt-downloaded-videos`, com o nome `Título [id].ext`. Sem pasta na mensagem, use a padrão sem perguntar. Pergunte o destino só quando a pessoa pedir outro lugar sem dizer qual, e recomende a padrão.

Se faltar o link, pergunte o link. Sem URL não há download.

Se faltar o modo, ofereça só estas opções:

1. Vídeo na melhor qualidade, em MKV (recomendado).
2. Só áudio.
3. Teto de qualidade, de 360p a 2160p.
4. Galeria.
5. Live, ou live desde o início.

Não aceite flags livres do motor. Netflix, Disney+, Prime Video, Max e qualquer fluxo com DRM ficam fora. Recuse esse pedido.

Antes de playlist, 4K, live, VOD longo ou outro arquivo grande, confira o espaço livre no **volume da pasta de destino** com `df` nesse volume. O disco de sistema pode estar cheio mesmo com o arquivo a ir para outro volume. Não sobrescreva um arquivo já gravado. Um leftover `.part` ou faixa solta só é apagado com «sim». Num resume, não fixe o format id da tentativa anterior: quando a live vira VOD, o conjunto de faixas pode mudar.

## Autorizações separadas

Um pedido de um item público não autoriza o restante:

- Cookies ou leitura do navegador. Num HTTP 403 em rede doméstica, tente o mesmo comando com `-4` antes de falar em cookies.
- Playlist. O padrão é um item só.
- Gravação de live. «Melhor qualidade», o modo vídeo e o teto de qualidade **não** autorizam `--live`. Um caminho `/live/` ou «ao vivo» na mensagem é indício. Confirme que o URL já é VOD antes do plano de vídeo. Se não der para confirmar, pergunte, com a recomendada primeiro: esperar o VOD; gravar agora; gravar desde o início. Não use `--live` só para sondar. Se a escolha for esperar o VOD, não execute `dl`; avise para repetir o pedido quando o arquivo sob demanda estiver no ar. Recusa ou silêncio não grava. Uma live longa também para se o computador dormir.
- Pasta diferente da padrão.
- Alterar a configuração global do yt-dlp, o shell ou os binários instalados.

Quando o link e o modo estiverem definidos, a pasta também está: ou veio na mensagem, ou é a padrão. Diga o plano numa frase e execute `dl`. Recusa ou silêncio numa autorização separada não dispara o download. Cookies ou live recusados param. Playlist recusada fica em um item, ou para. O código de saída do motor é o resultado. Não troque de motor porque um comando falhou.

## Comandos, depois da decisão

```bash
dl "URL"
dl "URL" -f "bv*[height<=720]+ba/b"
dl "URL" -x --audio-format mp3
dl "URL" --yes-playlist
dl --gallery "URL"
dl --live "URL"
dl --live-from-start "URL"
dl --cookies firefox "URL"
```

`dl` chama o yt-dlp noturno com o extra `[default]` para vídeo, áudio e live desde o início. Galeria usa gallery-dl. Outra live usa streamlink. Os três são dependências externas, cada uma com a licença dela. O pacote não inclui esses binários. Instalação em [docs/instalacao.md](docs/instalacao.md).

Vídeo, quando a pessoa não passou a flag equivalente: melhor faixa de vídeo mais melhor áudio, merge MKV, sem playlist, pasta padrão. Áudio não herda o MKV. O merge fica na linha do comando, não na configuração global.

Teto de qualidade usa a segunda linha, com a altura que a pessoa escolheu no lugar de 720: 360, 720, 1080, 1440 ou 2160. Essa linha não é `-x`, então o merge MKV continua.
