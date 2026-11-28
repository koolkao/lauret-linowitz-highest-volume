# all degrees D0 >= 2, h = 3 relative collisions (incl. rotation pairs), cap on vectors
import subprocess,sys
from math import comb
CAP=float(sys.argv[1])
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for q in range(13,400):
    if not isprime(q): continue
    k=(q-1)//2
    if k%3 or k==3: continue
    D0=2
    while comb(D0+k-1,k-1)/3<=CAP and D0<=200:
        out=subprocess.run(["./lensrel",str(q),"3",str(D0)],capture_output=True,text=True).stdout.strip().split('\n')
        print(out[-1],flush=True)
        for l in out[:-1][:4]: print(l,flush=True)
        D0+=1
