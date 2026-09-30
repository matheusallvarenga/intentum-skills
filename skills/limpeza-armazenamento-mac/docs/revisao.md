# Revisão integral dos artefatos

Data: 30/09/2026 · pacote local 1.1.2 · publicação ainda não realizada.

[Voltar ao início](../README.md)

## Escopo revisado

A revisão abrangeu todos os três arquivos originais da skill (SKILL.md, metadados e referência histórica), as propostas e autorizações desta conversa, os sete diagramas existentes e o conjunto documental acrescentado. “Integral” descreve cobertura dos artefatos disponíveis, não certificação de segurança em todos os ambientes possíveis.

## Achados e tratamento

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

## Evidências e limites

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
