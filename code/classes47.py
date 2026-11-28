# Residue classes: for n >= 23^2 the staircase condition for primes 11 <= q <= 47 depends only on n mod
# M = lcm{k_q} = 637560; list the even residues where it fails for all these q (and the q <= 31 analogue).
from math import lcm
from sympy import primerange
for B in (32,48):
    ks=[(q-1)//2 for q in primerange(11,B)]; M=1
    for k in ks: M=lcm(M,k)
    bad=[r for r in range(0,M,2) if all((r%k) in (0,k-1) for k in ks)]
    print("q <",B,"k =",ks,"M =",M,"failing even residues:",bad)
