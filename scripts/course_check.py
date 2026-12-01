"""Explicit geometric outlet and separate graph/field diagnostics, not hydraulics."""
import argparse
import json
import math
import statistics
from pathlib import Path
from validate_runs import read_run
from field_data import FieldData


def course_diagnostics(nodes, neighbours, course, radius, field=None):
    mouth=course[0]
    distance=lambda a,b:math.hypot(nodes[a]['x']-nodes[b]['x'],nodes[a]['y']-nodes[b]['y'])
    if nodes[mouth]['coast']:
        receiver=mouth
    else:
        candidates=[n for n in neighbours[mouth] if nodes[n]['coast'] and distance(mouth,n)<=3*radius]
        receiver=min(candidates,key=lambda n:(distance(mouth,n),n)) if candidates else None
    delivered=list(reversed(course))
    if receiver is not None and receiver!=mouth: delivered.append(receiver)
    legs=list(zip(delivered,delivered[1:]))
    gaps=sum(b not in neighbours[a] for a,b in legs)
    rises=[nodes[b]['height']-nodes[a]['height'] for a,b in legs]
    result={"receiver":receiver,"mouth_node":mouth,"direct":receiver==mouth,
            "extension_length":distance(mouth,receiver) if receiver is not None and receiver!=mouth else 0,
            "extension_limit":3*radius,"selection":"geometry only; shortest adjacent authorized boundary edge, tie by ID",
            "delivered_ids":delivered,"gaps":gaps,"graph_rises":sum(h>1e-9 for h in rises),
            "graph_max_rise":max([0,*rises]),"graph_flat_edges":sum(abs(h)<=1e-9 for h in rises),
            "graph_course_valid":receiver is not None and not gaps and not any(h>1e-9 for h in rises)}
    if field:
        sampled=[];missing=0
        for a,b in legs:
            count=max(1,math.ceil(distance(a,b)/(min(field.dx,field.dy)/2)))
            for k in range(count):
                t=k/count
                h=field.sample(nodes[a]['x']*(1-t)+nodes[b]['x']*t,nodes[a]['y']*(1-t)+nodes[b]['y']*t,require_land=True)
                sampled.append(h);missing+=h is None
        last=delivered[-1]
        h=field.sample(nodes[last]['x'],nodes[last]['y'],require_land=True)
        sampled.append(h);missing+=h is None
        differences=[b-a for a,b in zip(sampled,sampled[1:]) if a is not None and b is not None]
        running_min=None;barrier=0
        for value in sampled:
            if value is None: running_min=None;continue
            running_min=value if running_min is None else min(running_min,value)
            barrier=max(barrier,value-running_min)
        errors=[]
        for node in course:
            z=field.sample(nodes[node]['x'],nodes[node]['y'],require_land=True)
            if z is not None: errors.append(abs(z-nodes[node]['target_elevation']))
        result.update(field_missing_samples=missing,field_samples=len(sampled),
                      field_rises=sum(d>1e-6 for d in differences),field_max_rise=max([0,*differences]),
                      field_max_barrier_rise=barrier,
                      field_nonascending=receiver is not None and missing==0 and not any(d>1e-6 for d in differences),
                      field_bed_error_mean=statistics.mean(errors) if errors else None,
                      field_rise_tolerance=1e-6)
    return result


def inspect_course(path):
    info,nodes,_,neighbours,course=read_run(path)
    if len(course)<2: raise ValueError('a course needs at least two mapped nodes')
    field=FieldData(path) if (path/'field.json').exists() else None
    return course_diagnostics(nodes,neighbours,course,float(info['poisson_radius']),field)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path',type=Path)
    args=parser.parse_args()
    result=inspect_course(args.path)
    print(json.dumps(result,indent=2))
    # Diagnostic exit is about the graph contract; field results remain explicit.
    return 0 if result['graph_course_valid'] else 1


if __name__=='__main__': raise SystemExit(main())
