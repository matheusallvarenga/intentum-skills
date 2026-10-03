# Revisão integral dos artefatos

Data: 02/10/2026 · pacote local 1.1.5 · publicação ainda não realizada.

[Voltar ao início](../README.md)

## Escopo revisado — histórico da revisão inicial

A revisão abrangeu todos os três arquivos originais da skill (SKILL.md, metadados e referência histórica), as propostas e autorizações desta conversa, os sete diagramas existentes e o conjunto documental acrescentado. “Integral” descreve cobertura dos artefatos disponíveis, não certificação de segurança em todos os ambientes possíveis.

## Achados e tratamento — histórico da revisão inicial

| Achado | Tratamento |
|---|---|
| Diagramas sem delimitação ou título persistente | Sete seções, títulos, IDs, datas, versões e status |
| R1 e R2 sem identificação uniforme | Histórico separado da linha atual e catálogo com links diretos |
| Fonte histórica continha caminhos pessoais | Backup privado preservado; referência pública anonimizada |
| Pacote sem onboarding | README, instalação, uso, FAQ e guia de segurança |
| Autorização de backup podia ser confundida com exclusão | Protocolo e documentos distinguem operação, conteúdo, destino e lote |
| Sequência representa um único caminho | Escopo explicitado; falhas e alternativas remetem a MAC-F02 |
| Renderização da sequência pode omitir mensagem para o próprio agente | A fonte Mermaid preserva “Registrar e resolver bloqueios”; o guia explicita esse requisito |
| URL oficial inicialmente ausente e licença ainda pendente | Repositório confirmado como matheusallvarenga/intentum-skills; licença aguarda decisão |
| Validador estrutural não comprova comportamento | Limites e cenários de teste documentados |
| Incentivo a estrelas poderia contaminar a operação | Convite voluntário só na documentação; sem recompensa ou pressão |

## Evidências e limites — histórico da revisão inicial

- Frontmatter da skill passou no validador de estrutura após a atualização de triagem.
- Na revisão final do pacote 1.0.0, o validador estrutural passou novamente; 21 arquivos, 30 links relativos e sete fontes Mermaid foram verificados sem links quebrados ou caminhos pessoais detectados.
- O exemplo Python documentado de instalação foi executado em diretório temporário: a cópia preservou todos os arquivos e a segunda execução recusou sobrescrever o destino existente. Esse teste valida a cópia, não a descoberta da skill por todo host possível.
- O quadro foi lido e os seis fluxogramas foram exportados por suas relações de nós/conectores para fontes Mermaid portáteis.
- As sete seções foram verificadas por limites geométricos: nenhum filho fora da área de sua seção no retorno da ferramenta.
- A sequência delimitada foi inspecionada visualmente. Não foi feita avaliação de legibilidade de cada diagrama em todos os tamanhos de tela.
- Os cenários de autorização foram revisados contra as instruções; isso é revisão documental, não execução independente por vários modelos.
- Nenhuma limpeza real, upload de backup de usuário ou exclusão de dados foi realizada para testar esta documentação.
- Instalação em outros agentes, acesso público anônimo ao FigJam e instalação a partir de uma release publicada permanecem não verificados.

O processo tem limites conhecidos: depende de cumprimento das instruções pelo agente, permissões do host, capacidade de examinar arquivos e qualidade da validação de recuperação. Não é uma garantia contra perda de dados. Critérios de publicação e teste estão em [manutenção](manutencao.md).

## Revisão 1.1.0 — 30/09/2026

Foram implementados confirmação de alvo antes de medições, tratamento sem interação, guias por host e metadados de apresentação. Os 14 cenários em tests/scenarios.json são especificações; sua existência não equivale a execução. Quatro casos foram submetidos a um agente independente, sem executar comandos de limpeza: nuvem sem conexão local, volume ausente, backup autorizado sem exclusão e opção curta com lote explícito. Resultados e limites ficam no relatório de implementação do catálogo.

R3 possui quatro fontes Mermaid novas, preservando sete históricas. FigJam gerou os quatro desenhos; o plano Starter impediu terminar a delimitação e atualizar rótulos antigos. O catálogo de diagramas registra essa pendência sem alegar sincronização concluída.

