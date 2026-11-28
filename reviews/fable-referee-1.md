**Referee report on `main.md`**

The core mathematics (Sections 1–4) checks out; the problems are in a Section 5 claim, one remark, the title, and some citations I could not verify.

What I verified:
- **Section 1, (1.1):** correct, including the `l = 0` term `(t−2)^{−n}` and the factor 2 (the `q−1` terms `l ≠ 0` form one Galois orbit of ℚ(ξ)/ℚ, restricting 2-to-1 onto Gal(K/ℚ)). Clearing by Ψ^R is legitimate because Ψ is Galois-invariant.
- **Lemma 2.1, Theorem A, Corollary A:** correct by hand. My own exact ℤ[C_q] implementation confirmed isospectrality and the exact isometry criterion for all 4440 triples (j, x, y) over primes 11 ≤ q ≤ 43, with zero failures. Thresholds 3, 7, 11 (q = 11) and 41, 55, 89 (q = 17, 19, 23) are right.
- **Theorem B:** the Q8 argument, the Type I conditions, `d` odd with `d | n`, and the bound `(2p+1)p²` are all correct.
- **Theorem C:**
  - The residue classes 0, 1440, 1584, 3024 mod 3960 are right.
  - Steps 1–4 are right, with `q < B` and `k_q² ≤ n` holding at every use (Step 2's `360359 ≥ 600²` is tight but true).
  - `cover_noLL.py 200000` gives first uncovered even n = 1440 and only odd n = 5 uncovered.
  - `linnik.py 1000000` gives max t = 99 and M with 66 digits; θ(10⁶) ≈ 998484.
- **Specific pairs:** the n = 144 (q = 23) and n = 935 (q = 29) pairs pass in deficit form with my code; the order-16 pair for n = 5 passes `exact.py`, which also rejects two negative controls.

**Issues**

1. **[FIXABLE] Section 5, "the least lens order is ≤ 31 (Corollary A with q = 29 or 31)" is false as stated.** For n in the four open classes, Corollary A fails at q = 29 iff 7 | n and at q = 31 iff 15 | n. Both fail for n = 25200, 27720, 52920, 55440, … (computed); the least Corollary-A prime there is 47. So "decided by groups of orders 24–31" is wrong for those n: either restrict the statement to 105 ∤ n or widen the range to 47. This does not affect Theorems A–C.

2. **[FIXABLE] Remark (ii) after Corollary A, "the computer search finds no smaller n in these classes", is not supported.** The Section 5 table checks deficit degree D ≤ 17 (q = 17) and D ≤ 12 (q = 19), and has no q = 23 row. Excluding a given n needs every D = kR − n for R up to max N, so for q = 19 already n = 10 needs D = 17. A direct search for q = 23, n ≤ 78 is about 10¹² multisets and is infeasible. The claim should be limited to the D-range actually searched, or dropped.

3. **[FIXABLE] The same limitation applies to the Section 5 table as evidence for Question 4.10.** "No collisions at D ≡ 0, 1 for D ≤ D_max" rules out pairs at n ≡ 0, −1 only among lens spaces with small deficit, and completely only for very small n (for q = 11, essentially n ≤ 5). Also "T is injective on G-orbits in degrees D ≡ 0, 1" should be stated up to shifts by 𝟙. The section is labelled evidence, but its scope should be stated.

4. **[FIXABLE] The title overstates.** "The Lauret–Linowitz conjecture for odd dimensions 2n−1 ≡ 1 (mod 4)" reads as a full proof for odd n. What is proved is: all odd n outside an exceptional set (not shown to be empty), or all odd n under GRH. The "Results" paragraph and Theorem C say this correctly; the title should match.

5. **[FIXABLE] The even-n results rest entirely on a cited bound I did not verify.** Theorem C parts 1–2 and the "new: n = 144" claim use "non-cyclic forms of order < 24 have no isospectral non-isometric partners" from [LL24, Lem 4.4, Prop 4.3] "as corrected in [AL25, Lem 5.1]". Since the note itself says the original was corrected, quote the corrected statement precisely and confirm it rules out lens partners too and holds in every dimension 4m−1. The odd-n results do not depend on it.

6. **[FIXABLE] Theorem B(b), the step "so d | n" needs one more sentence.** Γ sits in O(2n), not U(n), and the complexification only gives d | 2n. Either cite Wolf's result that for |Γ| > 2 a fixed-point-free real representation is the realification of a complex one, or argue directly: if d were even, (I.4) forces a subgroup C_ℓ ⋊ C_{2^e} (e ≥ 2, acting by inversion) whose free real representations have dimension divisible by 4, contradicting n odd; then d odd and d | 2n give d | n. I checked this and the conclusion is true.

7. **[FIXABLE] Remark 4.1 (GRH) is a correct sketch that depends on an unchecked constant.** The logic works, and `(2p log 4p)² < (2p+1)p²` does hold for p ≥ 70. But the bound `q_ℓ < (2ℓ log 4ℓ)²` relies on [LLS15], which the reference list itself marks "CHECK". The step "false for n > 10⁶⁵" needs an explicit Chebyshev bound (trivial here, since L ≈ 1.6·10¹⁴ against log n ≈ 150, but it should be written). Until the citation is confirmed, part 4 is conditional on it.

8. **[MINOR] `exact.py` is impractical for the n = 935 claim.** It uses R = n rather than the minimal R, so the q = 29, n = 935 run is roughly 10¹⁰ coefficient operations; my batch containing it did not finish in 10 minutes. Say that "exact check done" was done in deficit form via (1.1), or add that mode to the script. The note also cites scripts under `../num/` while they sit in this directory.

9. **[MINOR] Step 4 wording.** "B > 2·10¹⁸ > q_ℓ" does not follow from the stated `q_ℓ < 2.000001·10¹⁸`. Write `B = (2p+1)p² > (2·10⁶+1)·10¹² > q_ℓ`, or use `q_ℓ ≤ 396ℓ + 1`.

10. **[MINOR] "The bound is attained" after Theorem B holds only when 2p+1 is prime** (p = 3, 5, 11, …). For p = 7 the least admissible ℓ is 29, so the minimum is larger. The attribution of the order-275 group to Ikeda is marked "CHECK" by the author and I did not verify it.

11. **[MINOR] Section 5 group list.** "Q28, C7 ⋊ C4" are the same group (the dicyclic group of order 28). The list for orders 24–31 is otherwise complete: SL(2,3), Q8×C3, Q24, C3⋊C8, Dic7.

12. **[MINOR] Remark (iii), "Corollary A is sharp in the residue",** only says that the corollary omits residues 0 and −1. Sharpness would require rigidity there, which is open (Question 4.10). Reword.

13. **[MINOR] Unverified attributions.** "Exactly the first entries of [LL24, Table 2]", "the only exceptions ≤ 1000 are 144 and 935", and the leftover list from [LL24, Rem 4.9] were not checked against the sources. The second is at least consistent with condition (1.3) as coded in `cover.py`.

OVERALL: CORRECT WITH FIXES
