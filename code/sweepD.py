import sys, math
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lensD import run
from lens import reps
LIM=int(sys.argv[2])
for q in [int(x) for x in sys.argv[1].split(',')]:
    k=len(reps(q))
    for D in range(1,int(sys.argv[3]) if len(sys.argv)>3 else 26):
        if math.comb(D+k-1,k-1)>LIM: break
        T,N,res,g=run(q,D)
        mins=sorted(set(k*max(max(a),max(b))-D for a,b in res))
        print(f"q={q} k={k} D={D} D%k={D%k} n%k={(-D)%k} coll={len(res)} min_n={mins[:3]} gap={g:.1e} {res[:1]}",flush=True)
