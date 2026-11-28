# Independent numeric check of the order-275 pair: H_5(11,25,3), pi_{k,l} induced from <A,B^5>.
# F(rho)(z) = sum_g 1/det(1 - z rho(g)) for rho = N*(pi + conj pi); compare l=1 vs l=2 (k=1) at random z,
# and check freeness. Non-isometry is the Aut argument (Aut fixes l up to the k-orbit/conjugation pairing).
import numpy as np, cmath, itertools, random
m,nn,r,d=11,25,3,5
def rep(k,l):
    z11=cmath.exp(2j*cmath.pi/11); z5=cmath.exp(2j*cmath.pi/5)
    rinv=pow(r,-1,m)
    A=np.diag([z11**(k*pow(rinv,i,m)) for i in range(d)])
    B=np.zeros((d,d),complex)
    for i in range(d-1): B[i+1,i]=1
    B[0,d-1]=z5**l
    return A,B
def elems(A,B):
    out=[]; Ap=[np.linalg.matrix_power(A,a) for a in range(m)]; Bp=[np.linalg.matrix_power(B,b) for b in range(nn)]
    for a in range(m):
        for b in range(nn): out.append(Ap[a]@Bp[b])
    return out
def F(k,l,N,z):
    A,B=rep(k,l); E=elems(A,B); s=0
    for g in E:
        ev=np.linalg.eigvals(g); s+= 1/np.prod([(1-z*x)*(1-z*np.conj(x)) for x in ev])**N
    return s
# relation and freeness checks
A,B=rep(1,1)
assert np.allclose(B@A@np.linalg.inv(B), np.linalg.matrix_power(A,r))
E=elems(A,B); bad=sum(1 for g in E[1:] if np.min(abs(np.linalg.eigvals(g)-1))<1e-9)
print("free (no eigenvalue 1 off identity):", bad==0)
random.seed(1)
for N in (1,2,3):
    for _ in range(2):
        z=complex(random.uniform(-.5,.5),random.uniform(-.5,.5))
        print("N=",N,"z=",z, abs(F(1,1,N,z)-F(1,2,N,z)), "  (vs l=1,k=1 vs l=4:",abs(F(1,1,N,z)-F(1,4,N,z)),")")
# order statistics of the group
from collections import Counter
def order(g):
    M=np.eye(d); 
    for o in range(1,276):
        M=M@g
        if np.allclose(M,np.eye(d)): return o
print(Counter(order(g) for g in E))
# Non-isometry: no automorphism psi_{s,t,u} (A->A^s, B->B^t A^u, gcd(s,11)=1, gcd(t,25)=1, t≡1 mod 5) maps
# the real rep R_{1,1} = pi_{1,1}+conj to R_{1,2}; sanity: R_{1,1} ~ R_{1,4} o psi for some psi.
def realchar(k,l):
    A,B=rep(k,l); Ap=[np.linalg.matrix_power(A,a) for a in range(m)]
    return A,B
def chartab(k,l):
    A,B=rep(k,l); return {(a,b): 2*np.real(np.trace(np.linalg.matrix_power(A,a)@np.linalg.matrix_power(B,b))) for a in range(m) for b in range(nn)}
def char_psi(k,l,s,t,u):
    A,B=rep(k,l); As=np.linalg.matrix_power(A,s); Bt=np.linalg.matrix_power(B,t)@np.linalg.matrix_power(A,u)
    return {(a,b): 2*np.real(np.trace(np.linalg.matrix_power(As,a)@np.linalg.matrix_power(Bt,b))) for a in range(m) for b in range(nn)}
def same(c1,c2): return all(abs(c1[x]-c2[x])<1e-6 for x in c1)
for target in (2,4):
    ct=chartab(1,target); hit=None
    for s in range(1,11):
        for t in range(1,25):
            if t%5!=1: continue
            for u in range(0,11):
                if same(char_psi(1,1,s,t,u),ct): hit=(s,t,u); break
            if hit: break
        if hit: break
    print("R_{1,1} o psi ~ R_{1,%d} for some automorphism psi:"%target, hit)
