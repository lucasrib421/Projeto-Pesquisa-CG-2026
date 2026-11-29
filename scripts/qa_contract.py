"""Real CLI input-contract checks, sequential and isolated."""
import argparse
import json
from pathlib import Path
from qa_integration import command,ROOT
from course_check import inspect_course
from validate_runs import read_info


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out.resolve()
    if ROOT/'artifacts' not in out.parents or (out.exists() and any(out.iterdir())): parser.error('use empty artifacts directory')
    out.mkdir(parents=True,exist_ok=True)
    original=(ROOT/'experiments/river-fig11-perfil-baixo.csv').read_text()
    lines=original.splitlines()
    rows=[line for line in lines if line and not line.startswith('#') and line!='x,y,elevation']
    cols=rows[0].split(',');cols[2]='0.05';rows[0]=','.join(cols)
    repair='x,y,elevation\n'+'\n'.join(rows)+'\n'
    cases=[('valid',original,[],True),('malformed','x,y,elevation\ninvalid,0,0\n',[],False),
           ('nan','x,y,elevation\nnan,0,0\n0,0,0.1\n',[],False),
           ('range','x,y,elevation\n0,0,2\n1,1,3\n',[],False),
           ('nonmonotonic',repair,[],False),('repair',repair,['--repair-profile'],True),
           ('bad-delay',original,['--spread-delay','nan'],False)]
    records=[]
    for label,text,extra,success in cases:
        csv=out/f'{label}.csv';csv.write_text(text)
        destination=out/label
        records.append(command(['bash','scripts/launch.sh','experiment','channel',str(csv),str(destination),
                                '--seed','239',*extra],out/f'{label}.log',success))
    info=read_info(out/'repair/run_info.txt')
    assert info['profile_policy']=='explicit-repair' and int(info['river_points_raised_D2'])>0
    report={'status':'passed','cases':records,'valid_course':inspect_course(out/'valid')}
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Input contract QA passed')


if __name__=='__main__': main()
