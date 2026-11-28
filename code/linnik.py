# (L_p): exists prime q ≡ 1 (mod 4p) with q < (2p+1)p^2.  Also M(Y) = lcm{(q-1)/2 : q prime ≡ 1 mod 4, 11<=q<Y}.
import sys, math
from sympy import isprime, primerange
P0=int(sys.argv[1])
worst=(0,0)
for p in primerange(3,P0):
    t=1
    while not isprime(4*p*t+1): t+=1
    q=4*p*t+1
    assert q < (2*p+1)*p*p, p
    if t>worst[0]: worst=(t,p)
print("L_p verified for all primes 3<=p<",P0,"; max t =",worst)
M=1
for q in primerange(11,1202):
    if q%4==1: M=math.lcm(M,(q-1)//2)
print("log10 M(1201) =",len(str(M))-1, " 360360 | M:", M%360360==0)
