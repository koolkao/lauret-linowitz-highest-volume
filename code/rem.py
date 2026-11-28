# min |T(a)(c_1)| over a with min a = 0 (prime q), vs typical scale
import sys, math, numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lens import setup
from lens2 import comps_array
q=int(sys.argv[1]); T,k,perms=setup(q)
c=np.array([2*math.cos(2*math.pi*a/q) for a in T])
P=np.array(perms)  # P[h][i] = class of T[h]*T[i]
for D in [int(x) for x in sys.argv[2].split(',')]:
    C=comps_array(D,k); C=C[C.min(axis=1)==0]
    # T(a)(c_1) = sum_h prod_i (c_0 - c_{h i})^{a_i}; class 0 = T[0]=1
    tot=np.zeros(len(C))
    for h in range(k):
        diff=c[0]-c[P[h]]  # length k
        with np.errstate(divide='ignore'):
            lg=np.where(diff==0,-np.inf,np.log(np.abs(diff)))
        sg=np.sign(diff)
        mag=np.exp(C@np.where(np.isinf(lg),0,lg))
        zero=(C[:, np.isinf(lg)].sum(axis=1)>0)
        sign=np.prod(np.where(C%2==1, sg[None,:], 1),axis=1)
        tot+=np.where(zero,0,mag*sign)
    scale=np.abs(tot).max()
    i=np.argmin(np.abs(tot))
    print(f"q={q} D={D} n_a={len(C)} min|r|={abs(tot[i]):.3e} scale={scale:.3e} argmin={tuple(C[i])}")
