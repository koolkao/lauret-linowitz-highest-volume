# D-form search: multisets a (size D) on G=(Z/q)^*/±1; invariant per level e|q, e>=3:
#   T_e(a)(t) = sum_{u in (Z/e)^*} prod_{g} (t - 2cos(2pi u g/e))^{a_g}
# Collision T(a)=T(b) (b not a unit-translate of a) <=> lens pairs at every n = q0*R - D, R >= max(a,b).
import sys, math, numpy as np
from math import gcd
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lens import reps, setup
from lens2 import comps_array
import os
TOPONLY=os.environ.get("TOPONLY")=="1"
TP=np.array([1.37+0.41j, -0.83+0.9j, 0.21-1.3j, 1.9+0.05j])
def feats(q,T,C):
    cols=[]; groups=[]
    for e in ([q] if TOPONLY else range(3,q+1)):
        if q%e: continue
        us=[u for u in range(1,e) if gcd(u,e)==1]
        for t in TP:
            g=[]
            for u in us:
                g.append(len(cols)); cols.append([np.log(t-2*math.cos(2*math.pi*u*a/e)) for a in T])
            groups.append(g)
    L=np.array(cols).T
    out=[]
    for i in range(0,len(C),1_000_000):
        E=np.exp(C[i:i+1_000_000].astype(float)@L)
        out.append(np.stack([E[:,g].sum(axis=1) for g in groups],axis=1))
    return np.vstack(out)
def run(q,D):
    T,k,perms=setup(q)
    C=comps_array(D,k)
    F=feats(q,T,C)
    X=np.hstack([F.real,F.imag]); X=X/(np.abs(X).max(axis=0)+1e-300)
    order=np.lexsort(X.T[::-1]); Xs=X[order]
    d=np.abs(np.diff(Xs,axis=0)).max(axis=1)
    idx=np.nonzero(d<1e-10)[0]
    def orbit(v):
        s=set()
        for p in perms:
            w=[0]*k
            for i,c in enumerate(v): w[p[i]]+=c
            s.add(tuple(w))
        return s
    res=[]
    for i in idx:
        a=tuple(int(x) for x in C[order[i]]); b=tuple(int(x) for x in C[order[i+1]])
        if b not in orbit(a): res.append((a,b))
    gaps=d[d>=1e-10]
    return T,len(C),res,(gaps.min() if len(gaps) else float('nan'))
if __name__=="__main__":
    q=int(sys.argv[1])
    for D in [int(x) for x in sys.argv[2].split(',')]:
        T,N,res,g=run(q,D)
        k=len(T)
        mins=sorted(set(k*max(max(a),max(b))-D for a,b in res))
        print(f"q={q} k={k} D={D} D%k={D%k} n%k={(-D)%k} multisets={N} collisions={len(res)} min_n={mins[:5]} gap={g:.1e}",res[:1],flush=True)
