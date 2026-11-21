"""Reproduce sequentially in a fresh run root; does not start services implicitly."""
import argparse
from datetime import datetime,timezone
from pathlib import Path
import shlex
import subprocess
from qa_integration import ROOT


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path('artifacts')/('repro-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')))
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args();out=args.out.resolve()
    if ROOT/'artifacts' not in out.parents: parser.error('use artifacts directory')
    if not args.dry_run and out.exists() and any(out.iterdir()): parser.error('use fresh directory')
    commands=[['mise','run','setup'],['mise','run','test'],['mise','run','qa-integration','--out',str(out/'e0/qa')]]
    if not args.quick:
        commands += [
            ['mise','run','field-test',str(out/'e1/ramp')],
            ['mise','run','qa-contract','--out',str(out/'e2/qa')],
            ['mise','run','field-study','--out',str(out/'e3'),'--generate'],
            ['mise','run','field-study','--out',str(out/'e4'),'--modes','channel-d2-w30','channel-d2-w60','--profiles','baixo','--seeds','239','--generate','--allow-rejected'],
            ['mise','run','qa-banks',str(out/'datasets/original/baixo/channel-d2/seed-239'),str(out/'datasets/original/baixo/channel-d2-w30/seed-239'),'--out',str(out/'e4/acceptance.json')],
            ['mise','run','field-study','--out',str(out/'e5'),'--case','confirm','--profiles','baixo','--generate'],
            ['mise','run','report','--run-root',str(out)],
        ]
    for command in commands:
        print(shlex.join(command),flush=True)
        if not args.dry_run: subprocess.run(command,cwd=ROOT,check=True)


if __name__=='__main__':main()
