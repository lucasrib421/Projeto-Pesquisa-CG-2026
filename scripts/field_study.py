"""Sequential study of reconstructed fields; explicit per-case evidence."""
import argparse
import csv
import hashlib
import json
import math
import statistics
import subprocess
from pathlib import Path
from bank_slopes import percentile
from course_check import inspect_course
from field_data import FieldData
from metrics import run_metrics
from validate_runs import read_run
from compare_outlet import geometry, read_graph
from qa_integration import ROOT


def section_stats(field,nodes,course,level):
    gradients=[];incised=eligible=excluded=0;profiles=[]
    for k in range(1,len(course)-1):
        node=course[k];a,b=nodes[course[k-1]],nodes[course[k+1]]
        tx,ty=b['x']-a['x'],b['y']-a['y'];length=math.hypot(tx,ty)
        if not length: continue
        nx,ny=-ty/length,tx/length
        center=nodes[node]; samples=[];ambiguous=False
        for d in range(-60,61,2):
            x,y=center['x']+d*nx,center['y']+d*ny
            nearest=min(range(len(course)),key=lambda q:(nodes[course[q]]['x']-x)**2+(nodes[course[q]]['y']-y)**2)
            if abs(nearest-k)>2: ambiguous=True
            h=field.sample(x,y,require_land=True)
            samples.append((d,x,y,h))
            profiles.append({'station':k,'node':node,'distance':d,'x':x,'y':y,'height':h})
        valid=not ambiguous and all(h is not None for _,_,_,h in samples)
        for row in profiles[-len(samples):]: row['eligible']=valid
        if not valid: excluded+=1;continue
        eligible+=1
        gradients.extend(abs(b[3]-a[3])/2 for a,b in zip(samples,samples[1:]))
        bed=samples[30][3]
        left=[h for d,_,_,h in samples if -60<=d<=-20]
        right=[h for d,_,_,h in samples if 20<=d<=60]
        incised+=statistics.mean(left)-bed>=level-1e-9 and statistics.mean(right)-bed>=level-1e-9
    return {'field_incision_pct':100*incised/eligible if eligible else None,
            'eligible_sections':eligible,'excluded_sections':excluded,
            'field_gradient_p95':percentile(gradients,.95) if gradients else None,
            'field_gradient_max':max(gradients) if gradients else None},profiles


