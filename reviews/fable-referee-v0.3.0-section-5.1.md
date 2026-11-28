# Referee report: NOTE.md §5.1 "New in v0.3.0: Question 4.10 at prime order"

Scope: §5.1 only (§§0, 1 and the first paragraph of §5 read for notation). All checks below were done with my own
code in `./work/` (`chk1.py`–`chk4.py`, rerun logs `rerun_small.log`, `rerun_mid.log`), using 4 threads, each run < 5 min.

## 1. Lemma 5.3 (max multiplicity is a spectral invariant): CORRECT

- **Prime q.** By (1.1), T(R𝟙−N) = T(R𝟙−N′) for all R ≥ both maxima. If max N > max N′ then
  T(a′) = Ψ^m T(b) with b = R′𝟙 − N′ ≥ 0, so T(a)(c_1) = 0. Since c_1 = 2cos(2π/q) is strictly the largest c_u,
  each summand Π_u (c_1 − c_{hu})^{a(u)} is ≥ 0, and it is > 0 exactly when a(h^{−1}) = 0, which happens because
  min a = 0. Contradiction. The argument is complete.
- **Composite q: the level-q reduction is valid.** The terms of Ikeda's sum with gcd(l, q) = 1 have all their poles
  at primitive q-th roots of unity; every other term has poles only at roots of unity of smaller order. Each level
  sum vanishes at ∞, so it is determined by its principal parts, and F = F′ forces equality of the level-q sums.
  The level-q sum equals (1 − z²) z^{−n} · 2 Σ_{h∈G_q} Π_u (t − c_{hu})^{−N(u)} (l and −l are distinct units for
  q ≥ 3, and all s_j are units, so N lives on G_q). Multiplying by Ψ_q^R gives T_q(R𝟙−N). The positivity step only
  needs c_1 > c_u for units u ∈ (1, q/2], which holds. For q = 3, 4, 6 the statement is trivial (|G_q| = 1).
- **Numerical sanity check (mine).** Brute force over all isometry classes of L(q; s) for 22 (q, n) cases
  (q ∈ {11, 13, 15, 16, 20, 21, 24, 25, 27, 28, 30, 32, 36, 40}, n ≤ 8), grouped by Ikeda's F evaluated mod a
  61-bit prime at two points. This found 30 isospectral non-isometric families (orders 16, 20, 25, 27, 28, 32, 36);
  max N is constant on every one. No equal-max restriction was imposed in this test.
- Minor: the proof should say in one clause why each level sum is determined by its poles (it vanishes at ∞).

## 2. Proposition 5.4, Corollary 5.5, Proposition 5.6: CORRECT

- **Prop 5.4.** Π_f is H-invariant when f is constant on H-cosets, and the trace is transitive and K^H-linear, so
  T(a+f) = Tr_{K^H/ℚ}(Π_f · T_H(a)). Correct. |f| ∈ hℤ and the remark "a lift reaches D ≡ 1 (mod k) only from
  |a| ≡ 1 (mod h)" (uses h | k) are correct.
- **Cor 5.5.** Correct, but it is a dichotomy by definition ("primitive" = not a lift; the term is never defined).
  The side conditions are right: a′ = s·a with s ∈ H gives isometric lifts; h = 1 is trivial by unique
  factorization; D = 1 is a single orbit, so D ≥ k + 1.
- **Prop 5.6 (h = 2).** Checked line by line. The t^{|a|−1} coefficient is −Σ_O b_O τ_O; the c_g (g = 1..k) are
  linearly independent (disjoint supports in the basis ξ, …, ξ^{q−1}), hence so are the τ_O; P·sP = Π_O Q_O^{b_O}
  uses s = s^{−1}; the identity (P − P′)(P − sP′) = 0 is right; K[t] is a UFD. Correct. (Implicit and fine: equal
  degrees, since the leading coefficient is 2.) My brute force and `lensrel` agree: no relative collision for h = 2 at
  (q, degree) = (13, 3..6), (17, 4..6).
- **q = 41 example, rechecked exactly** (my own arithmetic in ℤ[C_41][t]; primitive root 6, same class order as
  `lensfp.c`): T_H(a) = T_H(a′) for a = δ12+δ13+δ16, a′ = δ8+δ12+δ17, H = shifts by 4 (h = 5); a′ is not in the
  G-orbit of a. The lifts at D = 13 and D = 18 (R = 3, n = 47 and 42, n mod 20 = 7 and 2) satisfy T(A) = T(A′)
  exactly, are not rotations of each other, and Ikeda's F agrees at 3 random points to relative 10^{−60}
  (60-digit mpmath). The vectors coincide with `lift_test.coll`.
