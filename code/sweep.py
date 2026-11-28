import sys, math
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lens2 import run
from lens import reps
LIM=int(sys.argv[3]) if len(sys.argv)>3 else 3_000_000
for q in [int(x) for x in sys.argv[1].split(',')]:
    k=len(reps(q))
    for n in range(2,int(sys.argv[2])+1):
        if math.comb(n+k-1,k-1)>LIM: break
        T,N,ni,g=run(q,n)
        print(f"q={q} q0={k} n={n} r={n%k} pairs={'Y' if ni else '-'} gap={g:.1e} {ni[:1]}",flush=True)
