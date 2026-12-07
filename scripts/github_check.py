"""Confere a organização local do Git. Não faz push nem altera arquivos."""
import argparse
import subprocess
from common import pasta


def git(raiz, *args):
    return subprocess.run(['git', *args], cwd=raiz, capture_output=True, text=True, errors='replace', timeout=15)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', nargs='?', default='.')
    args = p.parse_args()
    try:
        raiz = pasta(args.pasta)
        info = git(raiz, 'rev-parse', '--show-toplevel')
        if info.returncode:
            print('A pasta não pertence a um repositório Git.')
            return 2
        raiz = pasta(info.stdout.strip())
        for nome, comando in [('Branch e alterações', ['status', '--short', '--branch']), ('Últimos commits', ['log', '-5', '--oneline']), ('Remotos (nomes)', ['remote'])]:
            resultado = git(raiz, *comando)
            print(f'\n{nome}:\n{resultado.stdout.strip() or "(sem dados)"}')
            if resultado.returncode:
                print('Não disponível.')
        for nome in ['README.md', '.gitignore', 'LICENSE']:
            print(f'{nome}: {"presente" if (raiz / nome).is_file() else "ausente"}')
        return 0
    except (ValueError, OSError, subprocess.TimeoutExpired) as erro:
        print(f'Erro: {erro}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
