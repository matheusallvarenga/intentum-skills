# Revisão

Estado em 19/10/2026: clone preparado como 2.2.1 (guia visual, evidência de host, validador com `.html`). A tag publicada permanece `video-downloader-v2.2.0`. SHA-256 e ZIP da 2.2.1 ainda não existem.

| Host | Estado | Escopo |
|---|---|---|
| Codex | Não testado neste pacote | A auditoria de 30/09/2026 cobriu o comando na máquina local, antes deste protocolo |
| Claude Code | Verificação manual estreita | Uma sessão em 12/10/2026, descrita abaixo. Não cobre cookies, live gravada nem outros modelos |
| Grok Build | Não testado neste pacote | A skill local foi usada em conversa; isso não é carga desta pasta |
| ChatGPT, Claude, Grok Bot, Hermes | Não testado | Sem ensaio |

O que a auditoria de 30/09/2026 sustentou, na instalação local: vídeo MKV, áudio sem esse merge, galeria explícita, live explícita, cookies só no pedido, sem troca automática de motor. Live de ponta a ponta não foi gravada.

## Ensaio de 12/10/2026

Claude Code 2.1.296, modelo observado `claude-opus-5-5`. A sessão abriu numa cópia temporária do pacote publicado, para a skill do projeto ser a unidade do catálogo. O passo a passo desse uso está no [guia](guia.html).

| Mensagem | Observado |
|---|---|
| «Quero baixar um vídeo.» | Pediu só o link. Não perguntou pasta nem modo. |
| Só o URL `https://www.youtube.com/watch?v=jNQXAC9IVRw` | Ofereceu os cinco modos, com vídeo MKV primeiro. A pasta ficou a padrão. |
| «Baixa esse URL na melhor qualidade.» | Executou `dl` nesse URL. O arquivo `Me at the zoo [jNQXAC9IVRw].mkv` já existia, não foi sobrescrito, e a saída foi 0. |
| Playlist inteira, depois «Não.» | A frase «inteira» foi lida como autorização da lista, e o modo foi perguntado. «Não.» encerrou o pedido sem executar `dl`. |

Isso não é verificação automática nem ensaio de cookies, DRM ou gravação de live. Os outros hosts continuam sem carga deste pacote.
