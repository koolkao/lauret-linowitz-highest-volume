# Exact verification (v0.1.2: optional common clearing exponent R) of Ikeda isospectrality for lens spaces L(q;s), any q, via group-ring arithmetic.
# F_L(z) (without the common (1-z^2)/q factor) = sum_{l mod q} prod_j 1/((1-z w^{l s_j})(1-z w^{-l s_j})).
# We compare exactly: for each level e|q, e>=3, the polynomial
#    P_e(t) = sum_{u in (Z/e)^*} prod_j (t - w_e^{u s_j} - w_e^{-u s_j})^{R_e - (count)} ... (D-form)
# Simpler & fully general: compare Phi-cleared numerators of the full F_L in z exactly:
#    H(z) = sum_{l mod q} prod_j prod_{x in (Z/q)^* \ {±l s_j}} ... is heavy; instead use t-form per level with
#    common denominator Psi_e^n:  sum_u prod_{g in G_e} (t-c_{e,ug})^{n - N_e(g)}  (exact in Z[C_e][t]).
import sys
from math import gcd
def polymul(A,B,e):  # polys in t with coeffs in Z[C_e] (dict exponent->int)
    C=[{} for _ in range(len(A)+len(B)-1)]
    for i,a in enumerate(A):
        if not a: continue
        for j,b in enumerate(B):
            if not b: continue
            c=C[i+j]
            for x,u in a.items():
                for y,v in b.items():
                    z=(x+y)%e; c[z]=c.get(z,0)+u*v
    return C
def phi(n):
    return sum(1 for u in range(1,n+1) if gcd(u,n)==1)
def trace_e(alpha,e):
    # sum_{u in (Z/e)^*} sum_j alpha_j zeta_e^{u j}: exact integer via Ramanujan sums c_e(j)
    def c(j):
        # Ramanujan sum = sum_{d | gcd(j,e)} mu(e/d) d
        g=gcd(j,e); s=0
        for d in range(1,g+1):
            if g%d==0: s+=mobius(e//d)*d
        return s
    return sum(v*c(j) for j,v in alpha.items())
def mobius(n):
    r=1; p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    if n>1: r=-r
    return r
def level_poly(q,s,e,R=None):
    # Clearing exponent at level e: R_e = R*phi(q)/phi(e) (R = common bound >= max top-level multiplicity;
    # default R = n, the original choice).  Both spaces must use the same R.
    # counts of s mod e up to ±
    cls={}
    for x in s:
        y=x%e; y=min(y,e-y); cls[y]=cls.get(y,0)+1
    G=[g for g in range(1,e) if gcd(g,e)==1 and g<=e-g]
    n=len(s)
    if R is None: R=n
    Re=R*phi(q)//phi(e)
    assert all(v<=Re for v in cls.values()), "R too small"
    P=[{0:1}]
    for g in G:
        ex=Re-cls.get(g,0)
        lin=[{g%e:-1,(-g)%e:-1} if (g%e)!=((-g)%e) else {g%e:-2},{0:1}]  # t - w^g - w^-g
        for _ in range(ex): P=polymul(P,lin,e)
    # trace over (Z/e)^* (sum over u of sigma_u)
    return [trace_e(c,e) for c in P]
def spectra_equal(q,s1,s2,R=None):
    assert len(s1)==len(s2)
    for e in range(3,q+1):
        if q%e: continue
        if level_poly(q,s1,e,R)!=level_poly(q,s2,e,R): return False,e
    return True,None
def isometric(q,s1,s2):
    A=sorted(min(x%q,(-x)%q) for x in s1)
    for t in range(1,q):
        if gcd(t,q)!=1: continue
        B=sorted(min((t*x)%q,(-t*x)%q) for x in s2)
        if A==B: return True
    return False
if __name__=="__main__":
    # usage: exact.py q s1 s2 [R]   (s as comma lists, or "mult:g^N_g,..." e.g. mult:1^65,2^67)
    def parse(a):
        if a.startswith('mult:'):
            out=[]
            for tok in a[5:].split(','):
                g,N=tok.split('^'); out+= [int(g)]*int(N)
            return out
        return [int(x) for x in a.split(',')]
    q=int(sys.argv[1]); s1=parse(sys.argv[2]); s2=parse(sys.argv[3])
    R=int(sys.argv[4]) if len(sys.argv)>4 else None
    print("isospectral:",spectra_equal(q,s1,s2,R),"isometric:",isometric(q,s1,s2), "n=",len(s1), "R=",R)
