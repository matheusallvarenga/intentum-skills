# Captura, seleção e destinos

## Identificar antes de salvar

1. Usar a URL, o texto, o e-mail ou o arquivo apontado pelo titular. Se houver uma edição web equivalente acessível, preferir a página canônica. No Chrome, usar a prévia do Obsidian Web Clipper e copiar os campos sem salvar um rascunho duplicado. Se indisponível, extrair o artigo visível com a ferramenta autorizada ou usar o conteúdo fornecido.
2. Comparar título editorial, autor, publicação, data, URL e início/fim da edição. Preferir o título exibido no artigo ao da aba e ao do diálogo de impressão. Não assumir que a data de recebimento, de criação ou de impressão é a publicação. Em caso de dúvida sobre autor, data ou edição, pedir a confirmação que falta. Não tentar acessar conteúdo bloqueado.
3. Preservar o link canônico. Remover parâmetros de rastreamento conhecidos quando não mudarem a edição. Nunca expor URLs privadas assinadas, IDs de assinante ou tokens no recibo. Se só existir uma URL individual, pedir um endereço seguro ou manter a pendência. Uma edição sem URL pública pode ter prévia, mas a verificação automática de correspondência ficará pendente.
4. Pesquisar pela fonte, título, data e autor, inclusive em notas sem YAML, nomes antigos e nas duas organizações de PDF. Distinguir o link da fonte de referências em outras edições. Reutilizar itens confirmados. Diante de revisão do artigo, nome ocupado, duplicatas ou identificação inconclusiva, mostrar diferenças e preservar os arquivos.
5. Limpar apenas a interface da página, menus, login, avisos de cookies e cartões automáticos de navegação. Resolver URLs relativas em relação à edição, preservar links e imagens editoriais remotos e retirar rastreadores individuais. Não apagar chamadas editoriais. Não executar scripts, macros ou comandos de anexos.

## Planejar destinos

- Aplicar a [pasta do perfil](profiles.md). Exemplo InfinityOS em `persons/<autor>/<publicacao>/<base>.md`. Procurar primeiro a pasta existente. Exemplo fictício para Ana Luz em `persons/ana-luz/cartas`. Confirmar destinos novos na prévia.
- Gerar a base com data editorial, título e sufixo. Usar dia de dois dígitos, mês entre Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov Dez e últimos dois dígitos do ano. Exemplo `04Dez26-mare-leitura-2-newsletter`. Normalizar o título com NFKD, retirar acentos, converter para minúsculas e trocar grupos não alfanuméricos por um hífen. Remover hífens das pontas. Não renomear legados. Apresentar exceções para títulos sem transliteração simples, nomes longos ou colisões.
- Confirmar que a raiz indicada é o volume montado esperado. Nunca criar uma pasta que simule o disco. Sem extras salvar em `<volume>/<autor>/<base>.pdf`. Com extras usar `<volume>/<autor>/<base>/<base>.pdf`. Dentro da pasta da edição organizar os demais itens por tema ou tipo, por exemplo `imagens/`, `materiais/`. Se já houver PDF na outra disposição, pedir decisão antes de mover ou duplicar.
- Não usar títulos da web como caminhos diretos. Rejeitar componentes absolutos, travessias de pasta e links simbólicos. Não reutilizar pastas de autores homônimos sem conferir a identidade.

## Submeter uma única prévia

Numerar os itens com título, tipo, origem, destino, disponibilidade e indicação de pré-seleção. Sugerir arquivos, livros disponibilizados legitimamente, planilhas, apresentações, prompts e templates mencionados pelo autor como recursos. Identificar vídeos, transcrições existentes e livros comerciais separadamente. Aplicar [vídeos e transcrições](videos.md) a cada vídeo. Oferecer a legenda original e a nota vinculada como uma opção de curadoria. Imagens permanecem como links e entram como cópia local só mediante seleção. Expor convites e formulários à parte, sem interagir com eles. A pré-seleção não é decisão do titular.

Modelo de decisão no chat

> Edição de 04/12 · Ana Luz · Maré
> Criar uma nota e um PDF. Reaproveitar a pasta da publicação.
> 1. Ficha de observação, PDF do autor, sugerida.
> 2. Foto da maré, imagem remota, opcional.
> 3. Grupo de discussão, apenas referência.
> A nota incluirá síntese identificada como IA e ficará em rascunho. A reflexão ficará vazia.
> Você aprova o lote com a ficha 1, ou deseja ajustar a seleção?

Acrescentar à prévia os caminhos exatos, o YAML, as ideias, o impacto, os riscos, a reversibilidade, o prazo e eventuais conflitos. Se a seleção mudar a pasta proposta, mostrar o destino final antes da autorização.

## Executar após aprovação

- Verificar as regras vigentes de lote, ponto de restauração e cópia antes de escrever. Preservar alterações do titular. A autorização do lote deve identificar alvos, operações e materiais. Não incluir uma operação externa ou destrutiva implícita. Se faltar autorização para uma etapa exigida, suspender somente a parte dependente.
- Reler cada destino antes da ação e usar criação exclusiva, sem substituir existentes. Salvar Markdown UTF-8 com os valores resolvidos. Se houver ferramenta de Obsidian disponível, conferir fonte e modo de leitura. Não depender de atalhos automáticos do Templater.
- Para o PDF, imprimir a página da edição com o conteúdo carregado, todas as páginas, data e URL visíveis quando possível. Inspecionar a prévia para cortes, banners e imagens ausentes. Reutilizar cópia legítima fornecida se corresponder. Abrir o resultado salvo, conferir a primeira e a última página, tabelas e figuras. O destino no diálogo de impressão sozinho não comprova o arquivo.
- Baixar somente itens selecionados e acessíveis. Não extrair ZIP nem executar arquivos automaticamente. Conferir assinatura, tipo, tamanho e conteúdo esperado. Para seleção de uma pasta, enumerar os arquivos autorizados individualmente. Se algum item falhar, manter os demais e informar a pendência no chat. Seguir a revisão em [review.md](review.md).
