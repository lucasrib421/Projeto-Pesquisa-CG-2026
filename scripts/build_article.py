"""Build the review article from its editable manuscript and verified reports."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent.parent


def widen_markdown_figures(content):
    """Figuras vindas de imagens do Markdown (\\begin{figure} sem opção) ocupam as duas colunas.
    Figuras escritas em LaTeX no manuscrito trazem uma opção de posição ([t], [tb]...) e ficam como estão."""
    def swap(m):
        if m.group(1):
            return m.group(0)
        return r'\begin{figure*}' + m.group(2) + r'\end{figure*}'
    return re.sub(r'\\begin\{figure\}(\[[^\]]*\])?(.*?)\\end\{figure\}', swap, content, flags=re.S)


def main():
    if not shutil.which('pandoc'):
        raise SystemExit('Instale pandoc para esta tarefa; leitura do manuscrito não depende dele.')
    # Tectonic (usado na versão de 24/11) ou, na falta dele, latexmk + pdflatex do TeX Live.
    engine = 'tectonic' if shutil.which('tectonic') else 'latexmk' if shutil.which('latexmk') else None
    if engine is None:
        raise SystemExit('Instale tectonic ou latexmk (TeX Live) para compilar o PDF.')
    paper = ROOT/'paper'
    manuscript = paper/'artigo.md'
    original = json.loads((ROOT/'artifacts/execucao-2026-11-21/e3/report.json').read_text())
    confirm = json.loads((ROOT/'artifacts/execucao-2026-11-21/e5/report.json').read_text())
    if len(original['runs']) != 40 or len(confirm['runs']) != 20:
        raise ValueError('Unexpected experiment selection')
    labels = {'baseline':'referência', 'channel-d1':'D1', 'channel-d2':'D2'}
    # Modelo da disciplina: legenda acima da tabela, texto compacto, largura de uma coluna.
    table = [r'\begin{table}[tb]',
             r'\caption{Perfil baixo: médias de cinco execuções por condição. Erros em cota normalizada; p95 em cota normalizada por metro XY. Entalhe: porcentagem média das seções elegíveis, não fração da área da máscara.}',
             r'\label{tab:principal}', r'\centering\footnotesize\setlength{\tabcolsep}{3pt}', r'\begin{tabular}{llrrrr}',
             r'\toprule Caso & Condição & MAE nós & MAE campo & Entalhe (\%) & p95 \\', r'\midrule']
    for case, report in [('Original', original), ('Novo', confirm)]:
        for mode in labels:
            g = next(g for g in report['groups'] if g['profile']=='baixo' and g['mode']==mode)
            values = [f'{g[key]:.{places}f}'.replace('.', ',') for key, places in
                      [('nodal_bed_mae',5), ('field_bed_error_mean',5), ('field_incision_pct',2), ('field_gradient_p95',6)]]
            expected = f"| {case}, {labels[mode]} | " + ' | '.join(values) + ' |'
            if expected not in manuscript.read_text():
                raise ValueError(f'Table in manuscript differs from data: {expected}')
            table.append(f'{case} & {labels[mode]} & ' + ' & '.join(values) + r' \\')
    table += [r'\bottomrule\end{tabular}', r'\end{table}']
    (paper/'tabela-principal.tex').write_text('\n'.join(table)+'\n')
    subprocess.run(['pandoc','artigo.md','--from=markdown','--to=latex','--standalone',
                    '--number-sections','--biblatex','--template=modelo-cg2026.tex',
                    '--lua-filter=tabela-artigo.lua','--output=artigo.tex'], cwd=paper, check=True)
    tex = paper/'artigo.tex'
    # The multi-panel scientific plots need the full page width for legibility.
    tex.write_text(widen_markdown_figures(tex.read_text()))
    output = ROOT/'output/pdf'
    output.mkdir(parents=True, exist_ok=True)
    if engine == 'tectonic':
        subprocess.run(['tectonic','--keep-logs','--keep-intermediates','--outdir',str(output),'artigo.tex'], cwd=paper, check=True)
    else:
        subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error',f'-outdir={output}','artigo.tex'],
                       cwd=paper, check=True, stdout=subprocess.DEVNULL)
    paths = [manuscript, tex, paper/'modelo-cg2026.tex', paper/'tabela-principal.tex', paper/'referencias.bib',
             paper/'tabela-artigo.lua', Path(__file__), output/'artigo.pdf',
             ROOT/'artifacts/execucao-2026-11-21/e3/report.json', ROOT/'artifacts/execucao-2026-11-21/e5/report.json',
             *sorted((paper/'figures').glob('*.pdf')), *sorted((paper/'gerado').glob('*'))]
    metadata = {'status':'version for the 29/11/2026 delivery',
                'format_decision':'official course template (paper/modelo-oficial/artigo_cg_conferencia.tex), '
                                  'used through paper/modelo-cg2026.tex with the preamble unchanged',
                'tools':{t:subprocess.check_output([t,'--version'],text=True).splitlines()[0] for t in ['pandoc',engine]},
                'sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    (ROOT/'artifacts/entrega-2026-11-24/article-build.json').write_text(json.dumps(metadata,indent=2,ensure_ascii=False)+'\n')
    print(output/'artigo.pdf')


if __name__ == '__main__':
    main()
