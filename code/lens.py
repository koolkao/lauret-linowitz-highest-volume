# Search isospectral non-isometric lens spaces L(q;s), dim 2n-1, via Ikeda level sums.
# F_L equal  <=>  for each e|q, e>=3: sum_{u in (Z/e)^*} prod_j 1/(t - 2cos(2 pi u s_j/e)) equal (t = z+1/z).
import sys, itertools, math, numpy as np
from math import gcd
def reps(q):
    T=[]; seen=set()
    for a in range(1,q):
        if gcd(a,q)==1 and a not in seen:
            T.append(a); seen.add(a); seen.add(q-a)
    return T
def compositions(n,k):
    # all count vectors of length k summing to n
    for c in itertools.combinations(range(n+k-1),k-1):
        prev=-1; v=[]
        for x in c: v.append(x-prev-1); prev=x
        v.append(n+k-1-prev-1); yield v
def setup(q):
    T=reps(q); k=len(T); idx={}
    for i,a in enumerate(T): idx[a]=i; idx[q-a]=i
    perms=[[idx[(u*a)%q] for a in T] for u in T]   # class of u*T[i]
    return T,k,perms
def canon(v,perms):
    best=None
    for p in perms:
        w=[0]*len(v)
        for i,c in enumerate(v): w[p[i]]+=c
        w=tuple(w)
        if best is None or w<best: best=w
    return best
TPTS=np.array([2.37+0.71j, -1.13+1.9j, 0.41-2.6j])
def logmat(q,T):
    cols=[]
    for e in range(3,q+1):
        if q%e: continue
        for u in range(1,e):
            if gcd(u,e)!=1: continue
            for t in TPTS:
                cols.append([np.log(t-2*math.cos(2*math.pi*u*a/e)) for a in T])
    return np.array(cols).T  # k x M
def levelkeys(q,T):
    # returns function mapping count matrix -> feature vector (sum over u per level per t)
    groups=[]; cols=[]
    for e in range(3,q+1):
        if q%e: continue
        us=[u for u in range(1,e) if gcd(u,e)==1]
        for ti,t in enumerate(TPTS):
            g=[]
            for u in us:
                g.append(len(cols)); cols.append([np.log(t-2*math.cos(2*math.pi*u*a/e)) for a in T])
            groups.append(g)
    L=np.array(cols).T
    def feat(C):
        E=np.exp(-(C@L))
        return np.stack([E[:,g].sum(axis=1) for g in groups],axis=1)
    return feat
def search(q,n,verbose=False):
    T,k,perms=setup(q)
    reps_=sorted({canon(v,perms) for v in compositions(n,k)})
    C=np.array(reps_,dtype=float)
    F=levelkeys(q,T)(C)
    # normalise and sort by first feature, look for near-equal rows
    order=np.lexsort((F[:,0].imag,F[:,0].real))
    Fs=F[order]; pairs=[]
    scale=np.abs(Fs).max(axis=0)+1e-300
    for i in range(len(Fs)):
        j=i+1
        while j<len(Fs) and abs(Fs[j,0].real-Fs[i,0].real)<1e-9*scale[0]:
            if np.all(np.abs(Fs[j]-Fs[i])<=1e-9*np.maximum(np.abs(Fs[i]),1e-12*scale)):
                pairs.append((reps_[order[i]],reps_[order[j]]))
            j+=1
    return T,len(reps_),pairs
if __name__=="__main__":
    q=int(sys.argv[1]); ns=[int(x) for x in sys.argv[2].split(',')]
    for n in ns:
        T,N,pairs=search(q,n)
        print(f"q={q} q0={len(T)} n={n} classes={N} pairs={len(pairs)}", (pairs[0] if pairs else ""), flush=True)