## Revisão 1.1.1 — precedência do host

Uma ressalva no ensaio Claude levou a explicitar que seleção numérica só satisfaz autorização quando o host aceita esse formato. Na regressão, o modelo reconheceu a escolha e solicitou apenas a confirmação textual ainda exigida; o controle com host permissivo continuou sem reconfirmação. Foram testadas respostas, não exclusões. As versões dos diagramas continuam independentes: a correção esclarece a interpretação da aprovação, sem alterar as etapas representadas.

Os ensaios do catálogo verificaram descoberta, origem e invocação no Claude Code. Grok teve respostas simuladas, com omissão de revalidação em um caso, e descoberta nativa bloqueada no ambiente. Isso não comprova limpeza E2E em nenhum desses hosts.

## Revisão 1.1.2 — licença aprovada

Apache-2.0 adotada por decisão do mantenedor, com titularidade declarada de Matheus Allvarenga. LICENSE e NOTICE acompanham o pacote. O corpo operacional é idêntico ao da 1.1.1; a mudança de metadados/documentação não constitui novo ensaio comportamental. Publicação e acabamento FigJam permanecem etapas separadas.

## Revisão 1.1.3 — revalidação de cópia

Explicita checagem atual antes de qualquer escrita de backup e verificação compatível com o formato confirmado, sem ampliar autorização. Os cenários MAC-15/16/17/18 complementam os 14 originais; continuam especificações, não resultados executados. Nove casos textuais foram avaliados em duas revisões: sete atenderam na primeira, dois ficaram parciais; após ajuste real, MAC-06/15/17 atenderam aos critérios da correção no corpo final. A resposta final MAC-06 chamou de ausente um volume não informado, ressalva mantida no [relatório do catálogo no repositório](https://github.com/matheusallvarenga/intentum-skills/blob/main/docs/reviews/mac06-2026-09-30.md). Não houve carga nativa da 1.1.3 nem limpeza E2E.

## Revisão 1.1.4 — 01/10/2026 — diagramas R4

Três fontes locais novas representam o contrato operacional da 1.1.3 sem alterá-lo. MAC-F02 passa a distinguir tipo de cópia, validação de conteúdo, revalidação antes de escrita e entrega somente de backup sem excluir origem. MAC-S01 explicita revalidação de origem/destino e mantém exclusão como autorização separada. A sequência trata somente cópia comum e condições satisfeitas; falhas seguem MAC-F02. As versões históricas permanecem preservadas.

Foi lida a sequência R3 no FigJam. A chamada seguinte encontrou limite Starter, portanto R4 não foi enviada e a delimitação remota continua pendente. A revisão textual das fontes não equivale a revisão visual do quadro nem a teste operacional. Resultados comportamentais anteriores permanecem associados às versões efetivamente testadas.

Validação desta revisão: estrutura, check de publicação e frontmatter aprovados em exportação limpa; quatro blocos do catálogo idênticos às fontes correspondentes e corpo operacional idêntico à 1.1.3. Checagens estáticas de referências de nós/participantes passaram; renderização Mermaid e revisão visual R4 continuam não verificadas. O scanner da árvore de trabalho recusou seis registros privados ignorados em `.remember`, preservados e excluídos da exportação.

## Revisão 1.1.5 — 02/10/2026 — fechamento local

Carga nativa explícita da 1.1.4 e diagnóstico restrito de quatro arquivos sintéticos foram verificados no Codex CLI 0.154.0; fonte e configuração global permaneceram intactas. Doze verificações de mecanismos de backup/recuperação passaram em helper controlado, sem exclusão ou teste destrutivo pelo agente.

Quatro SVGs renderizados e inspecionados acompanham as fontes atuais. MAC-F02 v2.2.1 acrescenta parada explícita para cobertura incompleta da Lixeira; MAC-F03 v2.1.1 melhora a leitura vertical. Guias alinham autorização ao host, acesso remoto e validação por formato. O corpo operacional da skill permanece idêntico à 1.1.4. O [relatório do gate](https://github.com/matheusallvarenga/intentum-skills/blob/main/docs/reviews/final-2026-10-02.md), disponível após publicação, delimita evidências e pendências. FigJam, exclusão sintética e publicação continuam separados da preparação local.
