# Even n: lens pairs from staircase (primes 11..Q) plus the new q = 23 family (n ≡ 0 mod 11, n >= 22).
# Find the least Q such that every even n >= Q-threshold is covered, via residues mod M = lcm(k_q, 11).
from math import lcm
from sympy import primerange
def S(q,n):
    k=(q-1)//2; r=n%k
    return 1<=r<=k-2 and n>=k*(k-r-1)-(k-r)
def fam23(n): return n%11==0 and n>=22
for Q in (47,):
    ks=[(q-1)//2 for q in primerange(11,Q+1)]; M=11
    for k in ks: M=lcm(M,k)
    # residue test (valid for n >= max k^2)
    bad=[]
    for r in range(0,M,2):
        if r%11==0: continue
        if all((r%k) in (0,k-1) for k in ks): bad.append(r)
    print("primes <=",Q,"M =",M,"#failing even residues:",len(bad),bad[:6])
# direct check of small even n with primes <= 67 and the family
Qs=list(primerange(11,68))
unc=[n for n in range(4,200001,2) if not (fam23(n) or any(S(q,n) for q in Qs))]
print("even n <= 200000 uncovered with primes <= 67 + q23 family:",unc)
def need(n):
    for q in primerange(11,10**4):
        if S(q,n): return q
    return None
#print("max over even n in [4,2e5] (excluding family) of least staircase prime:", max((need(n),n) for n in range(4,200001,2) if not fam23(n)))

# Remaining classes after primes <= 47 + family: n ≡ 191520, 579600 (mod 637560); both are ≡ 0 mod 3 and ≡ 10 mod 11,
# so n ≡ 21 (mod 33) and S(67, n) holds once n >= 33^2.
for r in (191520,579600): assert r%3==0 and r%11==10 and r%33==21
print("remaining classes have n ≡ 21 mod 33: S(67,n) for n >= 1089")
