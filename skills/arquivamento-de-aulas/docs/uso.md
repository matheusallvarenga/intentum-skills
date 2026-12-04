# Usar a skill por etapas

[Início](../README.md) · [Instalação](instalacao.md) · [Segurança](seguranca.md)

Informe objetivo, arquivos disponíveis e destinos. O agente verifica os fatos e pergunta apenas pelas decisões que faltam. Não precisa capturar de novo se o arquivo existe, nem transcrever se deseja apenas arquivar a mídia.

## Clareza: definir a entrega

Exemplos de pedidos:

> Inspecione estas aulas e proponha um plano. Preserve as fontes; faça apenas leituras nesta etapa.

> Transcreva este áudio com o motor local já disponível. Preserve o JSON bruto e entregue texto normalizado como rascunho, com incertezas. Não envie áudio a serviços externos.

> Gere conceitos e chunks desta transcrição, apontando os segmentos de origem. Use apenas ferramentas já autorizadas e informe se a análise textual depende de provedor remoto.

> Copie os arquivos identificados para este destino novo e confira nomes, bytes e SHA-256. Preserve a origem e registre cada destino separadamente.

A política do host pode exigir um controle adicional para comandos. Uma autorização válida não precisa ser repetida sem mudança de alvo, etapa, destino ou risco. Se faltar requisito, o agente explica o que mudou ou qual regra ainda precisa ser atendida.

## Conhecimento: conferir entradas e recursos

O inventário registra identidade de curso/aula, título confirmado, bytes, duração, streams e SHA-256. Arquivos vazios, parciais, ainda crescendo ou com identidade incerta ficam pendentes. Vídeo, áudio e transcrição precisam pertencer à mesma aula. Arquivo somente na nuvem pode exigir download para leitura; confira materialização e espaço.

`preflight` identifica recursos sem carregar modelos. Transcrição exige teste curto autorizado com motor/modelo locais disponíveis na sessão. Falhas de cache, memória ou autenticação não autorizam instalar dependências ou baixar pesos. Confira [terminal e recursos](../references/terminal-e-recursos.md).

## Atitude: executar o escopo pedido

| Etapa | Conferência |
|---|---|
| Captura opcional | Ferramenta autorizada e arquivo final no disco; portal e mídia pública têm fluxos distintos |
| Mídia | FFprobe, decodificação e duração; reprodução real quando disponível |
| Extração | Arquivo novo, codec explícito, relação com a fonte e áudio de arquivo preservado |
| ASR local | JSON bruto, motor/modelo/versão, parâmetros, idioma, offsets e hashes |
| Revisão | Quem confrontou o áudio, intervalos, correções e incertezas |
| Semântica/chunks | Segmentos de apoio, texto exato, cobertura, inferências e validação estrutural |
| Arquivo | Destino montado, capacidade, cópia nova e conferência após reabrir |
| Entrega | Índice, manifesto, achados, limites e próxima ação |

Uma aula por vez é o padrão para ASR, para conter memória. Delegação ocorre quando solicitada, com contexto mínimo e saídas exclusivas. O texto enviado à CLI pode sair da máquina; informe provedor e alcance. O produtor não aprova o próprio conteúdo. Consulte [orquestração](../references/orquestracao.md) para contratos, pins e dry runs.

## O que significa revisão

| Estado | Alcance comprovado |
|---|---|
| Gerada | ASR observado e fonte/parâmetros registrados; fidelidade não homologada |
| Revisada por amostragem | Confronto perceptivo real nos intervalos identificados; não extrapolar ao restante |
| Revisada integralmente | Confronto real de toda a fala/linha do tempo no alcance declarado |

Leitura textual, outro ASR e concordância de modelos não são escuta. O validador confere os segmentos recebidos; não verifica sozinho a duração real da mídia nem se o ASR omitiu fala. Veja [semântica e chunks](../references/semantica-e-chunks.md).

## Entrega e destinos

O manifesto relaciona mídia → áudio → ASR bruto → transcrição normalizada → derivados/revisões. Inclui hashes, parâmetros, estado por tarefa/destino e incertezas. Campos mínimos em [contratos e conclusão](../references/contratos-e-conclusao.md).

Cópia iniciada, concluída e verificada são estados distintos. Reabra cada destino e compare cada arquivo. Em Drive, confira conta, pasta e objeto remoto por ferramenta capaz; pasta sincronizada local não comprova objeto na nuvem. Só nome/tamanho remoto significa verificação parcial. Um destino não confirma os demais.

Uma entrega pode ser **rascunho técnico anotado**, com destinos verificados e revisão acústica pendente. Só declare o lote integralmente concluído quando suas etapas e destinos solicitados estiverem verificados. Limpeza da origem é tarefa separada, nunca automática.

## Pausar e retomar

Peça pausa antes da próxima alteração. O agente registra processo em andamento, último estado comprovado e próxima ação. Na retomada, confira processos, logs, arquivos e efeitos externos antes de repetir: uma tarefa aparentemente travada pode continuar ativa.

Não reutilize tentativa interrompida como nova, altere pins históricos ou reescreva pareceres. Prepare outra pasta/ID após reconciliar o efeito anterior. Major/critical aberto permanece achado; falta de recurso não o resolve. Mudança de transcrição invalida derivados e revisões dependentes.
