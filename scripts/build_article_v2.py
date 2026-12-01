"""Compila o artigo v2 (paper/artigo-v2.md -> output/pdf/artigo-v2.pdf), versão com os experimentos de drenagem 1 a 12.

Mesmo modelo oficial (paper/modelo-cg2026.tex) e mesma bibliografia do artigo v1; o v1 (paper/artigo.md,
scripts/build_article.py) não é tocado. Números, tabelas e figuras vêm de paper/gerado-v2/ (scripts/article_assets_v2.py).
Uso: python3 scripts/build_article_v2.py
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_article import widen_markdown_figures  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main():
    if not shutil.which('pandoc') or not shutil.which('latexmk'):
        raise SystemExit('Instale pandoc e latexmk (TeX Live) para compilar o artigo v2.')
    paper, output = ROOT / 'paper', ROOT / 'output' / 'pdf'
    if not (paper / 'gerado-v2' / 'numeros.tex').exists():
        raise SystemExit('Rode antes: python3 scripts/article_assets_v2.py')
    subprocess.run(['pandoc', 'artigo-v2.md', '--from=markdown', '--to=latex', '--standalone', '--number-sections',
                    '--biblatex', '--template=modelo-cg2026.tex', '--output=artigo-v2.tex'], cwd=paper, check=True)
    tex = paper / 'artigo-v2.tex'
    tex.write_text(widen_markdown_figures(tex.read_text(encoding='utf-8')), encoding='utf-8')
    output.mkdir(parents=True, exist_ok=True)
    subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error', f'-outdir={output}', 'artigo-v2.tex'],
                   cwd=paper, check=True, stdout=subprocess.DEVNULL)
    paths = [paper / 'artigo-v2.md', tex, paper / 'modelo-cg2026.tex', paper / 'referencias.bib', Path(__file__),
             ROOT / 'scripts' / 'article_assets_v2.py', output / 'artigo-v2.pdf', *sorted((paper / 'gerado-v2').glob('*'))]
    metadata = {'status': 'versão 2 (experimentos de drenagem 1 a 12), alternativa à versão de 29/11/2026',
                'tools': {t: subprocess.check_output([t, '--version'], text=True).splitlines()[0] for t in ['pandoc', 'latexmk']},
                'sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    dest = ROOT / 'artifacts' / 'artigo-v2'
    dest.mkdir(parents=True, exist_ok=True)
    (dest / 'article-build.json').write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(output / 'artigo-v2.pdf')


if __name__ == '__main__':
    main()
