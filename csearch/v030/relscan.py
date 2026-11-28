# relscan: for primes q, divisors h of k with 2<=h<k, D0 ≡ 1 mod h, D0 >= h+1, run lensrel while #vectors <= CAP.
import sys, subprocess
from math import comb
CAP=float(sys.argv[3]) if len(sys.argv)>3 else 3e7
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for q in range(int(sys.argv[1]),int(sys.argv[2])+1):
    if not isprime(q) or q<11: continue
    k=(q-1)//2
    for h in range(2,k):
        if k%h: continue
        D0=h+1
        while comb(D0+k-1,k-1)/h <= CAP and D0<=255:
            out=subprocess.run(["./lensrel",str(q),str(h),str(D0)],capture_output=True,text=True).stdout
            lines=out.strip().split('\n'); print(lines[-1], flush=True)
            for l in lines[:-1][:6]: print(l, flush=True)
            D0+=h
