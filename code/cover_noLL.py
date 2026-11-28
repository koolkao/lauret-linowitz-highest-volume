# Coverage of the Lauret–Linowitz conjecture: for each n, is there a lens pair of order q < B(n)?
#  B(n) = 24 (n even; LL24 Lem 4.4 + Prop 4.3), B(n) = (2p+1) p^2 (n odd, p = least prime factor of n; parity lemma).
# Lens pairs used: (S) staircase (prime q >= 11): r = n mod k in [1,k-2], n >= k(k-r-1)-(k-r);
#                  (LL) LL24 Thm 1.7 condition (1.3) (needs q <= 23; valid for any n).
import sys, math
from sympy import isprime, primerange, factorint
def ll24_orig(n):
    return (n%4==1) or (n%5 in (1,2,3)) or (n%6 in (1,2,3,4)) or (n%8 in (2,3,4,5,6)) or (n%9 in (2,3,4,5,6,7)) or (n%11 in range(2,10))
def ll24(n): return False
def stair_ok(q,n):
    k=(q-1)//2; r=n%k
    return 1<=r<=k-2 and n>=k*(k-r-1)-(k-r)
def lpf(n):
    p=3
    while p*p<=n:
        if n%p==0: return p
        p+=2
    return n
PR=list(primerange(11,200000))
def covered(n):
    if n%2==0:
        if ll24(n): return 'LL'
        for q in PR:
            if q>=24: break
            if stair_ok(q,n): return f'S{q}'
        return None
    p=lpf(n); B=(2*p+1)*p*p
    if ll24(n): return 'LL'
    for q in PR:
        if q>=B: break
        if stair_ok(q,n): return f'S{q}'
    return None
N=int(sys.argv[1])
unc_even=[];unc_odd=[]
for n in range(3,N+1):
    c=covered(n)
    if c is None: (unc_even if n%2==0 else unc_odd).append(n)
print("uncovered even <=",N,":",len(unc_even),unc_even[:40])
print("uncovered odd <=",N,":",len(unc_odd),unc_odd[:40])
for n in [144,935,5039,6479,22319,23759,28799]: print(n,covered(n))
