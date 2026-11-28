#!/bin/bash
# D ≡ 0,1 (mod k) sweep: rigidity evidence for LL24 Q4.10 (D≡1 <-> n≡-1) and its n≡0 companion (D≡0).
cd "$(dirname "$0")"
run(){ q=$1; D=$2; s=$(date +%s); ./lenscol $q $D > out/q${q}_D${D}.txt; e=$(date +%s); echo "$(tail -1 out/q${q}_D${D}.txt) time=$((e-s))s" >> sweep.log; }
mkdir -p out
for D in $(seq 5 5 150); do run 11 $D; run 11 $((D+1)); done
for D in $(seq 6 6 60); do run 13 $D; run 13 $((D+1)); done
for D in 8 9 16 17 24 25 32 33; do run 17 $D; done
for D in 9 10 18 19 27 28; do run 19 $D; done
for D in 11 12 22 23; do run 23 $D; done
for D in 14 15; do run 29 $D; done
for D in 15 16; do run 31 $D; done
echo DONE >> sweep.log
