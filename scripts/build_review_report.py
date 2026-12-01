"""Generate scientific figures, modular TeX and an INTERNAL review PDF.

This report deliberately does not impersonate the missing official course template.
"""
import argparse
import csv
import json
import math
import re
import statistics
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak

from field_data import FieldData
from validate_runs import read_run
from qa_integration import ROOT


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-root',type=Path,default=ROOT/'artifacts/execucao-2026-11-21')
    args=parser.parse_args();run=args.run_root.resolve()
    original=json.loads((run/'e3/report.json').read_text())
    confirm=json.loads((run/'e5/report.json').read_text())
    pilot=json.loads((run/'e4/acceptance.json').read_text())
    assert len(original['runs'])==40 and len(confirm['runs'])==20
    figures=ROOT/'paper/figures';figures.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,
                         'axes.grid':True,'grid.alpha':.18,'savefig.dpi':200})
    def save(fig,name):
        fig.savefig(figures/f'{name}.png',bbox_inches='tight')
        fig.savefig(figures/f'{name}.pdf',bbox_inches='tight')
        plt.close(fig)
    labels={'baseline':'Referência','control':'Controle','channel-d1':'D1','channel-d2':'D2'}
    modes=['baseline','channel-d1','channel-d2']
    def group(report,mode,profile='baixo'):
        return next(g for g in report['groups'] if g['mode']==mode and g['profile']==profile)

    # Error in two different objects: nodes and the actual reconstructed field.
    fig,axes=plt.subplots(1,2,figsize=(7.6,2.7),sharey=True)
    for ax,report,title in zip(axes,[original,confirm],['Caso original','Novo traçado']):
        x=np.arange(3);w=.34
        for offset,key,color,label in [(-w/2,'nodal_bed_mae','#2c7fb8','Nós'),(w/2,'field_bed_error_mean','#d95b44','Campo')]:
            values=[];errors=[]
            for mode in modes:
                sample=[r[key] for r in report['runs'] if r['mode']==mode and r['profile']=='baixo']
                values.append(statistics.mean(sample));errors.append(statistics.stdev(sample))
            ax.bar(x+offset,values,w,yerr=errors,capsize=2,color=color,label=label)
        ax.set_xticks(x,[labels[m] for m in modes]);ax.set_title(title);ax.set_ylim(bottom=0)
    axes[0].set_ylabel('Erro absoluto médio de cota');axes[1].legend(frameon=False)
    fig.suptitle('Cinco sementes por método; média e desvio padrão',fontsize=10)
    fig.tight_layout();save(fig,'erro-nos-campo')

    fig,axes=plt.subplots(1,2,figsize=(7.6,2.6))
    x=np.arange(3);w=.34
    for offset,report,color,label in [(-w/2,original,'#2c7fb8','Original'),(w/2,confirm,'#d95b44','Novo')]:
        axes[0].bar(x+offset,[group(report,m)['field_incision_pct'] for m in modes],w,color=color,label=label)
        axes[1].bar(x+offset,[group(report,m)['field_gradient_p95'] for m in modes],w,color=color,label=label)
    for ax in axes: ax.set_xticks(x,[labels[m] for m in modes])
    axes[0].set_ylabel('Entalhe bilateral no campo (%)');axes[0].set_ylim(0,100)
    axes[1].set_ylabel('p95 médio (cota normalizada / m)');axes[1].legend(frameon=False)
    fig.tight_layout();save(fig,'compromisso')

    base=run/'datasets/original/baixo/channel-d2/seed-239'
    rows=list(csv.DictReader((base/'cross_sections.csv').open()))
    eligible=sorted({int(r['station']) for r in rows if r['eligible']=='True'})
    station=eligible[len(eligible)//2]
    fig,ax=plt.subplots(figsize=(7.3,2.7))
    for mode,color,label in [('baseline','#777777','Referência'),('channel-d1','#3976ad','D1'),
                             ('channel-d2','#007f70','D2'),('channel-d2-w30','#d95b44','W30 (não aprovado)')]:
        path=run/f'datasets/original/baixo/{mode}/seed-239/cross_sections.csv'
        sample=[r for r in csv.DictReader(path.open()) if int(r['station'])==station]
        ax.plot([float(r['distance']) for r in sample],[float(r['height']) for r in sample],label=label,color=color)
    ax.axvline(0,color='black',ls=':',lw=.8);ax.set_xlabel('Distância transversal (m XY)')
    ax.set_ylabel('Cota normalizada');ax.set_title(f'Perfil baixo, semente 239, estação {station}')
    ax.legend(ncol=4,fontsize=8,frameon=False);fig.tight_layout();save(fig,'perfil-transversal')

    fig,axes=plt.subplots(1,3,figsize=(8,3),sharex=True,sharey=True)
    for ax,case,mode,title in zip(axes,['original','confirm','original'],['channel-d2','channel-d2','channel-d2-w30'],
                                 ['Original D2','Novo traçado D2','W30: piloto não aprovado']):
        path=run/f'datasets/{case}/baixo/{mode}/seed-239';field=FieldData(path)
        values=np.array([field.normalize(v) for v in field.values]).reshape(field.ny,field.nx)
        values=np.ma.masked_where(np.array(list(field.land)).reshape(field.ny,field.nx)==0,values)
        image=ax.imshow(values,origin='lower',extent=[field.x0,field.x1,field.y0,field.y1],vmin=0,vmax=1,cmap='Greys')
        _,nodes,_,_,course=read_run(path)
        ax.plot([nodes[i]['x'] for i in course],[nodes[i]['y'] for i in course],color='#0075ac',lw=1)
        ax.set_title(title,fontsize=9);ax.set_xlabel('x (m XY)');ax.grid(False)
    axes[0].set_ylabel('y (m XY)');fig.colorbar(image,ax=axes,shrink=.7,label='Cota normalizada')
    save(fig,'campos-e-guia')

    fig,ax=plt.subplots(figsize=(7.5,1.65));ax.set_xlim(0,7);ax.set_ylim(-.5,1);ax.axis('off')
    for k,text in enumerate(['CSV','Grafo +\nsementes','Crescimento','Cotas /\nhistograma','Isolinhas','Campo','Dados /\nPNG']):
        ax.text(k+.42,.4,text,ha='center',va='center',fontsize=8,bbox={'boxstyle':'round,pad=.4','fc':'#edf4f7','ec':'#537586'})
        if k<6: ax.add_patch(FancyArrowPatch((k+.8,.4),(k+1.03,.4),arrowstyle='->',mutation_scale=8,color='#537586'))
    ax.text(3.5,-.25,'Protótipo opcional: entre cotas e isolinhas; desligado por padrão',ha='center',fontsize=8,color='#a34232')
    save(fig,'pipeline')

    o1,o2=group(original,'channel-d1'),group(original,'channel-d2')
    c0,c1,c2=group(confirm,'baseline'),group(confirm,'channel-d1'),group(confirm,'channel-d2')
    pages=[
      ('Escopo e resultado da execução',[
        'Este relatório interno organiza a execução de uma investigação de Computação Gráfica a partir do AppIso de Huftier et al. (2026) e da extensão de rio manual já implementada pela equipe. Não é o artigo final no modelo oficial da disciplina. O modelo não foi localizado e foi solicitado ao usuário.',
        'O trabalho preservou a base dos autores e o percurso/cotas/atraso do colega. Foram acrescentados controle de falhas, exportação numérica, contrato de entrada/saída, medidas no campo reconstruído e um protótipo opcional de transição das margens. A cópia permaneceu local, sem remotos e fora da branch main.',
        'Foram gerados 60 casos de comparação (40 exploratórios e 20 de confirmação), além de testes de integração e dois pilotos de largura. As análises anteriores de 135 casos publicados e de 70 casos reaproveitados não são execuções novas somáveis a esses números.',
        'Conclusão principal: cotas nodais e imagem reconstruída precisam ser verificadas separadamente. O canal controla melhor o alvo nodal e o atraso define um compromisso de forma, mas a trajetória final não foi certificada como não ascendente. O piloto mais suave falhou no critério de conectividade do campo e permanece desligado.'
      ],None),
      ('Método, autoria e representações',[
        'A malha e os ranks fazem parte do método original; o projeto não introduziu grafos em um sistema que não os possuía. A extensão do colega projeta uma linha CSV na malha, transforma suas cotas-alvo em ranks de sementes e controla quando o leito passa a propagar o crescimento.',
        'O histograma associa as posições na ordem de crescimento às 12 classes de altura. As isolinhas são extraídas e reescaladas no editor; a reconstrução interpola distâncias a essas curvas. Por isso uma altura no grafo não é automaticamente a altura final no mesmo XY.',
        'O arquivo field.bin preserva float64 little-endian em ordem j-major/i-fast. field.json registra caixa, dimensões, hash e transformação de escala; domain.bin registra a máscara. O mesmo HeightField produz dados e PNG16. Uma rampa h=2x+3y+7 validou eixos, valores e inversão vertical dos pixels.',
        'A interface Qt permite editar isolinhas e explorar o terreno em 3D. O botão Generation utiliza V3 original; o rio CSV usa a extensão derivada de V1. --stay permite inspecionar o resultado, mas editar ou gerar novamente cria outra versão. O mapa rotulado Noise corresponde a P nesse pipeline.'
      ],'pipeline'),
      ('QA do ambiente e da implementação',[
        'A execução utilizou Mac arm64 e Docker Linux, Ubuntu 26.04, Qt 6.10.2, Mesa/Xvfb, GCC 15 e CMake 4.2.3. Python 3.12.13 e uv 0.11.24 são fixados pelo mise; dependências de figuras/PDF estão em uv.lock. A compilação usou dois processos e os experimentos foram seriais.',
        'O teste da classe real criou 63 nós, sendo 27 de costa, 19 de um anel reservado e 17 interiores. O canal sem liberação do anel ficou sem frente e devolveu falha. A guarda impede a conversão de ranks incompletos; DBL_MAX é finito, portanto isfinite isoladamente não detecta a sentinela.',
        'Os dois casos normais de integração preservaram ranks, cotas e topologia publicados. Foram testados colisão no caminho de imagem, tentativa fracassada sobre arquivos antigos, CSV malformado, NaN, faixa inválida, perfil não monotônico e reparo explícito. PNG/SVG devem ser novos e legíveis antes de complete.',
        'As 40 regressões leves cobrem também rampa, seções analíticas, depressão fechada e operador C++ de margens. O status complete é integridade de execução, não aprovação científica. O relatório de aceitação do protótipo é separado. Falhas e tentativas preparatórias permanecem registradas nos relatórios E0-E4.'
      ],None),
      ('Experimento original: forma e precisão',[
        'A bancada original fixa máscara, histograma e aproximadamente três mil nós. Cada perfil foi comparado em cinco sementes com referência P pintado, controle uniforme, D1 e D2. Os pares mantêm geometria, arestas e linha de medição. As sementes variam a discretização e o crescimento; não são cinco localidades.',
        f'No perfil baixo, o entalhe nos cortes do campo foi {o1["field_incision_pct"]:.2f}% em D1 e {o2["field_incision_pct"]:.2f}% em D2. Os p95 médios foram {o1["field_gradient_p95"]:.6f} e {o2["field_gradient_p95"]:.6f} cota normalizada/m. A maior incisão acompanha margens com maior variação local.',
        'Os cortes são perpendiculares à tangente local, com passo 2 m e alcance de 60 m por lado. Cortes fora da máscara ou ambíguos são excluídos, com contagens por caso. O entalhe usa diferença de pelo menos uma classe entre o leito e médias de margens a 20-60 m. Não é um limite físico de naturalidade.',
        'O receptor é selecionado pela geometria, uma vez por semente. A extensão máxima declarada é uma aresta de 3r; o canal satisfaz esse contrato em quatro de cinco sementes. A semente 242 não tem receptor nesse alcance. A tolerância não foi ampliada para fazer a saída passar.'
      ],'compromisso'),
      ('Confirmação e resultados desfavoráveis',[
        'Uma segunda linha foi congelada antes dos resultados: deslocamento lateral de 40*sin(pi*s/L), preservando extremos e cotas. O sinal foi escolhido somente pela máscara. Um mapa P correspondente tem largura nominal efetiva de 50 m após potência quatro, antes da quantização e do piso de pesos. CSV e mapa tiveram hashes registrados no commit d47c7fd.',
        f'O novo traçado manteve o compromisso: entalhe no campo de {c1["field_incision_pct"]:.2f}% em D1 e {c2["field_incision_pct"]:.2f}% em D2. A média do erro nodal foi {c0["nodal_bed_mae"]:.5f} na referência e {c2["nodal_bed_mae"]:.5f} em D2.',
        f'Entretanto, o erro médio observado no campo foi {c0["field_bed_error_mean"]:.5f} na referência e {c2["field_bed_error_mean"]:.5f} em D2. O ganho nodal não se transfere automaticamente à reconstrução. São cinco sementes, sem inferência de superioridade estatística ou universal.',
        'Nenhum dos percursos reconstruídos passou no teste estrito de não ascensão com amostragem de meia célula e tolerância 1e-6 normalizada. O resultado trata a linha indicada: não equivale a provar que toda a superfície seja uma bacia fechada ou que inexista outra rota de descida.'
      ],'erro-nos-campo'),
      ('Protótipo local: ganho visual recusado',[
        'Foi implementada uma mistura de suporte compacto entre o terreno original e a cota interpolada do leito, com alcance W. O operador recebe o percurso pronto, protege leito/costa/exterior e atua entre cotagem e isolinhas. Altera a distribuição de alturas e não conserva automaticamente o histograma nem a garantia baseada no rank.',
        'As larguras 30 m e 60 m e os critérios de aceitação foram fixados antes do piloto. Com W30, o p95 passou de 0,008683 para 0,006320 e o entalhe de 61,90% para 52,38%. Leito e exterior permaneceram inalterados; a distância entre CDFs nodais foi 0,022438. W60 foi rejeitado por sete pontos de sobreposição ambígua.',
        'Apesar da redução de variação, W30 introduziu 1.622 células adicionais no conjunto sem conexão não ascendente à costa da máscara, no teste discreto de oito vizinhos. O total passou de 37.038 para 38.568, pois algumas células antigas também se recuperaram. O teste foi validado com pico, patamar e depressão sintéticos.',
        'Esse foi o único critério de aceitação que falhou no piloto válido, e não foi dispensado após observar a melhora visual. O protótipo permanece experimental e desligado. O resultado negativo delimita a dificuldade da adaptação; não justifica trocar o gerador ou alegar correção hidráulica.'
      ],'perfil-transversal'),
      ('Imagens, escala e limites da evidência',[
        'As imagens abaixo usam a mesma escala normalizada e campos realmente exportados. A linha azul indica o percurso de referência; não é água simulada nem prova de existência de um canal. O PNG original é normalizado por campo, por isso brilho isolado não substitui cotas numéricas.',
        'A escala vertical configurada no editor era 0-2500 e não está calibrada por um terreno real. O arquivo de metadados permite inverter essa transformação. A aparência de um precipício também depende da escala de apresentação, mas a comparação de variações normalizadas permanece necessária.',
        'O teste de conexão do campo usa grade 512x512, oito vizinhos e costa da máscara. Não é prova contínua, hidrodinâmica ou análise de convergência de resolução. Planos conectados não garantem força motriz para a água. O teste do curso também não delimita uma bacia hidrográfica.',
        'Outras limitações: uma máscara, dois perfis exploratórios e apenas um novo traçado; diferença entre largura do guia P e leito nodal; escolha exploratória de D; ausência de estudo com MDE geográfico. A contribuição defensável é controle e avaliação reproduzível do canal, acompanhados dos limites observados.'
      ],'campos-e-guia'),
      ('Reprodução, referências e próxima revisão',[
        'O pacote inclui código, entradas congeladas, mise.toml, uv.lock, relatórios por etapa, figuras vetoriais e fontes modulares LaTeX. A reprodução rápida compila e executa a integração; a completa regenera os casos de forma serial. Dados volumosos ficam locais em datasets/ e podem ser reconstruídos.',
        'Não foi fornecido o modelo LaTeX específico da disciplina. Este PDF é um relatório interno de revisão, e paper/conteudo.tex é um rascunho modular para inserção no modelo correto. Não substituem a entrega oficial de 8-12 páginas. Nenhum arquivo foi publicado ou enviado ao GitHub.',
        'O uso de IA apoiou leitura, implementação, QA, pesquisa e redação. Resultados foram conferidos por execução e verificadores; a equipe ainda deve revisar autoria, texto, hipóteses e defesa. O professor não foi incluído automaticamente como autor. Publicação e eventual apresentação permanecem sob controle do usuário.'
      ],None),
    ]

    # Modular TeX: no substitute documentclass or guessed course template.
    markdown=['# Conteúdo técnico para revisão','',
              '**Rascunho de conteúdo: inserir e revisar no modelo oficial da disciplina, ainda não fornecido.**','']
    for title,paragraphs,figure in pages:
        markdown+=['## '+title,'',*sum(([p,''] for p in paragraphs),[])]
        if figure: markdown+=['![Figura: '+title+'](figures/'+figure+'.png)','']
    (ROOT/'paper/conteudo.md').write_text('\n'.join(markdown).rstrip()+'\n')
    def tex_escape(text):
        return re.sub(r'([&%$#_{}])',r'\\\1',text)
    tex=['% Rascunho modular para revisão. Inserir no modelo oficial; não é artigo final.',
         '% Equipe conforme README: Lucas Santos, João Victor e Luis Fhilipe.',
         '% Figura/tabela/citações devem ser adaptadas à estrutura obrigatória do modelo.']
    for title,paragraphs,figure in pages:
        tex.append('\\section{'+tex_escape(title)+'}')
        tex.extend(tex_escape(p)+'\n' for p in paragraphs)
        if figure:
            tex += ['\\begin{figure}[t]','\\centering',f'\\includegraphics[width=\\linewidth]{{figures/{figure}.pdf}}',
                    '\\caption{'+tex_escape(title)+'. Dados da execução local; consultar limites no texto.}', '\\end{figure}']
    tex += ['\\paragraph{Base bibliográfica} O método por isolinhas segue \\cite{huftier2026}; controles por curvas e seções são contextualizados por \\cite{hnaidi2010,peytavie2019,guerin2022}. As figuras utilizam Matplotlib \\cite{hunter2007}.',
            '\\input{resultados.tex}','% Usar o estilo bibliográfico exigido pelo modelo oficial.', '\\bibliography{referencias}']
    (ROOT/'paper/conteudo.tex').write_text('\n\n'.join(tex)+'\n')
    table=['\\begin{table*}[t]','\\centering\\small','\\begin{tabular}{lllrrrr}',
           'Caso & Perfil & Modo & MAE nós & MAE campo & Entalhe campo & p95 \\\\ \\hline']
    for case,report in [('Original',original),('Novo',confirm)]:
        for g in report['groups']:
            table.append(f"{case} & {g['profile']} & {labels[g['mode']]} & {g['nodal_bed_mae']:.5f} & {g['field_bed_error_mean']:.5f} & {g['field_incision_pct']:.2f} & {g['field_gradient_p95']:.6f} \\\\")
    table+=['\\end{tabular}','\\caption{Médias de cinco sementes. Cotas normalizadas; p95 em cota por metro XY.}', '\\end{table*}']
    (ROOT/'paper/resultados.tex').write_text('\n'.join(table)+'\n')

    # Internal review PDF, visually checked separately from the eventual article.
    font_path=Path(matplotlib.get_data_path())/'fonts/ttf'
    pdfmetrics.registerFont(TTFont('Review',str(font_path/'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('ReviewBold',str(font_path/'DejaVuSans-Bold.ttf')))
    pdfmetrics.registerFontFamily('Review',normal='Review',bold='ReviewBold',italic='Review',boldItalic='ReviewBold')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='ReviewBody',fontName='Review',fontSize=9.2,leading=13,spaceAfter=9,textColor=colors.HexColor('#253444')))
    styles.add(ParagraphStyle(name='ReviewTitle',fontName='ReviewBold',fontSize=18,leading=22,spaceAfter=13,textColor=colors.HexColor('#17324d')))
    styles.add(ParagraphStyle(name='ReviewSmall',fontName='Review',fontSize=8,leading=11,spaceAfter=6))
    body=styles['ReviewBody'];small=styles['ReviewSmall']
    def paragraph(text,style=body): return Paragraph(escape(text),style)
    def make_table(data,widths):
        rows=[[paragraph(str(v),small) for v in row] for row in data]
        table=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
        table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8f0f4')),
                                   ('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#537586')),
                                   ('BOTTOMPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5)]))
        return table
    story=[]
    for index,(title,paragraphs,figure) in enumerate(pages):
        if index: story.append(PageBreak())
        story.append(Paragraph(f'{index+1}. {escape(title)}',styles['ReviewTitle']))
        if index==0:
            story.append(paragraph('Canal prescrito por cotas - revisão técnica de 21/11/2026',small))
        for p in paragraphs: story.append(paragraph(p))
        if figure:
            image=Image(str(figures/f'{figure}.png'))
            width=505;image.drawHeight*=width/image.drawWidth;image.drawWidth=width
            story.append(Spacer(1,6));story.append(image)
            if figure=='campos-e-guia': story.append(paragraph('Campos em escala comum. A linha é guia de localização; o protótipo W30 não foi aprovado.',small))
        if index==0:
            story.append(make_table([['Etapa','Resultado'],['E0','Integração real e falhas verificadas'],['E1','Campo numérico e PNG correspondentes'],
                                    ['E2','Contrato e diagnósticos separados'],['E3','40 campos exploratórios'],['E4','Pilotos não aprovados; desligados'],
                                    ['E5','20 casos de confirmação'],['E6','Conteúdo preparado; modelo oficial pendente']],[55,450]))
        if index==2:
            story.append(make_table([['Verificação','Evidência'],['Crescimento bloqueado','17 nós interiores sem rank; retorno de falha'],
                                    ['Compatibilidade','Ranks/cotas/topologia preservados, operador desligado'],['Arquivos e entradas','Colisão visual, stale rerun e sete entradas reais'],
                                    ['Testes leves','40 testes, incluindo módulos C++ e campos analíticos']],[140,365]))
        if index==7:
            for command in ['mise run backend start','mise run reproduce --quick','mise run reproduce --out artifacts/repro-nova',
                            'mise run report --run-root artifacts/execucao-2026-11-21']:
                story.append(paragraph(command,small))
            references=[
                'Huftier et al. (2026). Terrain Synthesis and Authoring based on Iso-Contours. CGF. doi:10.1111/cgf.70389.',
                'Hnaidi et al. (2010). Feature based terrain generation using diffusion equation. CGF 29, 2179-2186. doi:10.1111/j.1467-8659.2010.01806.x.',
                'Peytavie et al. (2019). Procedural Riverscapes. CGF 38(7), 35-46. doi:10.1111/cgf.13814.',
                'Guérin et al. (2022). Gradient Terrain Authoring. CGF 41(2), 85-95. doi:10.1111/cgf.14460.',
                'Hunter (2007). Matplotlib: A 2D Graphics Environment. CSE 9(3), 90-95. doi:10.1109/MCSE.2007.55.',
            ]
            story.append(Spacer(1,10))
            story.extend(paragraph(r,small) for r in references)
    output=ROOT/'output/pdf';output.mkdir(parents=True,exist_ok=True)
    pdf=output/'relatorio-revisao.pdf'
    def footer(canvas,doc):
        canvas.saveState();canvas.setFont('Review',7)
        canvas.setFillColor(colors.HexColor('#537586'))
        canvas.drawString(43,23,'Revisão técnica - não substitui o modelo oficial da disciplina')
        canvas.drawRightString(A4[0]-43,23,str(doc.page));canvas.restoreState()
    SimpleDocTemplate(str(pdf),pagesize=A4,rightMargin=43,leftMargin=43,topMargin=40,bottomMargin=40,
                      title='Canal prescrito por cotas: relatório de revisão',author='Equipe do projeto; apoio de Codex').build(story,onFirstPage=footer,onLaterPages=footer)
    print(pdf)


if __name__=='__main__':main()
