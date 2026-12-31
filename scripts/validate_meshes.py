#!/usr/bin/env python3
# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 GaWDsSHoW
"""Screen default STL geometry. This is not a structural or fit certification."""
import argparse, math, struct
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def triangles(path):
    b=path.read_bytes()
    if len(b)>=84 and 84+50*struct.unpack_from("<I",b,80)[0]==len(b):
        for i in range(84,len(b),50):
            vals=struct.unpack_from("<12fH",b,i)
            yield tuple(tuple(vals[j:j+3]) for j in (3,6,9))
        return
    v=[tuple(map(float,l.split()[1:])) for l in b.decode("ascii").splitlines() if l.lstrip().startswith("vertex ")]
    if not v or len(v)%3: raise ValueError(f"Invalid STL: {path}")
    yield from (tuple(v[i:i+3]) for i in range(0,len(v),3))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def check(path):
    edges=Counter(); oriented=Counter(); adj=defaultdict(set); vol=0.; deg=0; n=0
    lo=[math.inf]*3;hi=[-math.inf]*3
    for a,b,c in triangles(path):
        n+=1
        if not all(math.isfinite(v) for p in (a,b,c) for v in p):raise ValueError("non-finite vertex")
        for p in (a,b,c):
            for i,x in enumerate(p):lo[i]=min(lo[i],x);hi[i]=max(hi[i],x)
        d=cross(sub(b,a),sub(c,a))
        deg+=dot(d,d)<1e-18
        vol+=dot(a,cross(b,c))/6
        q=[tuple(round(x,5) for x in p) for p in (a,b,c)]
        for u,v in zip(q,q[1:]+q[:1]):
            edges[tuple(sorted((u,v)))]+=1;oriented[(u,v)]+=1
            adj[u].add(v);adj[v].add(u)
    unseen=set(adj);shells=0
    while unseen:
        shells+=1;todo=[unseen.pop()]
        while todo:
            for v in adj[todo.pop()]:
                if v in unseen:unseen.remove(v);todo.append(v)
    bad=sum(c!=2 for c in edges.values())
    winding=sum(oriented[(u,v)]!=oriented[(v,u)] for u,v in edges)
    dims=[b-a for a,b in zip(lo,hi)]
    bed=all(d<=m+.01 for d,m in zip(dims,(255,155,170))) and all(abs(x)<=24 for x in lo)
    ok=n>0 and shells==1 and bad==0 and winding==0 and deg==0 and vol>0 and bed
    return ok,f"{'PASS' if ok else 'FAIL'} | {' × '.join(f'{x:.2f}' for x in dims)} mm | {n} triangles | {shells} shell | {bad} invalid edges | {winding} winding mismatches | {deg} degenerate | {vol/1000:.2f} cm³ solid"
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--input",type=Path,default=ROOT/"stl");args=ap.parse_args()
    paths=sorted(args.input.rglob("*.stl"))
    if not paths:raise SystemExit("No STL files found")
    failed=0
    for p in paths:
        ok,status=check(p);print(f"{p.relative_to(args.input)} | {status}");failed+=not ok
    print(f"{len(paths)-failed}/{len(paths)} mesh files passed.")
    raise SystemExit(bool(failed))
if __name__=="__main__":main()
