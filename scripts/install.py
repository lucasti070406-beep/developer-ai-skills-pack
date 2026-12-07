"""Copia o pacote para uma pasta de skills escolhida pelo usuário."""
import argparse
import shutil
from pathlib import Path

ORIGEM = Path(__file__).resolve().parent.parent


def instalar(destino):
    destino = destino.expanduser().resolve() / 'pacote-programador'
    if destino == ORIGEM or destino.is_relative_to(ORIGEM):
        raise ValueError('Escolha uma pasta de skills fora do pacote original.')
    destino.mkdir(parents=True, exist_ok=False)
    # Copia só os arquivos conhecidos, sem histórico Git ou arquivos do usuário.
    for nome in ['SKILL.md', 'README.md']:
        shutil.copy2(ORIGEM / nome, destino / nome)
    for nome in ['references', 'scripts']:
        shutil.copytree(ORIGEM / nome, destino / nome, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'), symlinks=True)
    return destino


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta_skills', type=Path, help='Pasta de skills configurada no seu agente.')
    args = p.parse_args()
    try:
        print(f'Instalado em {instalar(args.pasta_skills)}. Confira se o agente reconhece essa pasta.')
        return 0
    except (OSError, ValueError) as erro:
        print(f'Erro: {erro}. Nenhuma instalação existente será substituída.')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
