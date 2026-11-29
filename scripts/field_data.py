"""Lossless field reader. Grid order: j-major/i-fast; PNG row = ny-1-j."""
import argparse
import array
import hashlib
import json
import math
import sys
from pathlib import Path


class FieldData:
    def __init__(self, path):
        self.path = Path(path)
        self.meta = json.loads((self.path/"field.json").read_text())
        self.nx, self.ny = self.meta["nx"], self.meta["ny"]
        if self.meta["dtype"] != "float64-le" or min(self.nx,self.ny)<2:
            raise ValueError("unsupported field format")
        raw = (self.path/"field.bin").read_bytes()
        if len(raw) != self.nx*self.ny*8 or hashlib.sha256(raw).hexdigest()!=self.meta["sha256"]:
            raise ValueError("field length/hash mismatch")
        self.values = array.array("d")
        self.values.frombytes(raw)
        if sys.byteorder != "little": self.values.byteswap()
        if not all(math.isfinite(value) for value in self.values): raise ValueError("nonfinite field")
        self.x0,self.y0,self.x1,self.y1 = self.meta["box"]
        if not self.x1>self.x0 or not self.y1>self.y0: raise ValueError("invalid field box")
        self.dx=(self.x1-self.x0)/(self.nx-1)
        self.dy=(self.y1-self.y0)/(self.ny-1)
        self.land = None
        if self.meta.get("land_mask"):
            self.land = (self.path/self.meta["land_mask"]).read_bytes()
            if len(self.land)!=self.nx*self.ny or hashlib.sha256(self.land).hexdigest()!=self.meta["land_mask_sha256"]:
                raise ValueError("domain length/hash mismatch")

    def normalize(self, value):
        lo,hi=self.meta["display_isoline_range"]
        a,b=self.meta["source_isoline_range"]
        if hi==lo: raise ValueError("degenerate display scale")
        return a+(value-lo)*(b-a)/(hi-lo)

    def point(self, i, j):
        return self.x0+i*self.dx,self.y0+j*self.dy

    def sample(self,x,y,normalized=True,require_land=False):
        u,v=(x-self.x0)/self.dx,(y-self.y0)/self.dy
        if not -1e-9<=u<=self.nx-1+1e-9 or not -1e-9<=v<=self.ny-1+1e-9: return None
        u,v=max(0,min(self.nx-1,u)),max(0,min(self.ny-1,v))
        if require_land and self.land and not self.land[round(v)*self.nx+round(u)]: return None
        i,j=min(self.nx-2,int(u)),min(self.ny-2,int(v))
        tx,ty=u-i,v-j
        z=lambda a,b:self.values[b*self.nx+a]
        h=(1-ty)*((1-tx)*z(i,j)+tx*z(i+1,j))+ty*((1-tx)*z(i,j+1)+tx*z(i+1,j+1))
        return self.normalize(h) if normalized else h


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path",type=Path)
    args=parser.parse_args()
    field=FieldData(args.path)
    print(json.dumps({"samples":len(field.values),"shape":[field.nx,field.ny],"box":field.meta["box"],
                      "min":min(field.values),"max":max(field.values),"hash_valid":True,
                      "land_samples":sum(field.land) if field.land else None},indent=2))


if __name__=="__main__": main()
