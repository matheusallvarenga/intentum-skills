# Instalação em uma pasta de projeto

1. Use uma cópia íntegra da pasta `skills/newsletter-archiving` da versão pretendida. Compare o SHA-256 quando o mantenedor disponibilizar o pacote. Preserve qualquer instalação anterior.
2. Confirme que o ambiente autorizado dispõe de Python 3.10 ou superior, PyYAML e dos comandos Poppler `pdfinfo`, `pdftotext` e `pdfimages`. Somente a busca opcional de legendas precisa de yt-dlp. As dependências são externas ao pacote.
3. No Codex, abra um projeto com a unidade completa em `.agents/skills/newsletter-archiving`. Em outros clientes, use o [diagnóstico por ambiente](diagnostico.md). Uma sessão textual pode preparar a prévia sem acesso ao computador.
4. Comece pela [revisão sintética](revisao.md). Verifique versão, hashes e o caminho efetivamente usado. Não combine componentes de duas cópias.
5. Confirme o cofre e o volume. Escolha o [perfil](../references/profiles.md). Teste a prévia em uma pasta de ensaio antes de usar o acervo. Instalar a unidade não cria modelos, não concede permissões nem inicia sincronização.

Se o cliente informar que não pode ler a pasta, encerre a execução dependente. Confira se o projeto selecionado corresponde à unidade. Não desative o isolamento.
