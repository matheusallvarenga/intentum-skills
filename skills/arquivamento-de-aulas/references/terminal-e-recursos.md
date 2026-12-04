# Terminal e recursos locais

Leia só a seção necessária. Descubra caminhos nesta máquina a cada execução; exemplos usam variáveis definidas a partir do pedido. Scripts próprios requerem Python 3.9+ e biblioteca padrão. A supervisão de processos dos transportes usa POSIX (macOS/Linux); Windows não foi validado. ffprobe/ffmpeg, motor ASR e CLIs são dependências opcionais conforme etapa, não instaladas pela skill.

## Inventário

```bash
python3 "$skill_dir/scripts/aulas_local.py" preflight
python3 "$skill_dir/scripts/aulas_local.py" inspect --sha256 "$video"
df -h "$destino_existente"
```

O preflight informa executáveis, shebangs e caches candidatos, sem inicializar motores ou usar rede. Inspeção aceita arquivos explícitos e rejeita parciais/vazios; calcula SHA-256 em blocos e detecta alteração durante a leitura. Código zero indica inspeção, não qualidade perceptiva.

Use subprocess com listas de argumentos, sem eval. URLs assinadas, cookies e credenciais não entram em logs. Salve logs completos e mostre ao modelo apenas resumo/erro relevante. Se o volume for necessário, confira a montagem antes de criar subpastas.

## FFmpeg

```bash
ffprobe -v error -show_entries format=duration,size:stream=index,codec_type,codec_name,sample_rate,channels -of json "$video"
ffmpeg -nostdin -hide_banner -v error -xerror -i "$video" -map '0:v?' -map '0:a?' -f null -
ffmpeg -nostdin -hide_banner -n -i "$video" -map 0:a:0 -vn -c:a copy "$audio_m4a"
ffmpeg -nostdin -hide_banner -n -i "$audio" -vn -ac 1 -ar 16000 -c:a pcm_s16le "$wav"
```

M4A exige codec compatível (por exemplo AAC); se não for, escolha conversão explícita e registre. Decodificação sem erro não prova aula completa ou fala audível. Registre início, duração e offset de recortes. Use -n e pasta nova; não reutilize wrappers com -y sem conferir seus efeitos.

## ASR local

1. Localize o motor sem importar modelos no preflight. PATH e Python da CLI podem ser diferentes do python3 da sessão.
2. Confira interface, memória, cache íntegro e arquivos de pesos. Passe caminho local, não ID que possa baixar modelo.
3. Execute trecho real curto na mesma modalidade de execução pretendida. Metal pode falhar sob sandbox e funcionar fora dele; isso exige observação, não suposição.
4. Uma instância ASR por vez como padrão. Grave JSON bruto, tempo decorrido, modelo, parâmetros e relação com o áudio.

Exemplo para Whisper com checkpoint local e português confirmado:

```bash
whisper "$audio" --model "$checkpoint_local" --device cpu --fp16 False --language pt --task transcribe --condition_on_previous_text False --output_dir "$saida_nova" --output_format all --verbose False
```

Confira --help da instalação antes de usar o exemplo. Para MLX, descubra as flags reais e use diretório de snapshot local. Para faster-whisper, descubra o Python que contém o pacote; use caminho local, local_files_only=True, download_root já existente quando aplicável e modo offline do cache. Não baixe modelos por fallback.

O piloto histórico validou ASR contínuo MLX large-v3-turbo e faster-whisper-small CPU/int8 neste Mac; isso não garante os runtimes em outra sessão. Condicionamento ao texto anterior e alinhamento de palavras já produziram repetições/segmentos inválidos: audite a saída concreta, sem tornar um parâmetro uma garantia universal.

## Recursos complementares

| Recurso | Quando usar |
|---|---|
| video-downloader instalado | Mídia pública autorizada; ler versão e implementação ativa. |
| whisper-transcription existente | Quando seu wrapper local e Python forem úteis; inspecionar código e bootstrap antes. |
| FFmpeg e agentes de vídeo/timestamps | Trechos, corrupção ou sincronismo que exijam investigação específica. |
| Codex, Claude, Grok | Análise e revisão textual por CLI autenticada; não são ASR local. |
| Plugins Companion/Grok | Alternativa à CLI direta quando capacidade/conector forem necessários; usar setup e job real. |
| Drive CLI/API/conector | Apenas quando suportar a operação e confirmação do objeto remoto. |

Descubra skills pelo catálogo e diretórios autorizados; ferramentas pela sessão/PATH; agentes pela ferramenta nativa. Leia só o recurso pertinente. Scripts de terceiros podem instalar dependências mesmo em --help: inspecione antes. Autenticação e sessão funcional precisam de teste real autorizado, não de PATH. Nenhum recurso desta tabela é instalado, ativado ou exigido em todos os lotes.

## Arquivo e retomada

Cópia nova com Python/rsync sem --delete e sem sobrescrever. --ignore-existing não comprova integridade. Compare cada arquivo após a cópia; destino ausente, disco cheio e divergência de hash bloqueiam aquele destino. Não migre uma operação de escrita incerta para outra superfície antes de confirmar o efeito.

Não há mecanismo de sincronização remota ou cliente Drive embutido nesta versão. Captura/Drive são fluxos assistidos; o manifesto deve declarar o método observado e o que foi confirmado.

## Leituras bloqueadas e pastas sincronizadas

Se leitura/importação parar sem saída, confira processos e estado do arquivo antes de culpar o motor. Em macOS, arquivos de provedores sincronizados podem estar dataless e aguardar hidratação. Use uma pasta operacional local materializada; preserve tentativas e transfira o trabalho para uma pasta nova verificada, sem apagar nem repinar o histórico. Não reexecute um modelo que ainda esteja ativo. Falha de autenticação, timeout de provedor e impedimento de inicialização pela sandbox são estados diferentes; registre cada um e use apenas alternativas já autorizadas.
