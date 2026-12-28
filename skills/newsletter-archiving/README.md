# Newsletter Archiving

**Guarde a edição original e reencontre cada recurso a partir da nota.**

Arquive newsletters no Obsidian, preserve o PDF e escolha quais imagens, documentos e transcrições acompanharão a edição. O agente apresenta uma prévia e aguarda sua autorização. O verificador local lê os arquivos e aponta o que falta.

**[Versão 1.3.0](https://github.com/matheusallvarenga/intentum-skills/releases/tag/newsletter-archiving-v1.3.0)** · Matheus Allvarenga / INTENTUM™ · Apache-2.0

[Repositório oficial](https://github.com/matheusallvarenga/intentum-skills) · [Reportar problema](https://github.com/matheusallvarenga/intentum-skills/issues) · [Guia interativo offline](docs/guia.html) · [Testes em oito clientes e limites](docs/compatibilidade.md)

## Comece aqui

1. Leia a [instalação](docs/instalacao.md). Confira o nome, a versão e a pasta efetivamente carregada no seu cliente.
2. Escolha um [perfil](references/profiles.md). **Universal** usa um esquema simples sem templates externos. **InfinityOS** confere os modelos e o vocabulário do cofre. **Personalizado** adapta as propriedades, os títulos de seção e a pasta de autores por um mapa JSON.
3. Envie a edição ou o endereço público e peça uma prévia.

> Use $newsletter-archiving com o perfil universal. Mostre onde ficariam a nota e o PDF, identifique os vídeos e numere os materiais. Aguarde minha aprovação antes de salvar.

## Método ITM™

**Clareza** · Confirme a fonte, a data editorial, a publicação e os destinos. Diferencie o link para um vídeo do pedido de arquivar sua transcrição.

**Conhecimento** · Mantenha a edição integral. Identifique a síntese de IA e reserve a reflexão pessoal para texto fornecido ou aprovado pelo leitor.

**Atitude** · Autorize o lote, confira os arquivos e registre as pendências. Se faltar o disco, retome a seleção depois sem duplicar a nota.

## O que fica salvo

| Escolha | Arquivo |
|---|---|
| Edição sem extras | Nota no cofre e PDF com a mesma base de nome na pasta do autor no volume |
| Recursos aprovados | PDF e materiais na pasta da edição no volume |
| Vídeo como referência | Link na nota |
| Transcrição aprovada | Nota vinculada com horários clicáveis e legenda original em WebVTT |

O verificador exige caminhos absolutos confirmados para o cofre e o volume. Ele não altera notas. O coletor de legendas é opcional e separado. Os testes são sintéticos e não atestam a fidelidade do áudio nem a qualidade visual do PDF.

## Documentação

[Uso e retomada](docs/uso.md) · [Diagramas](docs/diagramas.md) · [Segurança](docs/seguranca.md) · [Perguntas frequentes](docs/faq.md) · [Diagnóstico](docs/diagnostico.md) · [Compatibilidade](docs/compatibilidade.md) · [Revisão](docs/revisao.md) · [Manutenção](docs/manutencao.md) · [Histórico](CHANGELOG.md) · [Contribuição](CONTRIBUTING.md)

Para usar o guia visual, abra o arquivo HTML localmente em um navegador. No GitHub ele pode aparecer como código.
