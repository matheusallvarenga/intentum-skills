# Dúvidas e problemas

[Início](../README.md) · [Uso](uso.md)

**Por onde começo?** Instale a pasta completa num projeto e peça inventário somente leitura. Informe arquivos e objetivo; o agente investiga antes de propor alterações.

**Preciso capturar tudo de novo?** Não. Comece na etapa correspondente aos arquivos existentes. Captura só acontece quando solicitada e autorizada.

**A skill baixa modelos ou instala FFmpeg?** Não. Recursos ausentes são registrados. Você escolhe separadamente como disponibilizá-los; não há mudança global ou instalação por fallback.

**Qual modelo é obrigatório?** Nenhum. Motor, modelo local em cache e recursos precisam atender à tarefa e ser conferidos na sessão. Um modelo usado no piloto não é requisito universal.

**Funciona sem internet?** Inventário e transformações dos scripts próprios não precisam de rede. ASR pode funcionar offline com motor/cache completos. CLIs de análise textual podem exigir rede e autenticação. Cada etapa tem dependências próprias.

**Meu áudio vai para uma API?** O padrão usa ASR local e não autoriza envio de áudio a APIs. Texto enviado a Codex/Claude/Grok pode ser processado pelo provedor. Confira escopo e privacidade antes da execução.

**Funciona em Codex, Claude Code e Grok?** Há orientação de instalação e transportes de CLI. Consulte [compatibilidade](compatibilidade.md): cópia, descoberta, invocação e comportamento são evidências diferentes. Não há promessa de suporte integral em todos os hosts.

**E ChatGPT/Claude web, API, GrokBot ou Hermes?** Podem orientar ou usar integração separada com acesso autorizado. Esta integração permanece `not-tested`; uma conversa remota não ganha acesso ao disco pela presença da pasta local.

**A skill não aparece.** Confira pasta reconhecida pela versão do host, `SKILL.md`, permissões e sessão no projeto correto. Abra sessão nova e peça leitura explícita. Preserve a versão anterior; não crie duplicatas nem sobrescreva para forçar descoberta.

**Preflight passou, mas ASR falhou.** Preflight localiza recursos sem importar modelos. Teste curto real é outra etapa. Confira motor/Python, cache, memória, permissões e sandbox. Registre a falha sem baixar pesos ou mudar de provedor automaticamente.

**O processo parou sem saída.** Veja se continua ativo e se os arquivos estão materializados. Preserve logs localmente e reconcilie efeitos antes de nova tentativa. Em pasta sincronizada, leitura pode aguardar download; silêncio não é conclusão.

**FFmpeg recusou a extração para M4A.** Confira o codec da faixa. Cópia exige compatibilidade com o contêiner; conversão deve ser explícita, gerar arquivo novo e preservar a fonte. Trocar extensão não converte mídia.

**Dois modelos concordaram: o texto está certo?** Concordância não comprova fala. Registre dúvida lexical e faça confronto real com áudio antes de homologar. Não invente palavras para tornar a frase plausível.

**Chunks com cobertura 100% significam aula completa?** Significam cobertura dos segmentos fornecidos. ASR pode omitir fala. Duração da mídia e fidelidade acústica são conferências separadas.

**Verify terminou com código zero: está aprovado?** Ele confere integridade mecânica no seu alcance. Aceite de conteúdo, fidelidade acústica e destino remoto exigem evidências próprias. Achados e limites permanecem no parecer.

**Por que a revisão foi bloqueada?** Confira hashes, artefato do produtor, dependência pinada, esquema de findings e major/critical pendentes. Preserve retorno bruto e corrija em nova tentativa; não edite recibo para converter falha em aprovação.

**O disco externo sumiu.** Suspenda a escrita. Não crie pasta para simular volume ausente. Reconecte, confira montagem, capacidade e arquivos já copiados antes de retomar.

**Drive mostra “concluído”: posso limpar a origem?** Confira primeiro o objeto remoto por ferramenta capaz. Mesmo com destino confirmado, a skill não apaga a origem: limpeza é tarefa separada.

**Funciona em Linux ou Windows?** Scripts próprios usam Python 3.9+; os supervisores têm pressupostos POSIX para macOS/Linux. Não há declaração de E2E Linux; Windows não está validado. Consulte [revisão](revisao.md).

**Os 93 testes são da versão atual?** São evidência antecedente de 1.0.0. Para resultados executados em 1.0.1, leia [revisão](revisao.md). Testes com CLIs simuladas não comprovam provedores reais.

**Preciso dar estrela?** Não. O convite documental é voluntário e não muda uso ou suporte.
