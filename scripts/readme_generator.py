"""Gera um rascunho de README a partir de arquivos encontrados."""
import argparse
from common import pasta, gravar_novo


def gerar(raiz):
    sinais = {'pyproject.toml': 'Python (pyproject.toml)', 'requirements.txt': 'Python (requirements.txt)', 'package.json': 'JavaScript/TypeScript (package.json)', 'pom.xml': 'Java (Maven)', 'build.gradle': 'Gradle', 'go.mod': 'Go', 'Cargo.toml': 'Rust'}
    encontrados = [rotulo for nome, rotulo in sinais.items() if (raiz / nome).is_file()]
    linhas = [f'# {raiz.name}', '', 'Descreva o objetivo do projeto.', '', '## Tecnologias identificadas', '']
    linhas.extend(f'- {t}' for t in encontrados or ['A confirmar'])
    linhas += ['', '## Instalação e execução', '', 'Adicione os comandos que foram testados no projeto.', '', '## Funcionalidades', '', 'Liste apenas as funcionalidades implementadas.', '', '## Testes', '', 'Informe como executar os testes e os resultados.', '']
    return '\n'.join(linhas)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', nargs='?', default='.')
    p.add_argument('--write', action='store_true', help='Grava README.md apenas se não existir.')
    args = p.parse_args()
    try:
        raiz = pasta(args.pasta)
        conteudo = gerar(raiz)
        if args.write:
            gravar_novo(raiz / 'README.md', conteudo)
            print('README.md criado. Preencha e revise os campos.')
        else:
            print(conteudo)
        return 0
    except (OSError, ValueError) as erro:
        print(f'Erro: {erro}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
