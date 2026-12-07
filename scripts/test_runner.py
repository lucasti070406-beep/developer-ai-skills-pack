"""Executa testes locais de um projeto confiável."""
import argparse
import subprocess
import sys
from common import pasta


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', nargs='?', default='.')
    p.add_argument('--framework', choices=['unittest', 'pytest'], default='unittest')
    p.add_argument('--timeout', type=int, default=120)
    args = p.parse_args()
    if args.timeout <= 0:
        p.error('O timeout deve ser positivo.')
    try:
        raiz = pasta(args.pasta)
        if args.framework == 'unittest':
            inicio = 'tests' if (raiz / 'tests').is_dir() else '.'
            comando = [sys.executable, '-m', 'unittest', 'discover', '-s', inicio, '-v']
        else:
            comando = [sys.executable, '-m', 'pytest', '-q']
        print('Executando:', subprocess.list2cmdline(comando), flush=True)
        resultado = subprocess.run(comando, cwd=raiz, timeout=args.timeout, capture_output=True, text=True, errors='replace')
        print(resultado.stdout, end='')
        print(resultado.stderr, end='', file=sys.stderr)
        if args.framework == 'unittest' and 'Ran 0 tests' in resultado.stderr:
            print('Nenhum teste encontrado.', file=sys.stderr)
            return 2
        return resultado.returncode
    except (ValueError, OSError, subprocess.TimeoutExpired) as erro:
        print(f'Não foi possível concluir: {erro}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
