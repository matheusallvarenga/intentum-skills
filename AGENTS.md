# Instruções para agentes — INTENTUM Skills

## Escopo e fonte de verdade

Leia o README e os arquivos da unidade afetada antes de editar. `catalog.json` é o inventário, `SKILL.md` é o contrato operacional de cada skill. Preserve regras locais mais restritivas. Documente compatibilidade com evidências; nunca transforme objetivo de suporte em funcionalidade comprovada.

## Implementação

Para apresentação, documentação e suporte, siga `docs/brand-application.md`. O Cognitive OS continua sendo a fonte canônica de identidade/marca; este catálogo mantém apenas uma aplicação editorial ao seu contexto público. Não importar biografia privada ou promover propostas históricas a fatos atuais. Termos técnicos literais necessários à instalação permanecem permitidos. Evidência e autorizações prevalecem sobre retórica de marca.

- Não copie automaticamente configurações, skills, plugins ou memórias do diretório pessoal do mantenedor.
- Nunca comite `.env`, credenciais, gravações, backups pessoais, logs reais ou caminhos privados.
- Skills ficam em `skills/<slug>/`; recursos externos específicos de host ficam em plugins/adapters com escopo claro.
- Mantenha documentação para usuários fora do corpo operacional extenso da skill; use links relativos.
- Só adicione dependência, agente ou serviço quando necessário; não ative telemetria, agendamento ou publicação implícita.
- Mudança de política de aprovação/exclusão exige revisão explícita. Aprovação de agente revisor não é autorização do usuário.
- Não altere a licença ou restrições de branch como efeito colateral de uma mudança de documentação.

## Validação e entrega

Execute `python3 scripts/validate.py` após mudanças. Para novos scripts, execute cenários de sucesso e falha sem dados pessoais; validação estrutural não comprova comportamento do agente. Atualize catálogo, versão, changelog e documentos afetados. Verifique `git remote -v` antes de commit. Use commits convencionais. Não publique release nem force push sem autorização aplicável.

O repositório não exige instalar frameworks AIOX/GSD nem executar npm para validar documentação. Use ferramentas locais e stdlib quando suficientes.