def analyse(path):
    info,nodes,_,_,course=read_run(path)
    field=FieldData(path)
    metrics=run_metrics(path)
    keys=[float(k) for k in info['histogram_keys'].split(';')]
    level=statistics.median(b-a for a,b in zip(keys,keys[1:]))
    shape,profiles=section_stats(field,nodes,course,level)
    with (path/'cross_sections.csv').open('w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=['station','node','distance','x','y','height','eligible'])
        writer.writeheader();writer.writerows(profiles)
    result={'path':str(path.relative_to(ROOT)),'seed':int(info['seed']),
            'nodal_bed_mae':metrics['riverbed_error_mean'],'nodal_incised_pct':metrics['riverbed_incised_both_pct'],
            **shape,
            **{k:v for k,v in inspect_course(path).items() if k!='delivered_ids'}}
    result['inputs_sha256']={name:hashlib.sha256((path/name).read_bytes()).hexdigest()
                            for name in ['nodes.csv','edges.csv','run_info.txt','field.json','field.bin','domain.bin']}
    (path/'analysis.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--case',choices=['original','confirm'],default='original')
    parser.add_argument('--seeds',nargs='+',type=int,default=list(range(239,244)))
    parser.add_argument('--profiles',nargs='+',default=['baixo','terreno'])
    parser.add_argument('--modes',nargs='+',default=['baseline','control','channel-d1','channel-d2'])
    parser.add_argument('--generate',action='store_true')
    parser.add_argument('--allow-rejected',action='store_true',help='record explicitly incompatible bank prototypes')
    args=parser.parse_args()
    out=args.out.resolve()
    if ROOT/'artifacts' not in out.parents: parser.error('use artifacts output')
    out.mkdir(parents=True,exist_ok=True)
    data=out.parent/'datasets'/args.case
    confirmation=None
    if args.case=='confirm':
        confirmation=json.loads((ROOT/'experiments/confirm/manifest.json').read_text())
        for name,digest in confirmation['sha256'].items():
            if hashlib.sha256((ROOT/'experiments/confirm'/name).read_bytes()).hexdigest()!=digest:
                raise ValueError('Confirmation inputs changed after freeze')
    rejected=[]
    rows=[]
    for profile in args.profiles:
        csv_path=ROOT/(f'experiments/river-fig11-perfil-{profile}.csv' if args.case=='original' else f'experiments/confirm/perfil-{profile}.csv')
        for label in args.modes:
            for seed in args.seeds:
                path=data/profile/label/f'seed-{seed}'
                if not args.generate and args.allow_rejected and (path/'run_status.txt').exists() and (path/'run_status.txt').read_text().strip()=='incompatible':
                    log=(path/'run.log').read_text()
                    if 'BANK_ADAPTATION_REJECTED' not in log: raise ValueError(f'Unexplained rejected run: {path}')
                    rejected.append({'path':str(path.relative_to(ROOT)),'reason':log.split('BANK_ADAPTATION_REJECTED')[-1].strip()})
                    continue
                if args.generate:
                    path.mkdir(parents=True,exist_ok=True)
                    for name in ['analysis.json','cross_sections.csv']:
                        (path/name).unlink(missing_ok=True)
                    mode='channel' if label.startswith('channel') else label
                    extra=[]
                    if mode=='channel':
                        delay=label.split('-d')[1].split('-w')[0]
                        if delay!='never': extra+=['--spread-delay',delay]
                        if '-w' in label: extra+=['--bank-width',label.split('-w')[1]]
                    if args.case=='confirm' and mode=='baseline': extra+=['--probability-map',str(ROOT/'experiments/confirm/proba.png')]
                    with (path/'run.log').open('w') as file:
                        result=subprocess.run(['bash','scripts/launch.sh','experiment',mode,str(csv_path),str(path),'--seed',str(seed),*extra],
                                              cwd=ROOT,stdout=file,stderr=subprocess.STDOUT,timeout=180)
                    if result.returncode:
                        log=(path/'run.log').read_text()
                        if args.allow_rejected and 'BANK_ADAPTATION_REJECTED' in log:
                            rejected.append({'path':str(path.relative_to(ROOT)),'reason':log.split('BANK_ADAPTATION_REJECTED')[-1].strip()})
                            print(f'Incompatible prototype: {path}',flush=True)
                            continue
                        raise RuntimeError(f'Generation failed: {path}; read run.log')
                print(f'Analyse {args.case}/{profile}/{label}/{seed}',flush=True)
                row=analyse(path);row['profile']=profile;row['mode']=label
                rows.append(row)
    # Pairing checks use geometry and target course; widths never alter those.
    for row in rows:
        path=ROOT/row['path'];reference=data/row['profile']/'baseline'/f"seed-{row['seed']}"
        if reference.exists():
            a,ea=read_graph(reference);b,eb=read_graph(path)
            if geometry(a)!=geometry(b) or ea!=eb: raise ValueError(f'Incomparable pair: {path}')
    groups=[]
    for profile,mode in sorted({(r['profile'],r['mode']) for r in rows}):
        selected=[r for r in rows if r['profile']==profile and r['mode']==mode]
        group={'profile':profile,'mode':mode,'n':len(selected)}
        for name in ('nodal_bed_mae','nodal_incised_pct','field_bed_error_mean','field_incision_pct',
                     'field_gradient_p95','field_gradient_max','field_max_barrier_rise'):
            values=[r[name] for r in selected if r.get(name) is not None]
            group[name]=statistics.mean(values) if values else None
        group['graph_valid']=sum(r['graph_course_valid'] for r in selected)
        group['field_nonascending']=sum(r.get('field_nonascending',False) for r in selected)
        groups.append(group)
    report={'case':args.case,'stage':'reconstructed field; not hydraulic certification','sections':'2m step, +/-60m; incomplete/ambiguous sections excluded',
            'groups':groups,'runs':rows,'rejected_prototypes':rejected,'confirmation_manifest':confirmation,
            'selection':{'case':args.case,'profiles':args.profiles,'modes':args.modes,'seeds':args.seeds}}
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    lines=['# Reconstructed-field study','', '| Profile | Mode | n | Nodal incision % | Field incision % | Field p95 | Max barrier | Graph valid | Field nonascending |',
           '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for g in groups:
        f=lambda key:'NA' if g[key] is None else f'{g[key]:.6f}'
        lines.append(f"| {g['profile']} | {g['mode']} | {g['n']} | {f('nodal_incised_pct')} | {f('field_incision_pct')} | {f('field_gradient_p95')} | {f('field_max_barrier_rise')} | {g['graph_valid']} | {g['field_nonascending']} |")
    (out/'summary.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))


if __name__=='__main__': main()
