import sys, math
sys.path.insert(0,__file__.rsplit('/',1)[0])
from lensDtop import run
from lens import reps
q=int(sys.argv[1]); 
for D in [int(x) for x in sys.argv[2].split(',')]:
    T,N,res,g=run(q,D); k=len(T)
    irr=[(a,b) for a,b in res if min(a)==0 or min(b)==0]
    print(f"q={q} k={k} D={D} coll={len(res)} irreducible={len(irr)} gap={g:.1e}", irr[:3], flush=True)
