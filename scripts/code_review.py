"""Revisão estática simples de arquivos Python, sem executá-los."""
import argparse
import ast
from common import arquivos, pasta, texto


def revisar(raiz):
    avisos = []
    for arq in arquivos(raiz):
        if arq.suffix != '.py':
            continue
        fonte = texto(arq)
        nome = str(arq.relative_to(raiz))
        if fonte is None:
            avisos.append((nome, 0, 'Arquivo ignorado: ilegível ou acima de 1 MiB'))
            continue
        try:
            arvore = ast.parse(fonte)
        except SyntaxError as erro:
            avisos.append((nome, erro.lineno or 0, 'Erro de sintaxe'))
            continue
        for n, linha in enumerate(fonte.splitlines(), 1):
            if len(linha) > 120:
                avisos.append((nome, n, 'Linha acima de 120 caracteres'))
        for no in ast.walk(arvore):
            if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef)) and no.end_lineno - no.lineno + 1 > 60:
                avisos.append((nome, no.lineno, 'Função acima de 60 linhas'))
            if isinstance(no, ast.ExceptHandler) and no.type is None:
                avisos.append((nome, no.lineno, 'except sem tipo de exceção'))
    return avisos


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', nargs='?', default='.')
    args = p.parse_args()
    try:
        avisos = revisar(pasta(args.pasta))
    except ValueError as erro:
        p.error(str(erro))
    for arquivo, linha, aviso in avisos:
        print(f'{arquivo}:{linha} - {aviso}')
    print(f'{len(avisos)} aviso(s). A análise não substitui uma revisão de lógica.')
    return int(bool(avisos))


if __name__ == '__main__':
    raise SystemExit(main())
