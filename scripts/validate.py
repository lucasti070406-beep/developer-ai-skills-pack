"""Valida a estrutura local do pacote, referências e sintaxe dos scripts."""
import argparse
import ast
import re
from pathlib import Path
from common import pasta

SCRIPTS = {'security_scan', 'code_review', 'test_runner', 'github_check', 'performance', 'backup', 'readme_generator', 'project_builder', 'install', 'validate', 'common'}


def validar(raiz):
    erros = []
    principal = raiz / 'SKILL.md'
    if not principal.is_file():
        return ['SKILL.md ausente']
    fonte = principal.read_text(encoding='utf-8')
    cabecalho = fonte.split('---', 2)
    if not fonte.startswith('---\n') or len(cabecalho) < 3:
        erros.append('Frontmatter ausente ou incompleto')
    else:
        if not re.search(r'^name: pacote-programador\s*$', cabecalho[1], re.M):
            erros.append('Nome inválido')
        if not re.search(r'^description:\s*\S', cabecalho[1], re.M):
            erros.append('Descrição ausente')
    refs = set(re.findall(r'references/[\w-]+\.md', fonte))
    existentes = {f.relative_to(raiz).as_posix() for f in (raiz / 'references').glob('*.md')}
    if len(refs) != 23:
        erros.append(f'Esperadas 23 referências, encontradas {len(refs)}')
    for nome in sorted(refs - existentes):
        erros.append(f'Referência ausente: {nome}')
    for nome in sorted(existentes - refs):
        erros.append(f'Guia sem referência: {nome}')
    for nome in sorted(existentes):
        if not (raiz / nome).read_text(encoding='utf-8').strip():
            erros.append(f'Guia vazio: {nome}')
    for nome in sorted(SCRIPTS):
        arq = raiz / 'scripts' / f'{nome}.py'
        if not arq.is_file():
            erros.append(f'Script ausente: {arq.name}')
        else:
            try:
                ast.parse(arq.read_text(encoding='utf-8'))
            except (SyntaxError, UnicodeError) as erro:
                erros.append(f'{arq.name}: {erro}')
    return erros


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', nargs='?', default=str(Path(__file__).resolve().parent.parent))
    args = p.parse_args()
    try:
        erros = validar(pasta(args.pasta))
    except (OSError, ValueError) as erro:
        print(f'Erro: {erro}')
        return 2
    for erro in erros:
        print(erro)
    print(f'{len(erros)} problema(s) na validação local.')
    return int(bool(erros))


if __name__ == '__main__':
    raise SystemExit(main())
