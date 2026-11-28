# Independent check: order-50 lens pair at n = 19 ≡ -1 (mod phi(50)/2 = 10) -- LL24 Question 4.10.
import mpmath as mp, random
from math import gcd
mp.mp.dps=60
import sys
q=int(sys.argv[1]) if len(sys.argv)>1 else 50
cl=[u for u in range(1,26) if gcd(u,50)==1]
a=[0,1,2,0,2,2,2,1,0,1]; b=[0,1,1,1,1,2,3,1,0,1]; R=3
s1=sum([[c]*(R-x) for c,x in zip(cl,a)],[]); s2=sum([[c]*(R-x) for c,x in zip(cl,b)],[])
print("s1 =",s1); print("s2 =",s2); print("n =",len(s1),len(s2))
assert all(gcd(x,q)==1 for x in s1+s2)
xi=mp.exp(2j*mp.pi/q)
def F(s,z): return sum(mp.fprod([1/((z-xi**(l*x))*(z-xi**(-l*x))) for x in s]) for l in range(q))
random.seed(11)
for _ in range(4):
    z=mp.mpc(random.uniform(-.9,.9),random.uniform(-.9,.9)); A,B=F(s1,z),F(s2,z)
    print("rel diff", mp.nstr(abs(A-B)/abs(A),5))
def isom(x,y):
    X=sorted(min(t%q,-t%q) for t in x)
    return [t for t in range(1,q) if gcd(t,q)==1 and sorted(min(t*u%q,-t*u%q) for u in y)==X]
print("units t with t*s2 = ±s1 (isometry):", isom(s1,s2))
