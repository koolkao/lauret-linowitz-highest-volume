# Referee report: v0.3.1 additions

Scope: only the three v0.3.1 additions. Nothing in `repo/` was modified. My scripts are in `./work/` (`item1.py`, `item2.py`), total run time under 10 s.

Not done: I did not re-run the q = 41 sweep (about 1.6 h on 8 threads per the log) and did not recompile the Lean file. Both are judged from logs, source reading and independent side checks.

## (1) q = 41 row of the §5.1 table: CORRECT

**Orbit count.** Orbits are rotation classes under C_20 of vectors a ∈ ℤ_{≥0}^20 with |a| = 21 and min a = 0.
- gcd(20, 21) = 1, so only the identity fixes anything: C(40,19)/20 = 131282408400/20 = 6564120420 classes.
- Subtract the single class with min a ≥ 1 (𝟙 + δ_g): **6564120419**, matching all six passes.
- The same Burnside formula reproduces the orbit count on all 47 `PASS1` lines of `sweep1.log` (0 mismatches). An enumerator that hits the exact necklace count is very unlikely to be dropping canonical vectors.

**Search logic (`lensfp.c`, read).**
- The pass index is a function of the key alone, so two vectors with equal keys always land in the same pass; six passes cover every key.
- T(a) ∈ ℤ[t], so equal polynomials give equal keys and no genuine collision can be missed.
- Canonical form with a_0 = 0 is right, since the lex-least rotation of a vector with min 0 starts with 0.
- No overflow: residues are below 2^31, products are taken in u64, and the key is 62 bits.
- Expected accidental collisions are N²/(2·p₀p₁) ≈ 4.67; 4 were observed. This is consistent, and shows duplicate detection works at this scale.
- The log has keydups 0, 2, 1, 0, 1, 0, giving 4 keys and 8 vectors, each group of size exactly 2. `q41keys.txt` equals the `KEY` lines of the log.

**Is `keycheck.py` sound? Yes.**
- It rebuilds the same primitive root (6) and class ordering as `lensfp.c`, and evaluates Σ_s Π_i (t − c_{i+s})^{a_i} mod three primes p ≡ 1 (mod 41) near 2^40 at an element of exact order 41. A genuine identity in ℤ[t] holds mod every such p at every t, so a genuine collision must pass. One failed prime already proves T(a) ≠ T(a′).
- Positive controls I ran: all 12 genuine q = 17 groups in `q17keys.txt` and both genuine q = 41 lift pairs from `lift_test.coll` come out `GENUINE-CANDIDATE [True, True, True]`.
- Re-running it on `q41keys.txt` gives output byte-identical to `q41keys_check.out`: all four fail all three primes.

**Independent confirmation (my code).**
- I recomputed the `lensfp` keys of all 8 vectors from scratch; they reproduce the four logged 62-bit keys, so the file really is what the code produced.
- Exact integer arithmetic in ℤ[C_41] at t = 3 and t = 5 gives different traces for each of the four pairs. The same exact test gives equality on the genuine D = 13 lift pair.

So "none" is justified for q = 41, D = 21 in the stated scope (pairs with k·max N − n = 21, using Lemma 5.3), conditional on the log being a faithful record of the run.

Minor fixes:
- `sweep1.sh` header still says the q = 41 runs "were not finished for v0.3.0"; update it.
- `keycheck.py` tests each key group with `all(T(v) == T(vs[0]) …)`. A group of three or more vectors containing one genuine pair plus an accident would be labelled "accident". This is harmless here (all groups are pairs), but it should compare pairwise.
- `lensfp.c` header says key collisions are "re-checked exactly"; for q = 41 they were dismissed modularly. That is rigorous, and NOTE says so; align the comment.

## (2) "h = 3 (v0.3.1)" paragraph and Conjecture 5.7: CORRECT

**Equivalence.** Let H = {1, s, s²} and P = Π(t − c_g)^{a_g}.
- e₁ = T_H(a).
- e₃ = N(P) = Π_O Q_O^{b_O} is determined by T_H(a): the t^{|a|−1} coefficient gives the coset sums b_O, because the τ_O are linearly independent. That part of the Prop. 5.6 proof is valid for every H.
- If e₂ also agrees, P and P′ are roots of the same cubic over K^H[t], so P′ ∈ {P, sP, s²P}, and unique factorization gives a′ ∈ H·a. The converse is trivial.
- T_H(2a) = p₂ = e₁² − 2e₂, so given e₁ equal, "e₂ equal" ⇔ "T_H(2a) = T_H(2a′)".

Hence Conjecture 5.7 ⇔ [T_H(a) = T_H(a′) ⇒ T_H(2a) = T_H(2a′)], as stated.

