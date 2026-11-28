# Even-n coverage with bound B: need prime q < B (q >= 11) with staircase S(q,n) (Corollary A).
import sys
from sympy import primerange
def S(q,n):
    k=(q-1)//2; r=n%k
    return 1<=r<=k-2 and n>=k*(k-r-1)-(k-r)
B=int(sys.argv[1]); N=int(sys.argv[2])
Q=list(primerange(11,B))
unc=[n for n in range(4,N+1,2) if not any(S(q,n) for q in Q)]
print("B=",B,"primes",Q,"uncovered even n <=",N,":",len(unc),unc[:12])
