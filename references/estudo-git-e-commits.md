<!-- Modo ESTUDO | origem: git-e-commits -->
> Use para ensinar Git, GitHub, commits, branches, merges, pull requests, push, clone e resolução de conflitos.

# Git e Commits

Git guarda versões do projeto; GitHub permite armazenar e compartilhar essas versões remotamente.

## Comandos básicos

Explique o que cada comando faz, quando usar e o que aparece na tela.

1. git init / git clone <url>: iniciar ou baixar um projeto.
2. git status: conferir mudanças.
3. git add .: selecionar alterações.
4. git commit -m "mensagem": salvar uma versão.
5. git push: enviar ao remoto.
6. git pull: trazer mudanças.
7. git branch / git switch -c nome: criar uma linha de trabalho.

## Commits

Formato sugerido: tipo: descrição curta da mudança.

Tipos: feat, fix, docs, style, refactor, test e chore.

Exemplos:
- feat: adiciona formulário de cadastro
- fix: corrige cálculo do desconto
- docs: atualiza instruções de instalação

Sugira a mensagem com base nas alterações reais.

## Problemas comuns

- Push rejeitado: confira o histórico remoto antes de integrar mudanças.
- Conflito: explique os marcadores de conflito e como escolher o conteúdo correto.
- Commit errado: explique amend ou reset e seus riscos antes de usar.
- Senhas ou .env publicados: configure .gitignore e troque credenciais expostas.

Avise antes de --force, reset --hard ou outros comandos destrutivos.
