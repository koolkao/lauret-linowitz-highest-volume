#!/bin/zsh
# v0.3.0 sweep (run as in sweep1.log): D ≡ 1 (mod k) for prime q (Question 4.10), collisions + zero test, 8 threads. q = 37, D = 19 was run separately (q37_D19.out); the q = 41 runs at the end finished for v0.3.1 (4 key accidents, dismissed by keycheck.py).
cd ${0:A:h}
export OMP_NUM_THREADS=8
run(){ ./lensfp "$@" | grep -E "^(PASS1|ZERO|KEY)"; }
for D in $(seq 156 5 251); do run 11 $D; done
for D in $(seq 67 6 121); do run 13 $D; done
for D in 41 49 57 65 73; do run 17 $D; done
for D in 37 46 55; do run 19 $D; done
run 23 34
run 29 29 0 2 0; run 29 29 0 2 1
run 41 21 0 6 0; run 41 21 0 6 1; run 41 21 0 6 2; run 41 21 0 6 3; run 41 21 0 6 4; run 41 21 0 6 5
echo SWEEPDONE
