# Enumerate Wolf Type I and Type II parameter tuples of order <= 66 (conditions as recalled in LL24 (4.3)-(4.6)).
from math import gcd
def ordmod(r,m):
    if m==1: return 1
    d=1; x=r%m
    while x!=1: x=x*r%m; d+=1
    return d
def primes(n): return [p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
def typeI(maxord):
    out=[]
    for m in range(1,maxord+1):
        for nn in range(1,maxord//m+1):
            for r in range(1,m+1) if m>1 else [1]:
                if gcd(nn*(r-1),m)!=1 or pow(r,nn,m)!=1%m: continue
                d=ordmod(r,m)
                if nn%d or any((nn//d)%p for p in primes(d)): continue
                out.append((m,nn,r,d))
    return out
T1=[t for t in typeI(66) if t[3]>=2]
print("Type I non-cyclic, order <= 66 (m,n,r,d,g):")
for m,nn,r,d in T1: print("  ",m*nn,(m,nn,r,d), "g =",gcd(d,nn//d))
assert all(gcd(d,nn//d) in (1,2,3,4,6) for m,nn,r,d in T1)
print("Type II, order <= 66 (m,n,r,s,t) -> structure:")
for m,nn,r,d in typeI(33):
    u=0; x=nn
    while x%2==0: x//=2; u+=1
    if u<2: continue
    nodd=x
    for s in range(1,m+1) if m>1 else [1]:
        if (s*s-1)%m: continue
        for t in range(1,nn+1):
            if (t+1)%(2**u) or (t*t-1)%nn: continue
            if (pow(r,t-1,m)-1)%m if m>1 else 0: continue
            N=2*m*nn
            # structure
            if m==1:
                st = "Q_{2^%d} x C_%d"%(u+1,nodd) if (t-1)%nodd==0 else "dicyclic Q_%d"%N
                if nodd>1 and (t-1)%nodd and (t+1)%nodd: st="OTHER"
            else:
                if nodd!=1: st="OTHER"
                elif r%m==1 and s%m==1: st="Q_%d x C_%d"%(2*nn,m)
                elif nn==4 or (r%m==1): st="dicyclic Q_%d"%N
                else: st="C_%d semidirect Q_%d, kernel Q_%d"%(m,2*nn,nn)
            print("  ",N,(m,nn,r,s,t),st)
