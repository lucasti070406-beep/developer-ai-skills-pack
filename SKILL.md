---
name: pacote-programador
description: Pacote completo de skills para programador em um só, com 23 guias em português (modo estudo, didático, e modo técnico, direto) para revisar código, achar e corrigir bugs, aprender Python, criar frontend e backend, bancos de dados, testes, segurança, Git/GitHub, commits, README e documentação, deploy, desempenho, atualização segura e construção de projetos. Use SEMPRE que o usuário colar código ou erro, pedir para revisar, depurar, testar, documentar, criar site, API, banco de dados, publicar, organizar Git/GitHub, escrever README, aprender programação ou melhorar um projeto, mesmo que não cite "skill" nem "pacote".
---

# Pacote do Programador

Esta skill é uma **caixa de ferramentas com gavetas**. Aqui no `SKILL.md` ficam só as regras gerais e o mapa. Cada gaveta é um arquivo em `references/` com o passo a passo de uma tarefa. **Leia apenas as gavetas que a tarefa pede**, não todas.

## Regras gerais (valem para tudo)

- Segurança, correção e preservação dos dados vêm antes de estilo ou desempenho.
- Inspecione o estado existente antes de editar. Preserve o trabalho do usuário e nunca sobrescreva dados.
- Execute as verificações possíveis e informe resultados **reais**. Nunca invente testes, execuções ou resultados.
- Nunca coloque senhas, chaves ou credenciais reais no código nem nas respostas.
- Peça autorização antes de publicar, apagar, forçar push ou migrar dados em produção.
- Responda em português brasileiro e explique as decisões.

## Qual modo usar?

- **Modo estudo** (arquivos `estudo-*`): explicações pacientes e passo a passo, com analogias do dia a dia, exemplos pequenos e mini-desafios. É o padrão quando o usuário está aprendendo, pede "me explica" ou parece iniciante.
- **Modo técnico** (arquivos `tecnico-*`): fluxo profissional, direto e verificável, com entregas objetivas. Use quando o usuário pedir algo "rápido", "direto", for trabalhar em projeto real ou pedir implementação completa.
- Em dúvida, comece pelo estudo e ofereça a versão técnica. Dá para **combinar**: por exemplo, técnico para fazer e estudo para explicar o que foi feito.

## Mapa: tarefa → gaveta

| Tarefa | Modo estudo | Modo técnico |
|---|---|---|
| Revisar código, ver se está bom | `references/estudo-revisor-de-codigo.md` | `references/tecnico-senior-review.md` |
| Erro, bug, "não funciona", tela branca | `references/estudo-cacador-de-bugs.md` | `references/tecnico-bug-fixer.md` |
| Aprender Python, exercícios | `references/estudo-professor-de-python.md` | `references/tecnico-junior-dev.md` |
| Site, página, React, layout bonito | `references/estudo-mestre-de-frontend.md` | `references/tecnico-frontend-dev.md` |
| Testes automatizados | `references/estudo-criador-de-testes.md` | `references/tecnico-automated-testing.md` |
| README, documentação, projeto no portfólio | `references/estudo-documentador-de-projetos.md` | `references/tecnico-documentation.md` |
| Git, GitHub, commits, branches | `references/estudo-git-e-commits.md` | `references/tecnico-github-manager.md` |
| API, servidor, autenticação | — | `references/tecnico-backend-dev.md` |
| Banco de dados, SQL, migrações | — | `references/tecnico-database-expert.md` |
| Segurança do código e de APIs | — | `references/tecnico-cybersecurity.md` |
| Refatorar código duplicado ou confuso | — | `references/tecnico-clean-code.md` |
| Usabilidade, acessibilidade, responsividade | — | `references/tecnico-ui-ux-designer.md` |
| Lentidão, otimização | — | `references/tecnico-performance.md` |
| Publicar, hospedagem, CI/CD, variáveis de ambiente | — | `references/tecnico-deployment.md` |
| Criar projeto completo do zero | — | `references/tecnico-project-builder.md` |
| Atualizar app sem perder dados | — | `references/tecnico-safe-update.md` |

## Como combinar gavetas (exemplos)

- **Formulário responsivo:** `tecnico-junior-dev` + `tecnico-frontend-dev` + `tecnico-automated-testing`.
- **Revisar uma API sem editar:** `tecnico-senior-review` + `tecnico-cybersecurity`.
- **Migrar versão anterior preservando dados:** `tecnico-safe-update` + `tecnico-database-expert`.
- **Preparar commits sem publicar:** `tecnico-github-manager` (só publica com autorização).
- **Aprender com um erro real:** `estudo-cacador-de-bugs` + `estudo-professor-de-python`.

## Como trabalhar

1. Identifique a tarefa e o modo (estudo ou técnico).
2. Leia a(s) gaveta(s) correspondente(s) em `references/`.
3. Siga o fluxo da gaveta, respeitando as regras gerais acima.
4. Entregue o resultado com o que foi feito, como verificar e as limitações reais.

## Scripts locais (opcionais)

Use Python 3.10 ou mais recente. Os caminhos abaixo partem da pasta desta skill; substitua `PROJETO` por uma pasta autorizada. Leia o README para exemplos e limites. As ferramentas são auxiliares; não trate avisos como diagnósticos confirmados.

| Tarefa | Comando |
|---|---|
| Segurança | `python scripts/security_scan.py PROJETO` |
| Revisão Python | `python scripts/code_review.py PROJETO` |
| Testes | `python scripts/test_runner.py PROJETO` |
| Git local | `python scripts/github_check.py PROJETO` |
| Desempenho | `python scripts/performance.py --runs 5 -- python programa.py` |
| Backup | `python scripts/backup.py PROJETO ../backup.zip` |
| Documentação | `python scripts/readme_generator.py PROJETO` |
| Novo projeto | `python scripts/project_builder.py novo-projeto --tipo python` |
| Instalação | `python scripts/install.py PASTA_SKILLS` |
| Validação | `python scripts/validate.py` |

Execute testes e benchmarks somente em código confiável e com autorização para seus efeitos. Não envie relatórios com dados privados a serviços externos. O backup pode conter credenciais e não substitui um backup consistente do banco de dados. Nenhum script faz push, deploy ou migração em produção. Se não houver terminal disponível, siga os guias e explique a limitação.
