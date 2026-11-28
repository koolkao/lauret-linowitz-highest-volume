# Exact re-check of fingerprint collisions: deficit a on classes -> multiplicities N = R - a (R = max(a,a'));
# calls pub/code/exact.py (exact group-ring arithmetic, all levels) and its isometry test.
import sys, re, glob, subprocess, os
EX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code','exact.py')
from math import gcd
def classes(q): return [u for u in range(1,q//2+1) if gcd(u,q)==1]
def prim_classes(q):  # lenscol.c (prime q) uses log ordering
    g0=next(g for g in range(2,q) if all(pow(g,(q-1)//p,q)!=1 for p in range(2,q) if (q-1)%p==0 and all(p%r for r in range(2,p))))
    k=(q-1)//2; out=[]; x=1
    for i in range(k): out.append(x if x<=k else q-x); x=x*g0%q
    return out
seen=set()
for f in sys.argv[1:]:
    for line in open(f):
        m=re.match(r"COLL q=(\d+) D=(\d+)\s+a=\[([\d,]+)\]\s+a'=\[([\d,]+)\]",line)
        if not m: continue
        q,D=int(m[1]),int(m[2]); a=list(map(int,m[3].split(','))); b=list(map(int,m[4].split(',')))
        cl = prim_classes(q) if 'outg' not in f else classes(q)
        R=max(a+b); k=len(cl)
        s1=",".join(f"{c}^{R-x}" for c,x in zip(cl,a) if R-x>0); s2=",".join(f"{c}^{R-x}" for c,x in zip(cl,b) if R-x>0)
        out=subprocess.run(["python3",EX,str(q),"mult:"+s1,"mult:"+s2],capture_output=True,text=True).stdout.strip()
        print(f"q={q} k={k} D={D} R={R} n={k*R-D} n mod k={(k*R-D)%k}: {out}")
