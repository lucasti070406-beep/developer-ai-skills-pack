"""Cria e verifica um ZIP de arquivos do projeto em uma pasta externa."""
import argparse
import os
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
from common import arquivos, pasta


def criar(raiz, destino):
    destino = destino.expanduser().resolve()
    if destino.is_relative_to(raiz):
        raise ValueError('Escolha um destino fora do projeto.')
    if destino.suffix.lower() != '.zip':
        raise ValueError('O destino deve terminar em .zip.')
    if not destino.parent.is_dir():
        raise ValueError('A pasta de destino precisa existir.')
    itens = list(arquivos(raiz))
    # Criação exclusiva: não substitui um backup anterior.
    with destino.open('xb') as saida:
        try:
            if os.name != 'nt':
                os.chmod(destino, 0o600)
            with ZipFile(saida, 'w', ZIP_DEFLATED) as z:
                for arq in itens:
                    z.write(arq, arq.relative_to(raiz))
            saida.flush()
            with ZipFile(destino) as z:
                if z.testzip() is not None or len(z.namelist()) != len(itens):
                    raise ValueError('Falha ao verificar o ZIP.')
        except BaseException:
            saida.close()
            destino.unlink(missing_ok=True)
            raise
    return len(itens)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta')
    p.add_argument('destino', type=Path)
    args = p.parse_args()
    try:
        total = criar(pasta(args.pasta), args.destino)
        print(f'Backup verificado: {total} arquivos. Pode conter segredos; mantenha em local privado.')
        print('Pastas de dependências, build, cache e .git, e links simbólicos, não são incluídos.')
        return 0
    except (OSError, ValueError) as erro:
        print(f'Erro: {erro}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
