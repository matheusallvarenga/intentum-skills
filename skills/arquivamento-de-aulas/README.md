# Arquivamento de aulas

**Preserve a fonte. Transforme a aula em material rastreável. Confira cada destino.**

Skill em português para arquivar aulas com mídia preservada, transcrição local, conceitos e chunks ligados aos segmentos de origem. Comece com vídeo, áudio ou transcrição existente e peça apenas as etapas necessárias.

Na abordagem INTENTUM™, **clareza** é identificar a aula, o escopo e os destinos; **conhecimento** é distinguir o que a fonte sustenta, o que foi revisado e o que permanece incerto; **atitude** é executar o trabalho autorizado e verificar os resultados. Uma transcrição coerente precisa de confronto real com o áudio para comprovar fidelidade.

**Versão 1.0.1 · preparação local para o catálogo · 29/10/2026.** Não representa release publicada. Autor: Matheus Allvarenga / INTENTUM.

[Repositório oficial](https://github.com/matheusallvarenga/intentum-skills) · [Issues](https://github.com/matheusallvarenga/intentum-skills/issues)

## Comece aqui

1. Leia [instalação](docs/instalacao.md) e [compatibilidade](docs/compatibilidade.md). Copie a pasta completa para um projeto, preservando instalações anteriores.
2. Peça ao agente que leia o `SKILL.md` instalado e informe a versão encontrada.
3. Comece pelo inventário:

> Use a skill arquivamento-de-aulas instalada neste projeto. Inspecione os arquivos de aula indicados e apresente identidade, duração, ferramentas disponíveis e etapas recomendadas. Preserve os originais; nesta etapa não gere derivados nem chame modelos.

4. Confira o plano e autorize as etapas necessárias. Autorizações existentes e ainda válidas devem ser aproveitadas, sem perguntas repetidas.

O agente precisa de acesso autorizado aos arquivos e ferramentas. Em conversa web sem esse acesso, ele pode orientar, mas não confirmar o estado do computador. Reconhecer um comando não comprova execução: veja o [registro de revisão](docs/revisao.md).

## O que você recebe

Conforme o pedido: inventário e manifesto com identidade, duração, streams, bytes e SHA-256; áudio derivado e ASR bruto preservados; texto normalizado, conceitos e chunks com referências aos segmentos; revisões com achados, incertezas e nível real de confronto com áudio; índice e estado de cada destino.

Hash confirma integridade dos bytes, não completude da aula, fidelidade do ASR ou correção da interpretação. **Entrega técnica e homologação acústica são conclusões separadas.**

## Requisitos por etapa

| Recurso | Quando é necessário |
|---|---|
| Python 3.9+ e biblioteca padrão | Scripts incluídos de inventário, contratos e transformação textual |
| Ambiente POSIX | Supervisão de processos dos transportes; macOS/Linux previstos, sem declaração de E2E Linux |
| `ffprobe` e `ffmpeg` | Inspecionar/validar mídia e extrair áudio |
| Motor ASR e modelo local em cache | Apenas para transcrever; não são instalados ou distribuídos pelo pacote |
| Agente/CLI e acesso autorizado | Condução do procedimento; análise textual por CLI somente quando solicitada |
| Espaço e destino acessível | Derivados e cópias solicitadas |
| Captura ou ferramenta Drive | Opcional; integração assistida, com verificação própria |

ASR é reconhecimento automático de fala. O núcleo não exige ferramentas exclusivas do Codex, um modelo específico ou vários agentes. Codex, Claude e Grok podem processar texto remotamente e depender de autenticação/rede. Áudio local é o padrão; os transportes textuais não devem receber áudio.

## Limites e evidência

O pacote não instala dependências/modelos, altera configurações globais, agenda trabalhos, publica material, envia áudio a APIs ou limpa a origem automaticamente. Captura de portal e Drive dependem de ferramentas disponíveis e autorização; não existe cliente universal embutido. Supervisores de contratos não são uma sandbox de sistema operacional.

O conjunto antecedente 1.0.0 teve 93 testes unitários registrados. Esse histórico não é resultado de teste ou descoberta nativa da versão 1.0.1. A evidência atual pertence ao [relatório de revisão](docs/revisao.md).

## Guias

| Preciso… | Leia |
|---|---|
| Instalar, atualizar ou voltar | [Instalação](docs/instalacao.md) |
| Escolher etapas e conferir a entrega | [Uso](docs/uso.md) |
| Saber o que foi validado por host | [Compatibilidade](docs/compatibilidade.md) e [revisão](docs/revisao.md) |
| Resolver dúvidas | [FAQ](docs/faq.md) |
| Entender privacidade e recuperação | [Segurança](docs/seguranca.md) |
| Visualizar o processo | [Diagramas](docs/diagramas.md) |
| Manter o pacote | [Manutenção](docs/manutencao.md), [contribuição](CONTRIBUTING.md) e [changelog](CHANGELOG.md) |
| Consultar comandos e contratos | [Terminal](references/terminal-e-recursos.md), [orquestração](references/orquestracao.md), [semântica](references/semantica-e-chunks.md) e [conclusão](references/contratos-e-conclusao.md) |

## Apoio voluntário

Se a skill ajudou, você pode dar uma estrela no [intentum-skills](https://github.com/matheusallvarenga/intentum-skills) ou enviar uma melhoria de documentação. O apoio é opcional e não condiciona uso ou suporte. A execução não solicita avaliações.

## Licença

Conteúdo original sob [Apache-2.0](LICENSE), com titularidade de Matheus Allvarenga e [avisos](NOTICE). INTENTUM é a marca do projeto; a licença não implica endosso. FFmpeg, motores ASR, pesos e CLIs externas não são distribuídos nesta pasta e seguem suas próprias licenças e condições. O pacote público não inclui gravações, transcrições privadas ou logs reais de aulas.
