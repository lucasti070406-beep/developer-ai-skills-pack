"""Busca indícios de problemas em arquivos locais, sem revelar valores."""
import argparse
import re
from common import arquivos, pasta, texto, EXTENSOES

REGRAS = {
    'Possível credencial fixa': re.compile(r'''(?i)\b(?:password|passwd|senha|api[_-]?key|secret|access[_-]?token)\b\s*[:=]\s*["'][^"'\n]{4,}["']'''),
    'Possível chave privada': re.compile(r'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----'),
    'Avaliação dinâmica de código': re.compile(r'\b(?:eval|exec)\s*\('),
    'Shell habilitado': re.compile(r'\bshell\s*=\s*True\b'),
    'Verificação TLS desativada': re.compile(r'\bverify\s*=\s*False\b'),
    'Possível configuração de debug': re.compile(r'\bdebug\s*=\s*True\b', re.I),
}


def scan(raiz):
    achados = []
    for arq in arquivos(raiz):
        if arq.suffix.lower() not in EXTENSOES and not arq.name.startswith('.env'):
            continue
        conteudo = texto(arq)
        if conteudo is None:
            continue
        for n, linha in enumerate(conteudo.splitlines(), 1):
            for nome, regra in REGRAS.items():
                if regra.search(linha):
                    achados.append((str(arq.relative_to(raiz)), n, nome))
    return achados


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pasta', nargs='?', default='.')
    args = parser.parse_args()
    try:
        achados = scan(pasta(args.pasta))
    except ValueError as erro:
        parser.error(str(erro))
    for nome, linha, aviso in achados:
        print(f'{nome}:{linha} - {aviso}')
    print(f'{len(achados)} indício(s). Revisão manual necessária; não é uma auditoria completa.')
    return int(bool(achados))


if __name__ == '__main__':
    raise SystemExit(main())