- **q = 17 claim, rechecked exactly.** My own enumeration at D = 10 gives 2433 orbits and exactly 3 colliding
  pairs, all exact. Two are lifts (f = indicator of the odd log positions, i.e. the non-squares) of degree-6
  relative collisions over h = 4 with a′ outside the G-orbit of a; the third is a lift (f = 2 × that indicator) of
  a degree-2 relative pair with a′ = u·a, u ∉ H. So the task's shorthand "D = 10 pairs are lifts of degree-6
  collisions" holds for two of three pairs; the note's wording ("degree 6, or degree 2 with a′ = u·a") is the
  accurate one. All 12 pairs of `q17keys.txt` (D = 10, 14, 18, 22) are exact absolute collisions and exact lifts
  (degrees {6, 6, 2} at each D).
- Wording issue: "for h ≥ 3 … residues 2, …, h − 1 do occur" is too strong. For h = 3 I find no relative collision
  at residue 2 (q = 13, 19: degrees 2, 5, 8; q = 31, 37: degrees 2, 5). For q = 17, h = 4 only residue 2 occurs
  (degrees 3, 7: none). The note's concrete examples do check out where I sampled them (q = 29, h = 7: degrees 2–5
  and 9 have collisions; q = 41, h = 10: degrees 2, 3). Say "residues other than 0, 1 occur for some h ≥ 4".

## 3. "Complete small cases": CORRECT (one reproducibility gap, closed by my reruns)

- **Bounds.** n = mk − 1 and R = max N give n ≤ kR, so R ≥ m; R ≤ n is trivial; D = kR − n = k(R − m) + 1 ≤
  k(n − m) + 1. By Lemma 5.3 both deficits have min 0 at the common R, which is exactly the search space (all a
  with min a = 0, |a| = D, no entry cap: `maxent = D` in every run).
- **Coverage.**
  | q | claim | largest D needed | D ≡ 1 (mod k) searched | next n not covered |
  |---|---|---|---|---|
  | 11 | n ≤ 59 | 5·(59−12)+1 = 236 | 6..151 (old), 156..251 (new) | n = 64 needs 256 |
  | 13 | n ≤ 23 | 6·(23−4)+1 = 115 | 7..61, 67..121 | n = 29 needs 145 |
  | 17 | n = 7 | 8·(7−1)+1 = 49 | 9..33, 41..73 | n = 15 needs 105 |

  No gaps between the old and new ranges; D = 1 is a single orbit. The stated bounds are sharp for these ranges.
- **Gap (reproducibility).** The repo has no log for the new table except q = 37 (`q37_D19.out`).
  `zerosweep.log` stops at D = 60 / 40 / 24 / 21 / 16 for q = 11 / 13 / 17 / 19 / 23, and `sweep1.sh` only prints
  to stdout (it also lists q = 41, D = 21, which is not in the table, and not q = 37). I reran the missing rows:
  - q = 11, D = 156..251 (20 runs); q = 13, D = 67..121 (10 runs); q = 17, D = 41..73 (5 runs): keydups = 0,
    zeros = 0 in all 35 runs.
  - q = 19, D = 37, 46, 55 and q = 23, D = 34: keydups = 0, zeros = 0.
  - Every orbit count equals my Burnside count (e.g. q = 17, D = 73: 212,950,837; q = 19, D = 55: 314,714,323).
  - **Not rerun:** q = 29, D = 29 (too long for the 5-minute limit). The quoted 1.82·10^9 matches Burnside
    (1,820,092,080), but there is no log for it. This row is not needed for the "complete small cases".
  - The old-range rows (`sweep.log`) I did not rerun in full; their 102 orbit counts all match Burnside.

  So the three "complete small cases" are confirmed by my own runs for the new ranges plus the logged old ranges.

## 4. Soundness of `lensfp.c` and `lensrel.c`: CORRECT

- **Canonical enumeration (`lensfp.c`).** Vectors with a_0 = 0 that are the lexicographically least rotation;
  every min-0 orbit has exactly one such vector. `setpos` keeps the shifts r whose non-wrapped comparison is still
  tied, prunes only when rotation r is already strictly smaller (valid regardless of the remaining entries), and a
  shift is a candidate only if a_r = 0 = a_0. The leaf runs the full wrapped test whenever a tie survives, and with
  no tie every rotation is strictly larger. Task splitting (positions 1..L−1, L = min(k−1, 7)) covers all
  prefixes, including the L = k−1 edge cases (q = 11, q = 17). Hence each orbit exactly once.
