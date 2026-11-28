# Order statistics for every non-cyclic fpf group of order <= 66 (Wolf Types I-IV, list from classify66.py):
# builds each as a matrix group from a free representation, checks freeness, and checks that groups of the
# same order that are not known to be isomorphic have different order statistics.
import numpy as np, cmath
from collections import Counter
exec(open('groups46.py').read().split("groups={")[0])   # reuse close/order/typeI/dic/etc.
def qc(a,m):  # Q_{2^a} x C_m
    return close([diag(z(2**(a-1)),z(2**(a-1),-1)), Qj, z(m)*np.eye(2)])
def c3q16_kerQ8():  # C3 ⋊ Q16, B inverts A, R centralizes A (kernel <B^2,R> = Q8); 4-dim free rep
    w=z(3); A=np.kron(diag(w,np.conj(w)),np.eye(2))
    P=np.array([[0,1],[1,0]],complex); sB=diag(z(8),z(8,-1))
    return close([A, np.kron(P,sB), np.kron(np.eye(2),Qj)])
s2=1/np.sqrt(2)
Ostar=close([Qi,Qj,h, s2*np.array([[1+1j,0],[0,1-1j]])])   # binary octahedral: T* plus (1+i)/sqrt2
G={}
for (m,nn,r) in [(3,16,2),(3,20,2),(5,12,4),(7,8,6),(7,9,2),(13,4,12),(15,4,14),(5,8,2),(5,8,4),(3,8,2),(7,4,6),(9,4,8),(11,4,10)]:
    G[f"TypeI({m},{nn},{r})"]=typeI(m,nn,r)
for N in (3,5,6,7,8,10,11,12,13,14,15,16): G[f"Dic{N}"]=dic(N)
for (a,m) in [(3,1),(3,3),(3,5),(3,7),(4,3),(4,1),(5,1),(6,1)]: G[f"Q{2**a}xC{m}"]=qc(a,m)
G["C3:Q16(kerQ8)"]=c3q16_kerQ8(); G["O*"]=Ostar; G["SL(2,3)"]=close([Qi,Qj,h])
stats={}
for name,g in G.items():
    d=g[0].shape[0]
    free=all(np.min(abs(np.linalg.eigvals(x)-1))>1e-7 for x in g if not np.allclose(x,np.eye(d)))
    st=tuple(sorted(Counter(order(x) for x in g).items()))
    stats[name]=(len(g),st,free)
byN={}
for nme,(N,st,fr) in stats.items(): byN.setdefault(N,{}).setdefault(st,[]).append(nme); assert fr, nme
for N in sorted(byN):
    print(N, {", ".join(v): dict(k) for k,v in byN[N].items()})
