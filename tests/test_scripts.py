import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class TestFerramentas(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.projeto = self.base / 'projeto'
        self.projeto.mkdir()

    def executar(self, script, *args):
        return subprocess.run([sys.executable, str(ROOT / 'scripts' / (script + '.py')), *map(str, args)], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30)

    def test_security_scan(self):
        (self.projeto / 'config.py').write_text('password = "fake-secret-123"\n', encoding='utf-8')
        r = self.executar('security_scan', self.projeto)
        self.assertEqual(r.returncode, 1)
        self.assertIn('config.py:1', r.stdout)
        self.assertNotIn('fake-secret-123', r.stdout)
        (self.projeto / 'config.py').unlink()
        self.assertEqual(self.executar('security_scan', self.projeto).returncode, 0)

    def test_review(self):
        (self.projeto / 'bad.py').write_text('def x(:\n', encoding='utf-8')
        r = self.executar('code_review', self.projeto)
        self.assertEqual(r.returncode, 1)
        self.assertIn('sintaxe', r.stdout)

    def test_test_runner(self):
        self.assertEqual(self.executar('test_runner', self.projeto).returncode, 2)
        (self.projeto / 'test_demo.py').write_text('import unittest\nclass T(unittest.TestCase):\n    def test_ok(self):\n        self.assertTrue(True)\n', encoding='utf-8')
        self.assertEqual(self.executar('test_runner', self.projeto).returncode, 0)
        (self.projeto / 'test_demo.py').write_text('import unittest\nclass T(unittest.TestCase):\n    def test_bad(self):\n        self.assertTrue(False)\n', encoding='utf-8')
        self.assertEqual(self.executar('test_runner', self.projeto).returncode, 1)

    @unittest.skipUnless(shutil.which('git'), 'Git não instalado')
    def test_github_check(self):
        subprocess.run(['git', 'init', '-q', str(self.projeto)], check=True, capture_output=True)
        r = self.executar('github_check', self.projeto)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('README.md: ausente', r.stdout)

    def test_performance(self):
        r = self.executar('performance', '--runs', '2', '--', sys.executable, '-c', 'print(1)')
        self.assertEqual(r.returncode, 0)
        self.assertIn('Mediana:', r.stdout)
        self.assertEqual(self.executar('performance', '--runs', '1', '--', sys.executable, '-c', 'raise SystemExit(3)').returncode, 1)

    def test_backup(self):
        (self.projeto / 'dados.txt').write_text('dados originais', encoding='utf-8')
        zip_path = self.base / 'backup.zip'
        self.assertEqual(self.executar('backup', self.projeto, zip_path).returncode, 0)
        with ZipFile(zip_path) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read('dados.txt'), b'dados originais')
        anterior = zip_path.read_bytes()
        self.assertEqual(self.executar('backup', self.projeto, zip_path).returncode, 2)
        self.assertEqual(zip_path.read_bytes(), anterior)
        self.assertEqual(self.executar('backup', self.projeto, self.projeto / 'interno.zip').returncode, 2)

    def test_readme(self):
        (self.projeto / 'package.json').write_text('{}', encoding='utf-8')
        r = self.executar('readme_generator', self.projeto)
        self.assertIn('JavaScript', r.stdout)
        self.assertFalse((self.projeto / 'README.md').exists())
        self.assertEqual(self.executar('readme_generator', self.projeto, '--write').returncode, 0)
        anterior = (self.projeto / 'README.md').read_bytes()
        self.assertEqual(self.executar('readme_generator', self.projeto, '--write').returncode, 2)
        self.assertEqual((self.projeto / 'README.md').read_bytes(), anterior)

    def test_builder_python(self):
        novo = self.base / 'python'
        self.assertEqual(self.executar('project_builder', novo).returncode, 0)
        self.assertEqual(self.executar('test_runner', novo).returncode, 0)
        self.assertEqual(self.executar('project_builder', novo).returncode, 2)

    def test_builder_web(self):
        novo = self.base / 'web'
        self.assertEqual(self.executar('project_builder', novo, '--tipo', 'web').returncode, 0)
        self.assertTrue((novo / 'index.html').exists())
        self.assertTrue((novo / 'script.js').exists())
        self.assertTrue((novo / 'style.css').exists())

    def test_install(self):
        destino = self.base / 'skills'
        self.assertEqual(self.executar('install', destino).returncode, 0)
        instalado = destino / 'pacote-programador'
        self.assertEqual(self.executar('validate', instalado).returncode, 0)
        self.assertEqual(self.executar('install', destino).returncode, 2)

    def test_validate(self):
        self.assertEqual(self.executar('validate').returncode, 0)
        self.assertEqual(self.executar('validate', self.projeto).returncode, 1)


if __name__ == '__main__':
    unittest.main()
