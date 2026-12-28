# Newsletter Archiving 1.3.0

**Candidata em revisão · 27/12/2026** · Matheus Allvarenga / INTENTUM™ · Apache-2.0

## Alterações

- V15 confere a montagem do disco também para subpastas em `/Volumes`. Quatro testes novos simulam os limites dessa verificação.
- Perfis Universal, InfinityOS e Personalizado no verificador e no gerador de transcrições. O padrão da CLI permanece InfinityOS para as chamadas existentes.
- O perfil universal dispensa os modelos do InfinityOS. O mapa JSON personalizado altera os nomes de campos, seções e pasta de autores, dentro do esquema documentado. A data editorial visível e os nomes datados continuam obrigatórios.
- Recibos vinculados à versão, ao perfil e ao mapa quando usado. Rever as edições antes de reconfirmar recibos anteriores. A instalação atual de cada usuário é preservada.
- Guia interativo offline, diagramas e diagnóstico do conjunto operacional. A [matriz de compatibilidade](../../skills/newsletter-archiving/docs/compatibilidade.md) registra as evidências por cliente.

## Revisão

Oito clientes concluíram os 101 testes sintéticos por caminho explícito com a mesma assinatura operacional. A revisão visual cobriu quatro larguras do guia e os quatro diagramas.

Consulte a [revisão da candidata](../reviews/newsletter-archiving-1.3.0-prep-2026-12-27.md) para reproduzir os testes e conferir limites e pendências.

Confira o [README](../../skills/newsletter-archiving/README.md), o [protocolo de revisão](../../skills/newsletter-archiving/docs/revisao.md) e os [testes do catálogo](../validation.md). Verifique o conteúdo da cópia limpa, as licenças, os links relativos e a ausência de dados privados. Para retornar à versão anterior, siga o [guia de manutenção](../../skills/newsletter-archiving/docs/manutencao.md).

A candidata inclui apenas código e documentação do projeto e exemplos fictícios. Não distribui bibliotecas externas, mídias, credenciais, conteúdos de newsletters reais ou modelos pessoais. A suíte simula o coletor. A cobertura de uma legenda e a fidelidade do PDF exigem revisão humana. Os resultados de uma CLI não se estendem automaticamente ao aplicativo gráfico.

## Entrega futura

A candidata segue para revisão em branch separada. Após integração autorizada e CI aprovada, a versão poderá receber a tag `newsletter-archiving-v1.3.0` e um ZIP com SHA-256 fora do Git. Verificar o download após publicação. Nenhuma dessas ações é executada pelo pacote.
