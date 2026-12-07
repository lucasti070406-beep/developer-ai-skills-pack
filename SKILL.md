---
name: pacote-programador
description: Pacote com 23 guias em português para programação. Tem um modo estudo, voltado ao aprendizado, e um modo técnico para trabalhar em projetos. Use para revisar código, investigar erros, aprender Python, criar frontend e backend, trabalhar com bancos de dados, testes, segurança, Git/GitHub, commits, README, documentação, deploy, desempenho, atualizações seguras e projetos completos, mesmo quando o pedido não mencionar uma skill.
---

# Pacote do Programador

O arquivo SKILL.md reúne as regras gerais e indica qual guia consultar. Os detalhes de cada tarefa ficam em `references/`. Leia só os arquivos necessários para o trabalho.

## Regras gerais

- Priorize segurança, funcionamento correto e preservação dos dados.
- Confira o estado do projeto antes de editar. Preserve o trabalho do usuário e não sobrescreva dados.
- Faça as verificações possíveis e relate os resultados reais. Não invente testes nem execuções.
- Não inclua senhas, chaves ou credenciais reais no código ou nas respostas.
- Peça autorização antes de publicar, apagar, forçar push ou migrar dados em produção.
- Responda em português brasileiro e explique as decisões.

## Modos de trabalho

**Estudo (`estudo-*`):** use quando a pessoa está aprendendo ou pede uma explicação. Trabalhe passo a passo, com exemplos pequenos, analogias úteis e exercícios.

**Técnico (`tecnico-*`):** use para implementação, manutenção de projetos reais ou pedidos rápidos e diretos. Entregue mudanças verificáveis.

Na dúvida, comece pelo estudo. Os modos podem ser combinados: técnico para implementar, estudo para explicar.

## Qual guia consultar

| Tarefa | Estudo | Técnico |
|---|---|---|
| Revisão de código | `references/estudo-revisor-de-codigo.md` | `references/tecnico-senior-review.md` |
| Erros, bugs e tela branca | `references/estudo-cacador-de-bugs.md` | `references/tecnico-bug-fixer.md` |
| Python e exercícios | `references/estudo-professor-de-python.md` | `references/tecnico-junior-dev.md` |
| Sites, React e layout | `references/estudo-mestre-de-frontend.md` | `references/tecnico-frontend-dev.md` |
| Testes automatizados | `references/estudo-criador-de-testes.md` | `references/tecnico-automated-testing.md` |
| README, documentação e portfólio | `references/estudo-documentador-de-projetos.md` | `references/tecnico-documentation.md` |
| Git, GitHub e commits | `references/estudo-git-e-commits.md` | `references/tecnico-github-manager.md` |
| API, servidor e autenticação | — | `references/tecnico-backend-dev.md` |
| SQL, bancos e migrações | — | `references/tecnico-database-expert.md` |
| Segurança de código e APIs | — | `references/tecnico-cybersecurity.md` |
| Refatoração | — | `references/tecnico-clean-code.md` |
| Usabilidade e acessibilidade | — | `references/tecnico-ui-ux-designer.md` |
| Desempenho | — | `references/tecnico-performance.md` |
| Hospedagem, CI/CD e deploy | — | `references/tecnico-deployment.md` |
| Projeto do zero | — | `references/tecnico-project-builder.md` |
| Atualização sem perder dados | — | `references/tecnico-safe-update.md` |

## Exemplos de combinação

- Formulário responsivo: `tecnico-junior-dev`, `tecnico-frontend-dev` e `tecnico-automated-testing`.
- Revisão de API sem editar: `tecnico-senior-review` e `tecnico-cybersecurity`.
- Migração com preservação dos dados: `tecnico-safe-update` e `tecnico-database-expert`.
- Preparar commits: `tecnico-github-manager`. Só publique com autorização.
- Aprender com um erro real: `estudo-cacador-de-bugs` e `estudo-professor-de-python`.

## Como trabalhar

1. Identifique a tarefa e o modo adequado.
2. Consulte os guias correspondentes.
3. Siga as instruções do guia e as regras gerais.
4. Informe o que foi feito, como conferir e quais são as limitações.
