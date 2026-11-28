# Faster: features for ALL compositions (vectorised), collisions -> check isometry.
import sys, math, numpy as np
from math import gcd
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lens import reps, setup, levelkeys
def comps_array(n,k):
    # iterative construction of all compositions as int8 array
    if k==1: return np.array([[n]],dtype=np.int16)
    out=[]
    for first in range(n+1):
        sub=comps_array(n-first,k-1)
        out.append(np.hstack([np.full((sub.shape[0],1),first,dtype=np.int16),sub]))
    return np.vstack(out)
def run(q,n,chunk=2_000_000):
    T,k,perms=setup(q)
    C=comps_array(n,k)
    feat=levelkeys(q,T)
    F=np.vstack([feat(C[i:i+chunk].astype(float)) for i in range(0,len(C),chunk)])
    # build real key vector
    X=np.hstack([F.real,F.imag]); scale=np.abs(X).max(axis=0)+1e-300; X=X/scale
    order=np.lexsort(X.T[::-1]); Xs=X[order]
    d=np.abs(np.diff(Xs,axis=0)).max(axis=1)
    idx=np.nonzero(d<1e-9)[0]
    P=np.array(perms)
    def orbit(v):
        s=set()
        for p in perms:
            w=[0]*k
            for i,c in enumerate(v): w[p[i]]+=c
            s.add(tuple(w))
        return s
    noniso=[]
    for i in idx:
        a=tuple(int(x) for x in C[order[i]]); b=tuple(int(x) for x in C[order[i+1]])
        if b not in orbit(a): noniso.append((a,b))
    mind=d.min() if len(d) else None
    # smallest gap among non-collisions (separation margin)
    gaps=d[d>=1e-9]
    return T,len(C),noniso,(gaps.min() if len(gaps) else None)
if __name__=="__main__":
    q=int(sys.argv[1])
    for n in [int(x) for x in sys.argv[2].split(',')]:
        T,N,ni,g=run(q,n)
        print(f"q={q} q0={len(T)} n={n} n%q0={n%len(T)} comps={N} noniso_pairs={len(ni)} mingap={g:.2e}",ni[:1],flush=True)
