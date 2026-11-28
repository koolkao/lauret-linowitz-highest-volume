# Independent check: the non-cyclic fixed-point-free groups of orders 24..46 (Theorem D list), built as complex
# matrix groups from faithful free representations; prints order statistics, checks freeness, and checks that
# groups of equal order have different order statistics (so no cross-group isospectral pair, by S_e(0) = #order e).
import numpy as np, cmath
from collections import Counter
def close(gens):
    d=gens[0].shape[0]; I=np.eye(d,dtype=complex); key=lambda M: tuple(np.round(M,6).flatten().tolist())
    S={key(I):I}; frontier=[I]
    while frontier:
        nf=[]
        for X in frontier:
            for g in gens:
                Y=X@g; k=key(Y)
                if k not in S: S[k]=Y; nf.append(Y)
        frontier=nf
    return list(S.values())
def order(M):
    d=M.shape[0]; P=np.eye(d,dtype=complex)
    for o in range(1,1000):
        P=P@M
        if np.allclose(P,np.eye(d)): return o
def z(n,k=1): return cmath.exp(2j*cmath.pi*k/n)
def diag(*a): return np.diag(np.array(a,dtype=complex))
Qi=diag(1j,-1j); Qj=np.array([[0,1],[-1,0]],complex)
def dic(m):  # Q_{4m}: a -> diag(z,z^-1) (z primitive 2m-th), b -> [[0,1],[-1,0]]
    return close([diag(z(2*m),z(2*m,-1)), Qj])
def typeI(mm,nn,r,k=1,l=1):  # H_d(m,n,r) via induced rep from <A,B^d>
    d=1; x=r%mm
    while x!=1: x=x*r%mm; d+=1
    rinv=pow(r,-1,mm)
    A=diag(*[z(mm,k*pow(rinv,i,mm)) for i in range(d)])
    B=np.zeros((d,d),complex)
    for i in range(d-1): B[i+1,i]=1
    B[0,d-1]=z(nn//d,l)
    return close([A,B])
def kron_gen(G1gens,c):  # Q8 x C_m as sigma (x) chi
    return close([np.kron(g,np.eye(1)) for g in G1gens]+[c*np.eye(2,dtype=complex)])
h=(1/2)*np.array([[1+1j,1+1j],[-1+1j,1-1j]])  # (1+i+j+k)/2 in SU(2) (order 6), with Qi,Qj generates SL(2,3)
groups={
 'SL(2,3)': close([Qi,Qj,h]),
 'C3xQ8': close([Qi,Qj,z(3)*np.eye(2)]),
 'Dic6': dic(6), 'C3:C8': typeI(3,8,2),
 'Dic7': dic(7), 'Q32': dic(8), 'Dic9': dic(9),
 'Dic10': dic(10), 'C5xQ8': close([Qi,Qj,z(5)*np.eye(2)]), 'C5:C8(d=2)': typeI(5,8,4), 'C5:C8(d=4)': typeI(5,8,2),
 'Dic11': dic(11),
}
stats={}
for name,G in groups.items():
    free=all(np.min(abs(np.linalg.eigvals(g)-1))>1e-7 for g in G if not np.allclose(g,np.eye(g.shape[0])))
    st=tuple(sorted(Counter(order(g) for g in G).items()))
    stats[name]=(len(G),st)
    print(f"{name:12s} |G|={len(G):3d} free={free} orders={dict(st)}")
byord={}
for nme,(N,st) in stats.items(): byord.setdefault(N,[]).append((nme,st))
for N,L in sorted(byord.items()):
    sts=[s for _,s in L]; print(N, [x for x,_ in L], "distinct order statistics:", len(set(sts))==len(sts))
