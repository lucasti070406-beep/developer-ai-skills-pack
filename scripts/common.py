"""Funções usadas pelos scripts do pacote."""
import os
from pathlib import Path

IGNORAR = {'.git', '.venv', 'venv', 'node_modules', '__pycache__', 'dist', 'build', '.pytest_cache'}
EXTENSOES = {'.py', '.js', '.ts', '.jsx', '.tsx', '.html', '.css', '.json', '.yaml', '.yml', '.toml', '.ini', '.sql', '.sh', '.java', '.php', '.rb', '.go', '.rs', '.txt', '.md', '.env', '.conf'}


def pasta(valor):
    caminho = Path(valor).expanduser().resolve()
    if not caminho.is_dir():
        raise ValueError(f'Pasta não encontrada: {caminho}')
    return caminho


def arquivos(raiz):
    for diretorio, dirs, nomes in os.walk(raiz, followlinks=False):
        base = Path(diretorio)
        dirs[:] = sorted(d for d in dirs if d not in IGNORAR and not (base / d).is_symlink())
        for nome in sorted(nomes):
            caminho = base / nome
            if not caminho.is_symlink() and caminho.is_file():
                yield caminho


def texto(caminho):
    try:
        if caminho.stat().st_size <= 1024 * 1024:
            return caminho.read_text(encoding='utf-8')
    except (OSError, UnicodeError):
        pass
    return None


def gravar_novo(caminho, conteudo):
    with caminho.open('x', encoding='utf-8') as arq:
        arq.write(conteudo)
