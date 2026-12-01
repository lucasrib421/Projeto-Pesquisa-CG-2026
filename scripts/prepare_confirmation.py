"""Freeze a second course and matching P guide before running its methods."""
import csv
import hashlib
import json
import math
import struct
import zlib
from pathlib import Path
from field_data import FieldData
from qa_integration import ROOT


def png_gray(path,rows):
    def chunk(kind,data): return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    height=len(rows);width=len(rows[0])
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',width,height,8,0,0,0,0))+
                     chunk(b'IDAT',zlib.compress(b''.join(b'\0'+row for row in rows),9))+chunk(b'IEND',b''))


def main():
    destination=ROOT/'experiments/confirm'
    if destination.exists(): raise RuntimeError('confirmation inputs already frozen; do not retune after results')
    lines=[line for line in (ROOT/'experiments/river-fig11-perfil-baixo.csv').read_text().splitlines() if line and not line.startswith('#')]
    points=[tuple(map(float,row)) for row in list(csv.reader(lines))[1:]]
    lengths=[0.]
    for a,b in zip(points,points[1:]): lengths.append(lengths[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    domain=FieldData(ROOT/'artifacts/execucao-2026-11-21/datasets/original/baixo/baseline/seed-239')
    def land(x,y):
        i=round((x-domain.x0)/domain.dx);j=round((y-domain.y0)/domain.dy)
        return 0<=i<domain.nx and 0<=j<domain.ny and domain.land[j*domain.nx+i]
    candidates=[]
    for sign in (1,-1):
        curve=[(x+sign*40*math.sin(math.pi*s/lengths[-1]),y,h) for (x,y,h),s in zip(points,lengths)]
        invalid=sum(not land(x,y) for x,y,_ in curve[1:-1])
        candidates.append((invalid,-sign,curve))
    invalid,negative_sign,curve=min(candidates,key=lambda item:(item[0],item[1]))
    if invalid: raise RuntimeError(f'Cannot freeze second trace: {invalid} internal points outside mask')
    destination.mkdir(parents=True)
    with (destination/'perfil-baixo.csv').open('w',newline='') as file:
        writer=csv.writer(file,lineterminator='\n');writer.writerow(['x','y','elevation'])
        writer.writerows((f'{x:.7f}',f'{y:.7f}',f'{h:.7f}') for x,y,h in curve)
    # P^4 has effective FWHM 50m before the generator's minimum-weight clamp.
    sigma=2*50/(2*math.sqrt(2*math.log(2)))
    segments=[]
    for a,b in zip(curve,curve[1:]):
        vx,vy=b[0]-a[0],b[1]-a[1];segments.append((a[0],a[1],vx,vy,vx*vx+vy*vy))
    rows=[];size=512
    for j in range(size):
        row=bytearray();y=500-j*1000/(size-1)
        for i in range(size):
            x=-500+i*1000/(size-1);best=float('inf')
            for ax,ay,vx,vy,length2 in segments:
                t=max(0,min(1,((x-ax)*vx+(y-ay)*vy)/length2))
                best=min(best,(x-ax-t*vx)**2+(y-ay-t*vy)**2)
            row.append(round(255*math.exp(-best/(2*sigma*sigma))))
        rows.append(bytes(row))
    png_gray(destination/'proba.png',rows)
    manifest={'status':'frozen before generation','case':'same mask, new x-displaced polyline, original low target profile',
              'displacement':40,'sign':-negative_sign,'selection':'mask geometry only; choose sign with all interior CSV points on land, tie positive',
              'endpoint_positions_preserved':True,'guide_effective_fwhm_after_power4_m':50,'resolution':[512,512],
              'seeds':[239,240,241,242,243],'modes':['baseline','control','channel-d1','channel-d2'],
              'bank_adapter':'disabled; E4 pilot failed acceptance',
              'sha256':{name:hashlib.sha256((destination/name).read_bytes()).hexdigest() for name in ['perfil-baixo.csv','proba.png']}}
    (destination/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))


if __name__=='__main__':main()
