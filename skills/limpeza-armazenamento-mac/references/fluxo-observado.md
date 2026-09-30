# Origem do procedimento — referência pública anonimizada

O procedimento nasceu de uma revisão de armazenamento no macOS em setembro de 2026: arquivos grandes foram localizados em Ajustes, examinados no Finder e relacionados a backups e dados de aplicativos. Houve transferências para armazenamento remoto e uma operação de Lixeira.

A leitura dos eventos originais mostrou uma diferença importante em relação ao resumo: um upload tinha conclusão informada pela interface, enquanto outras transferências ainda estavam em andamento. A Lixeira mostrou progresso, sem evidência suficiente do término. Nenhum desses sinais, isoladamente, comprovava recuperação do backup ou ganho líquido de espaço.

## Lições incorporadas

- Investigar a finalidade do arquivo antes de classificá-lo como descartável.
- Separar início, progresso, conclusão reportada e verificação independente.
- Preservar arquivos auxiliares necessários à recuperação.
- Medir antes e depois no mesmo volume, considerando outras operações simultâneas.
- Não converter ações históricas em autorização para uma nova execução.

As gravações, caminhos, contas, nomes de arquivos pessoais e métricas da máquina de origem ficam fora do pacote público. A cópia privada foi preservada pelo mantenedor antes desta sanitização. Outros usuários não precisam dessas fontes para instalar ou executar a skill. Este relato explica decisões de design e não substitui testes da skill em novos ambientes.
