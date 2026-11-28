# Independent high-precision check of the order-23 pair at n = 22 (n ≡ 0 mod 11) via Ikeda's F directly.
import mpmath as mp, random
mp.mp.dps=60
q=23
s1=[1,1,1,2,2,3,3,5,5,5,6,6,7,7,8,8,9,9,10,10,11,11]
s2=[1,1,1,2,3,3,4,5,5,5,6,6,6,7,7,8,8,9,9,10,10,11]
xi=mp.exp(2j*mp.pi/q)
def F(s,z): return sum(mp.fprod([1/((z-xi**(l*x))*(z-xi**(-l*x))) for x in s]) for l in range(q))
random.seed(7)
for _ in range(4):
    z=mp.mpc(random.uniform(-.9,.9),random.uniform(-.9,.9))
    a,b=F(s1,z),F(s2,z); print(mp.nstr(abs(a-b)/abs(a),5))
def isom(a,b):
    A=sorted(min(x%q,-x%q) for x in a)
    return any(sorted(min(t*x%q,-t*x%q) for x in b)==A for t in range(1,q))
print("isometric:",isom(s1,s2), " n =",len(s1))
