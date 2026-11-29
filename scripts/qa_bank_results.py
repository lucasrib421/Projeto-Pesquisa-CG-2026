"""Audit a bank prototype against criteria frozen before the pilot."""
import argparse
import bisect
import hashlib
from collections import deque
import json
import math
from pathlib import Path
from field_data import FieldData
from validate_runs import read_run


def verified_analysis(path):
    result=json.loads((path/'analysis.json').read_text())
    if not result.get('inputs_sha256'): raise ValueError('Analysis has no input hashes; rerun field-study analysis')
    for name,digest in result['inputs_sha256'].items():
        if hashlib.sha256((path/name).read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Stale analysis: {path}/{name}')
    return result


def comparable_fields(a,b):
    for key in ['dtype','order','nx','ny','box','source_isoline_range','display_isoline_range','png_flip_y']:
        if a.meta[key]!=b.meta[key]: raise ValueError(f'Incomparable fields: {key}')
    if a.land!=b.land: raise ValueError('Incomparable land masks')


def field_unreachable(field):
    if field.land is None: raise ValueError('domain mask required')
    nx,ny=field.nx,field.ny
    h=[field.normalize(v) for v in field.values]
    reached=bytearray(nx*ny);queue=deque()
    offsets=[(i,j) for i in (-1,0,1) for j in (-1,0,1) if i or j]
    for j in range(1,ny-1):
        for i in range(1,nx-1):
            n=j*nx+i
            if field.land[n] and any(not field.land[(j+b)*nx+i+a] for a,b in offsets):
                reached[n]=1;queue.append(n)
    while queue:
        n=queue.popleft();j,i=divmod(n,nx)
        for a,b in offsets:
            x,y=i+a,j+b
            if not (0<=x<nx and 0<=y<ny): continue
            v=y*nx+x
            if field.land[v] and not reached[v] and h[v]>=h[n]-1e-6:
                reached[v]=1;queue.append(v)
    return {n for n in range(nx*ny) if field.land[n] and not reached[n]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline',type=Path);parser.add_argument('candidate',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    base=verified_analysis(args.baseline)
    new=verified_analysis(args.candidate)
    info,nodes,edges,_,course=read_run(args.baseline)
    config,changed,new_edges,_,new_course=read_run(args.candidate)
    if nodes.keys()!=changed.keys() or edges!=new_edges or course!=new_course:
        raise ValueError('Incomparable graph/course')
    for key in ['mode','seed','poisson_radius','spread_delay_levels','histogram_keys','histogram_counts']:
        if info[key]!=config[key]: raise ValueError(f'Incomparable configuration: {key}')
    for i in nodes:
        for key in ['x','y','rank','coast','river_index','target_elevation']:
            if nodes[i].get(key)!=changed[i].get(key): raise ValueError(f'Incomparable node {i}: {key}')
    width=float(config['bank_width'])
    old_h=sorted(r['height'] for r in nodes.values());new_h=sorted(r['height'] for r in changed.values())
    ks=max(abs(bisect.bisect_right(old_h,h)-bisect.bisect_right(new_h,h))/len(nodes) for h in sorted(set(old_h+new_h)))
    def distance_to_course(p):
        best=float('inf')
        for a,b in zip(course,course[1:]):
            a,b=nodes[a],nodes[b];vx,vy=b['x']-a['x'],b['y']-a['y']
            t=max(0,min(1,((p['x']-a['x'])*vx+(p['y']-a['y'])*vy)/(vx*vx+vy*vy)))
            best=min(best,math.hypot(p['x']-a['x']-t*vx,p['y']-a['y']-t*vy))
        return best
    bed_change=max(abs(nodes[i]['height']-changed[i]['height']) for i in course)
    exterior=max([0,*[abs(nodes[i]['height']-changed[i]['height']) for i in nodes if distance_to_course(nodes[i])>=width+.001]])
    original_field,new_field=FieldData(args.baseline),FieldData(args.candidate)
    comparable_fields(original_field,new_field)
    old_unreachable=field_unreachable(original_field);new_unreachable=field_unreachable(new_field)
    checks={
        'bed_preserved':bed_change<=1e-9,'exterior_preserved':exterior<=1e-9,
        'p95_reduced':new['field_gradient_p95']<base['field_gradient_p95'],
        'maximum_not_increased':new['field_gradient_max']<=base['field_gradient_max']+1e-9,
        'incision_retained':new['field_incision_pct']>=max(base['field_incision_pct']*.8,base['field_incision_pct']-10),
        'course_barrier_not_increased':new['field_max_barrier_rise']<=base['field_max_barrier_rise']+1e-6,
        'no_new_unreachable_field_cells':not (new_unreachable-old_unreachable),
    }
    report={'experimental_acceptance':all(checks.values()),'checks':checks,
            'nodal_cdf_distance':ks,'bed_max_change':bed_change,'exterior_max_change':exterior,
            'old_unreachable_field_cells':len(old_unreachable),'new_unreachable_field_cells':len(new_unreachable),
            'newly_unreachable_field_cells':len(new_unreachable-old_unreachable),
            'field_connectivity_scope':'8-neighbour nonascending reach to land cells adjacent to sea mask; not hydraulics',
            'baseline':base,'candidate':new}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'acceptance':report['experimental_acceptance'],'checks':checks},indent=2))


if __name__=='__main__':main()
