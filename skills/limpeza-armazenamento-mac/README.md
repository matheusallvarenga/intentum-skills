# Limpeza de armazenamento do Mac

**Entenda o que ocupa espaço. Escolha o próximo passo com evidências.**

Skill em português para um agente de IA diagnosticar armazenamento do macOS, revisar arquivos grandes e backups e conduzir uma limpeza por lotes autorizados. O agente investiga os fatos; você responde apenas às decisões relevantes, com opções recomendadas e consequências claras.

Na abordagem INTENTUM™, **clareza** significa identificar o que ocupa o disco; **conhecimento**, compreender finalidade, riscos e recuperação; **atitude**, executar somente o lote autorizado e verificar o resultado. Você mantém o controle das decisões durante todo o processo.

**Versão do pacote: 1.1.5 · preparação local para publicação · 02/10/2026.** Não representa uma release já publicada. Autor: Matheus Allvarenga / INTENTUM.

[Repositório oficial](https://github.com/matheusallvarenga/intentum-skills) · [Issues](https://github.com/matheusallvarenga/intentum-skills/issues)

## Comece aqui

1. [Instale a pasta da skill](docs/instalacao.md) em um agente com acesso autorizado ao seu Mac, local ou por conexão verificada.
2. Inicie uma conversa e envie:

> Use $limpeza-armazenamento-mac para diagnosticar meu armazenamento. Apresente os maiores candidatos com riscos e recomendações. Não mova nem exclua arquivos nesta etapa.

3. Revise o inventário. O agente apresenta opções somente quando sua decisão é necessária.
4. Se quiser executar, aprove separadamente o backup necessário e as ações sobre um lote identificado.

Você não precisa saber comandos de terminal nem escrever um plano técnico. Sem acesso autorizado e verificado às ferramentas do Mac alvo, o agente pode orientar, mas não consegue comprovar o estado do seu disco.

## O que você recebe

- Inventário com caminhos, tamanhos, finalidade e limitações de leitura.
- Plano de ação com riscos, ganho estimado e forma de recuperação.
- Backups e evidências de validação quando essas operações forem autorizadas.
- Registro de exclusões quando houver exclusão.
- Relatório com espaço antes/depois, ações confirmadas e pendências.

Os relatórios podem permanecer na conversa. Arquivos duráveis de relatório são criados somente quando solicitados ou autorizados; não existe exportação automática universal.

## O que esta skill não faz

Não é um aplicativo de limpeza, daemon, antivírus ou script autônomo. Não promete recuperar uma quantidade fixa de GB, não inicia tarefas em segundo plano por conta própria e não compra armazenamento. Não instala dependências, muda configurações do sistema ou esvazia a Lixeira por iniciativa própria. As regras são instruções para o agente, não uma barreira técnica que substitui permissões e revisão humana.

## Requisitos e compatibilidade

| Recurso | Necessidade |
|---|---|
| macOS | Ambiente de execução previsto; comandos seguem variantes BSD do Mac |
| Agente que leia SKILL.md | Obrigatório; host de referência: Codex |
| Acesso autorizado ao Mac | Necessário para diagnosticar e executar; respeita permissões do macOS e do host |
| Shell e ferramentas do sistema | `df`, `du`, `stat`, `tar`; não há dependências Python/Node para usar a skill |
| Espaço/destino de backup | Necessário antes de operações destrutivas |
| Google Drive | Opcional, apenas se escolhido e autorizado |
| Figma, Mermaid Chart, Computer History | Opcionais; não são dependências operacionais |
| Outras skills ou vários agentes | Não são necessários |

A instalação e a execução em outros hosts exigem adaptação às convenções locais. Não há certificação por versão de macOS, arquitetura Intel/Apple Silicon ou modelo de IA. Veja o [estado real de validação](docs/revisao.md).

## Documentação

| Preciso… | Leia |
|---|---|
| Instalar, atualizar, voltar à versão anterior | [Instalação](docs/instalacao.md) |
| Saber o que perguntar e aprovar | [Guia de uso](docs/uso.md) |
| Entender riscos e recuperação | [Segurança e privacidade](docs/seguranca.md) |
| Resolver dúvidas e problemas | [FAQ](docs/faq.md) |
| Ver fluxos e sequência | [Catálogo de diagramas](docs/diagramas.md) |
| Manter ou publicar a skill | [Manutenção e publicação](docs/manutencao.md) |
| Saber o que foi analisado e testado | [Revisão completa do pacote](docs/revisao.md) |
| Reportar problema ou contribuir | [Contribuição](CONTRIBUTING.md) |
| Acompanhar mudanças | [Changelog](CHANGELOG.md) |

## Fluxo essencial

Diagnosticar → investigar fatos → perguntar apenas decisões → apresentar lote → preparar backup autorizado → validar recuperação → confirmar autorização da ação → executar → medir e relatar.

**Aprovar backup não aprova exclusão. Mover para a Lixeira não comprova espaço liberado. Upload concluído não comprova recuperação.**

## Gostou do resultado?

Se a skill ajudou você a entender seu armazenamento ou tomar uma decisão mais segura, considere dar uma **estrela no [intentum-skills](https://github.com/matheusallvarenga/intentum-skills)**. É uma forma opcional de apoiar sua descoberta por outras pessoas. Se algo não funcionou, um relato claro com a versão e o comportamento esperado ajuda a melhorar o projeto.

Não há solicitação de estrelas durante a limpeza, requisito de avaliação positiva ou benefício condicionado à avaliação. Nenhuma estatística de satisfação ou desempenho é presumida.

## Licença e publicação

Conteúdo original sob [Apache-2.0](LICENSE), com titularidade declarada de Matheus Allvarenga e [avisos](NOTICE). Preserve esses arquivos ao redistribuir a pasta e respeite termos próprios de materiais de terceiros. A licença não concede endosso da marca INTENTUM. A versão local ainda não representa uma release publicada. Os links do FigJam podem exigir acesso; a documentação local explica os fluxos sem depender desse acesso.
