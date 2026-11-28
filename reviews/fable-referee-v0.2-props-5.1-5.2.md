Both claims check out under my own independent exact computation: each pair is isospectral and non-isometric. The one thing I did not verify is the wording of Lauret–Linowitz Question 4.10 itself, which I took as quoted.

**Method (exact, my own code, run with python3)**

- **Reduction to integer counts.** Substituting z → 1/z turns F_s(z) into z^{-2n}·G_s(1/z), where G_s(z) = Σ_l Π_j 1/((1 − zξ^{l s_j})(1 − zξ^{−l s_j})). The coefficient of z^k in G_s/q is the integer N_k = #{(a,b) ∈ N^n × N^n : |a|+|b| = k, s·(a−b) ≡ 0 mod q}.
- **Finite bound.** (1 − z^q)^{2n}·G_s(z) is a polynomial of degree ≤ D = 2n(q−1). So G_s = G_s' exactly if and only if N_k(s) = N_k(s') for all k ≤ D.
- **Computation.** I computed N_k exactly with Python big integers, as the x^0 coefficient of Π_j 1/((1 − z x^{s_j})(1 − z x^{−s_j})) in Z[x]/(x^q − 1)[[z]], truncated at z^D.
- **Isometry.** I enumerated all units t mod q and compared the sorted multisets {±t·s_j} with {±s'_j}.

**Results**

| | (1) q = 50, n = 19 | (2) q = 23, n = 22 |
|---|---|---|
| Parameters valid (length n, all coprime to q) | yes | yes |
| Congruence on n | φ(50)/2 = 10, 19 ≡ −1 mod 10 | φ(23)/2 = 11, 22 ≡ 0 mod 11 |
| N_k equal for all k ≤ D | yes, D = 1862 (last coefficient ~255 bits) | yes, D = 968 (last coefficient ~249 bits) |
| Isometric for some unit t | no | no |
| Numeric cross-check of F_s as literally stated (80 digits, 3 complex points) | relative difference ~1e-80 | relative difference ~1e-80 |

**Sanity checks**

- A perturbed parameter vector (one entry changed) is detected as non-isospectral for both pairs, so the test does discriminate.
- The isometry test correctly reports s and 3·s as isometric.
- For (1), the coefficient N_2 = 43 matches the hand count Σ(multiplicity²) = 9+4+1+9+1+1+1+4+9+4.

**Verdicts**

- (1) CORRECT — isospectral and non-isometric, with n = 19 ≡ −1 mod φ(50)/2. It answers Question 4.10 positively if the question reads as quoted.
- (2) CORRECT — isospectral and non-isometric, with n = 22 ≡ 0 mod 11.

OVERALL: CORRECT
