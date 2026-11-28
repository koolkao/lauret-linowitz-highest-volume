#!/bin/bash
# composite q: D ≡ 0,1 (mod k), k = phi(q)/2, for D up to a size cap (orbit count ~ C(D+k-1,k-1)/k <= ~4e6)
cd "$(dirname "$0")"; mkdir -p outg
run(){ local q=$1 D=$2 s e; s=$(date +%s); ./lenscolg $q $D > outg/q${q}_D${D}.txt; e=$(date +%s); echo "$(tail -1 outg/q${q}_D${D}.txt) time=$((e-s))s" >> sweepg.log; }
cap(){ python3 -c "
from math import comb,gcd
q=$1;k=sum(1 for u in range(1,q) if gcd(u,q)==1)//2
D=k
while comb(D+k+k-1,k-1)//k<4_000_000 and D<200: D+=k
print(k,D)"; }
for q in 15 16 20 21 22 24 26 27 28 30 32 33 34 35 36 38 40 42 44 45 46 48 50 54 60; do
  read k Dmax < <(cap $q)
  for ((D=k; D<=Dmax; D+=k)); do run $q $D; run $q $((D+1)); done
done
echo DONE >> sweepg.log
