"""Mede o tempo de execução de um comando local escolhido pelo usuário."""
import argparse
import statistics
import subprocess
import time


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runs', type=int, default=5)
    p.add_argument('--timeout', type=int, default=60)
    p.add_argument('comando', nargs=argparse.REMAINDER)
    args = p.parse_args()
    comando = args.comando[1:] if args.comando[:1] == ['--'] else args.comando
    if not comando or not 1 <= args.runs <= 50 or args.timeout <= 0:
        p.error('Informe um comando, 1 a 50 execuções e timeout positivo.')
    tempos = []
    for n in range(args.runs):
        inicio = time.perf_counter()
        try:
            resultado = subprocess.run(comando, timeout=args.timeout, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except (OSError, subprocess.TimeoutExpired) as erro:
            print(f'Execução interrompida: {erro}')
            return 2
        if resultado.returncode:
            print(f'Execução {n + 1} falhou (código {resultado.returncode}).')
            return 1
        tempos.append(time.perf_counter() - inicio)
        print(f'Execução {n + 1}: {tempos[-1]:.4f} s')
    print(f'Mínimo: {min(tempos):.4f} s | Mediana: {statistics.median(tempos):.4f} s | Máximo: {max(tempos):.4f} s')
    print('Inclui o tempo de inicialização do processo; não é um profiler.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
