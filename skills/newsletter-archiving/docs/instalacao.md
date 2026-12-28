# Instalação em uma pasta de projeto

Na [página da versão 1.3.0](https://github.com/matheusallvarenga/intentum-skills/releases/tag/newsletter-archiving-v1.3.0), baixe `newsletter-archiving-v1.3.0.zip` e `newsletter-archiving-v1.3.0.zip.sha256` para a mesma pasta. No macOS, abra o terminal nessa pasta e execute o comando abaixo. No Linux, use `sha256sum -c` com o mesmo arquivo.

```sh
shasum -a 256 -c newsletter-archiving-v1.3.0.zip.sha256
```

Prossiga apenas se o resultado for `OK`. Extraia o ZIP em uma pasta nova. Os arquivos automáticos de código-fonte do GitHub contêm o catálogo completo.

1. Use uma cópia íntegra da pasta `skills/newsletter-archiving` da versão pretendida. Compare o SHA-256 quando o mantenedor disponibilizar o pacote. Preserve qualquer instalação anterior.
2. Confirme que o ambiente autorizado dispõe de Python 3.10 ou superior, PyYAML e dos comandos Poppler `pdfinfo`, `pdftotext` e `pdfimages`. Somente a busca opcional de legendas precisa de yt-dlp. As dependências são externas ao pacote.
3. No Codex, abra um projeto com a unidade completa em `.agents/skills/newsletter-archiving`. Em outros clientes, use o [diagnóstico por ambiente](diagnostico.md). Uma sessão textual pode preparar a prévia sem acesso ao computador.
4. Comece pela [revisão sintética](revisao.md). Verifique versão, hashes e o caminho efetivamente usado. Não combine componentes de duas cópias.
5. Confirme o cofre e o volume. Escolha o [perfil](../references/profiles.md). Teste a prévia em uma pasta de ensaio antes de usar o acervo. Instalar a unidade não cria modelos, não concede permissões nem inicia sincronização.

Se o cliente informar que não pode ler a pasta, encerre a execução dependente. Confira se o projeto selecionado corresponde à unidade. Não desative o isolamento.