**Data claim.**
- `h3scan.log` has exactly 189 `RSUMMARY` lines and nothing else.
- The (q, D0) list equals the list I regenerated from the stated rule (primes 13 ≤ q ≤ 397, 3 | k, k > 3, D0 = 2, 3, … while C(D0+k−1, k−1)/3 ≤ 2·10^6): 36 primes.
- Every `vectors=` value equals the Burnside count of H-orbits, and every line has relpairs = 0 and rotpairs = 0.
- `lensrel.c` (read) enumerates all a of degree D0 up to H-rotation, with no min a = 0 restriction; it uses one fixed embedding, which is valid since T_H(a) ∈ K^H[t]; it reports H-inequivalent pairs both outside and inside the G-orbit.
- I compiled `lensrel.c` and reproduced six log lines verbatim: (13, 30), (19, 15), (31, 9), (37, 8), (61, 6), (397, 3).

**Independent Python scan** (different construction: H acts by multiplication by an element of order h on classes, one random 60-bit prime, all vectors without canonicalization).
- h = 3, no collisions: q = 13 (D0 ≤ 18), 19 (≤ 9), 31 (≤ 6), 37 and 43 (≤ 5), 61 (≤ 4), 67 and 73 (≤ 3), 397 (D0 = 2).
- Also q = 7 (k = 3, H = G), D0 ≤ 40: none. This case is outside the log.
- Positive controls: the same code finds the known collisions, with the same counts as `lensrel` where I compared: q = 17, h = 4, D0 = 2 (1 rotation pair) and D0 = 6 (4 pairs); q = 41, h = 5, D0 = 3 (4 pairs); q = 29, h = 7, D0 = 2 and 3.

Minor fixes:
- "No relative collisions at all, at any degree" should be read with the cap, and the depth is uneven. The maximum degree reached is 56 (q = 13), 22 (q = 19), 11 (q = 31), 9 (q = 37), 8 (q = 43), 6 (q = 61–73), 5 (q = 79–109), 4 (q = 127–211) and only 3 for the 15 primes q = 223–397. Say so in NOTE and in README line 23, which reads as unbounded.
- "A proof must use the Chebyshev relations" is a heuristic, not a proved necessity; write "presumably must".
- State Conjecture 5.7 with its quantifiers: q prime, 3 | k, H the subgroup of order 3. Also say whether k = 3 (q = 7) is included; the log excludes it.

## (3) `lean/Dicyclic.lean`: CORRECT

**What it states.**
- `det_one_sub_X_smul_of_sq_neg_one`: for M : Matrix ι ι ℝ with M·M = −1, ∃ j, card ι = 2j ∧ det(1 − X·M) = (X² + 1)^j.
- `xa_detPoly`: for a monoid hom ρ : QuaternionGroup m →* Matrix ι ι ℝ with ρ(a m) = −1 and any i, the same conclusion for ρ(xa i).

This is exactly what NOTE §5.1 says, including "same for all i and all such ρ of dimension N", since j = N/2 is forced.

**Proof (read, plausible throughout).**
- (1 − XM)(1 + XM) = (X² + 1)·1, so detPoly divides (X² + 1)^N.
- X² + 1 is prime in ℝ[X] (degree 2, no real root), so detPoly is associated to (X² + 1)^j; evaluating at 0 makes the unit 1.
- det(1 + XM) = detPoly ∘ (−X) = (X² + 1)^j, and comparing degrees in (X² + 1)^{2j} = (X² + 1)^N gives N = 2j.
- The corollary uses Mathlib's `QuaternionGroup.xa_sq : xa i ^ 2 = a n`, the right lemma.
- No `sorry` and no extra axioms; `AxiomsD.lean` matches the log (propext, Classical.choice, Quot.sound for both theorems).

**Hypotheses are honest.** ρ(a m) = −1 is an explicit hypothesis, and both NOTE and the file header disclose it ("Not formalized: … freeness ⇒ ρ(a m) = −1"). Orthogonality is not assumed, so the statement is slightly more general than needed.

Minor fixes:
- The file header cites `xa_charpoly`; the theorem is `xa_detPoly`.
- Only the determinant part (R2) of Lemma 6.3(c) is formalized. Trace 0 (R1) is not stated, though it is the X-coefficient of the result, and the automorphism claim (R3) is not formalized. Add these to the "Not formalized" sentence.
- `lean/` ships no lakefile or toolchain pin, so "compiles on the pinned Mathlib" cannot be reproduced from this copy.

## Minor fixes (all optional for correctness)

1. Update the stale `sweep1.sh` comment; make `keycheck.py` compare pairwise; align the `lensfp.c` "re-checked exactly" comment.
2. Qualify "at any degree" with the per-q depth (only D0 ≤ 3 for q ≥ 223) in NOTE and README; soften "must use the Chebyshev relations"; add quantifiers to Conjecture 5.7.
3. Fix `xa_charpoly` → `xa_detPoly` in the header; list R1 and R3 as not formalized; ship the Lean toolchain pin.

OVERALL: CORRECT

---
Applied in v0.3.1: sweep1.sh/lensfp.c comments, pairwise keycheck.py (rerun: same verdicts), per-q h = 3 depth in NOTE and README, "presumably must", quantified Conjecture 5.7, Dicyclic.lean header (xa_detPoly, R1/R3 not formalized, Lean v4.33.1 / Mathlib 0df444a; recompiled rc=0).
