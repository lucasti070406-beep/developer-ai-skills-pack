"""Cria um projeto inicial Python ou web estático em uma pasta nova."""
import argparse
from pathlib import Path
from common import gravar_novo

MODELOS = {
    'python': {'main.py': 'def saudacao(nome):\n    return f"Olá, {nome}!"\n\n\nif __name__ == "__main__":\n    print(saudacao("mundo"))\n', 'tests/test_main.py': 'import unittest\nfrom main import saudacao\n\n\nclass TestSaudacao(unittest.TestCase):\n    def test_nome(self):\n        self.assertEqual(saudacao("Ana"), "Olá, Ana!")\n', 'README.md': '# Projeto Python\n\nExecute `python main.py`.\n\nTestes: `python -m unittest discover -s tests`.\n', '.gitignore': '__pycache__/\n.venv/\n.env\n'},
    'web': {'index.html': '<!doctype html>\n<html lang="pt-BR">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>Meu projeto</title>\n  <link rel="stylesheet" href="style.css">\n</head>\n<body>\n  <main><h1>Meu projeto</h1><button id="botao">Clique aqui</button><p id="mensagem" aria-live="polite"></p></main>\n  <script src="script.js" defer></script>\n</body>\n</html>\n', 'style.css': 'body { font-family: system-ui, sans-serif; margin: 2rem; }\nmain { max-width: 40rem; margin: auto; }\nbutton { padding: .7rem 1rem; }\n', 'script.js': 'document.querySelector("#botao").addEventListener("click", () => {\n  document.querySelector("#mensagem").textContent = "Funcionou!";\n});\n', 'README.md': '# Projeto web\n\nAbra index.html no navegador.\n', '.gitignore': 'node_modules/\n.env\n'}
}


def criar(destino, tipo):
    destino.mkdir(parents=False, exist_ok=False)
    for nome, conteudo in MODELOS[tipo].items():
        arq = destino / nome
        arq.parent.mkdir(parents=True, exist_ok=True)
        gravar_novo(arq, conteudo)
    return len(MODELOS[tipo])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('destino', type=Path)
    p.add_argument('--tipo', choices=MODELOS, default='python')
    args = p.parse_args()
    try:
        print(f'{criar(args.destino, args.tipo)} arquivos criados em {args.destino}.')
        return 0
    except OSError as erro:
        print(f'Erro: {erro}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
