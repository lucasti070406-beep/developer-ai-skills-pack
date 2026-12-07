# Developer AI Skills Pack 2.0

Um pacote de programação com 23 guias em português e dez ferramentas locais em Python. Os guias orientam o agente; os scripts executam tarefas específicas e também funcionam sem IA.

## Como começar

Requisitos: Python 3.10+ e, para `github_check.py`, Git instalado. Pytest é opcional, caso o projeto use esse framework. Não é necessário instalar bibliotecas para os demais comandos.

Abra o terminal na pasta do pacote. No Windows, use `py -3` no lugar de `python` se necessário.

```sh
python scripts/validate.py
python scripts/test_runner.py .
```

## Ferramentas

Substitua `PROJETO` pelo caminho do projeto, entre aspas se tiver espaços.

| Ferramenta | Exemplo | O que faz |
|---|---|---|
| Segurança | `python scripts/security_scan.py PROJETO` | Indícios locais de credenciais fixas, eval, shell e TLS desativado, sem imprimir valores detectados |
| Revisão | `python scripts/code_review.py PROJETO` | Sintaxe Python, linhas longas, funções extensas e except genérico |
| Testes | `python scripts/test_runner.py PROJETO --framework unittest` | Executa a suíte existente; pytest também é suportado se instalado |
| Git | `python scripts/github_check.py PROJETO` | Branch, status, commits, remotos e arquivos básicos; não publica |
| Desempenho | `python scripts/performance.py --runs 5 -- python main.py` | Mede o tempo total de execução do comando e apresenta mediana |
| Backup | `python scripts/backup.py PROJETO ../backup.zip` | Cria ZIP em destino externo e verifica CRC dos arquivos |
| README | `python scripts/readme_generator.py PROJETO` | Mostra um rascunho; `--write` grava somente se README.md não existir |
| Projeto inicial | `python scripts/project_builder.py novo-projeto --tipo web` | Cria uma pasta nova com modelo web ou Python |
| Instalação | `python scripts/install.py PASTA_SKILLS` | Copia para uma pasta de skills escolhida, sem substituir instalações existentes |
| Validação | `python scripts/validate.py` | Confere o arquivo principal, os 23 guias e a sintaxe dos scripts |

Use `--help` em qualquer script para ver as opções. Os scripts de análise retornam 0 sem avisos, 1 quando encontram indícios e 2 para alguns erros de uso. O executor de testes propaga o código de saída da suíte e retorna 2 se unittest não encontrar testes. 

## Instalação no agente

Informe ao instalador a pasta de skills reconhecida pelo seu agente. Por exemplo, se o seu Claude Code estiver configurado para skills pessoais em `~/.claude/skills`:

```sh
python scripts/install.py ~/.claude/skills
```

Confira o reconhecimento do pacote no agente e permita o uso de terminal quando necessário. A instalação copia arquivos; não configura permissões nem garante a ativação automática em cada plataforma. `SKILL.md` contém o mapa de guias e os comandos disponíveis.

## Limites e segurança

- Os scanners são heurísticos, não auditorias completas. Podem gerar falsos positivos ou deixar passar problemas. Arquivos grandes (acima de 1 MiB), não UTF-8, links simbólicos, dependências e caches são ignorados pela análise.
- Testes e benchmarks executam código local: só use em projetos confiáveis. O benchmark repete o comando, inclusive seus possíveis efeitos. Não use comandos destrutivos.
- O backup não inclui `.git`, pastas de dependências, builds, caches ou links simbólicos. Pode conter segredos; mantenha o ZIP privado. Não é criptografado e não é snapshot consistente de bancos ou arquivos em uso.
- O gerador de README cria um rascunho, não inventa funcionalidades. O builder cria modelos iniciais, não aplicações completas.
- O validador verifica estrutura e sintaxe; não mede se um agente segue as instruções nem certifica compatibilidade com todas as plataformas.

## Estrutura

```text
SKILL.md
references/     23 guias de estudo e modo técnico
scripts/        10 ferramentas e common.py (funções auxiliares)
tests/          testes locais com unittest
```