- **Counts.** Brute-force python = Burnside = `lensfp` at (q, D) = (11,16) 696, (13,13) 1296, (17,10) 2433,
  (19,12) 13981, (23,8) 3978. All 264 logged counts (`zerosweep.log`, `sweep.log`, `q37_D19.out`) and my 39 rerun
  counts equal the Burnside formula. `lenscol` and `lensfp` agree where I ran both.
- **Keys.** The key is the image of T(a)(t_0) under ℤ[ξ] → F_p (w = x^{(p−1)/q} ≠ 1 has order q; p ≡ 1 mod q,
  p < 2^31, trial-division prime test), for two primes. Equal polynomials give equal keys; keys are compared by a
  global sort, and the pass filter is a function of the key, so equal keys land in the same pass. No overflow
  (factors < 2^31, sums of ≤ 64 terms). No collision can be missed.
- **Tables.** B[e][j][x] = (t − c_j)^x with c_j = w^{cls j} + w^{−cls j}, cls j = ±g0^j; the running products
  pr[i][e][s] = Π_{i′≤i} (t − c_{i′+s})^{a_{i′}} summed over s give T(a)(t). Evaluations 2, 3 use t = c_0 = c_1
  (the zero test of Lemma 5.3). Correct.
- **`lensrel.c`.** Enumerates all a with |a| = D0 (no min restriction, correct for relative collisions), canonical
  under H = shifts by k/h; the key is T_H(a)(t_0) in one fixed embedding, which is legitimate because equality of
  polynomials over K^H implies equality of images. Same-key pairs are split into G-rotations ("rotpairs") and the
  rest. Entries are stored as bytes, fine for D0 ≤ 255. My independent python brute force (all vectors, no
  canonicalisation) reproduces (H-orbits, relpairs, rotpairs) exactly in 15 cases, including nonzero ones:
  (17,4,6) → (434, 4, 0), (17,4,2) → (10, 0, 1), (29,7,2) → (15, 8, 2), (29,7,3) → (80, 26, 0).
- **Known collisions reproduced.** q = 23, D = 11: one pair, exactly the deficits of Prop. 5.1, by both `lensfp`
  and `lenscol`. q = 17, D = 10: the same 3 pairs from `lensfp`, `lenscol` and my python search.

## Expository fixes (minor)

1. Ship the logs for the new table (q = 11, 13, 17, 19, 23, 29); fix `sweep1.sh` (q = 41, D = 21 vs. the table's
   q = 37, D = 19; 8 threads). The q = 29, D = 29 row is currently unsupported by any file in the repo.
2. "None for any prime 11 ≤ q ≤ 449" (relative scan) overstates coverage. With the 10^6-vector cap, h ≥ 3 was run
   only for q ≤ 181, mostly at the single degree h + 1, and many (q, h) were never run (e.g. q = 41, h = 10;
   q = 29, h = 7 only at degree 8). For q > 181 only h = 2 was run, which Prop. 5.6 proves anyway. State the
   actual (q, h, degree) list. The q = 13 ranges (h = 2: ≤ 83; h = 3: ≤ 58) are in `relscan_part0.log`, not
   `relscan.log` as cited (which stops at 43 and 46).
3. Reword "residues 2, …, h − 1 do occur" (item 2 above).
4. Define "primitive" in Cor. 5.5, or say outright that the corollary is a dichotomy by definition.
5. "Collisions found with D > k except q = 23": that collision is at D = 11 = k, so write D ≥ k.
6. Lemma 5.3: add the one-line justification of level separation (each level sum vanishes at ∞).
7. Outside §5.1, noticed in passing: §5 lists "36 (n = 6)" among the residue-0 pairs. My brute force finds no
   isospectral non-isometric pair at q = 36, n = 6, and the repo's own `run_verify.out` puts the q = 36, D = 6
   collisions at n = 12 and 18. It looks like D was written for n.

OVERALL: CORRECT

---
Applied in v0.3.0 after this report: logs for the new table (`csearch/v030/sweep1.log`, which includes q = 29, D = 29),
sweep1.sh comment; exact relscan coverage (`relscan_coverage.txt`) and corrected coverage statement; "residues other than
0, 1 occur for some h ≥ 4"; definition of "primitive" in Cor. 5.5; "D > k (the q = 23 pair has D = k)"; level-separation
clause in Lemma 5.3; §5: q = 35 and q = 36 residue-0 pairs first occur at n = 12 (not 24 and 6).
