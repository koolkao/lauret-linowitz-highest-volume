# Highest-volume isospectral spherical space forms: a proof of the Lauret–Linowitz conjecture and a positive answer to their Question 4.10 (preliminary)

Version 0.3.1 (preliminary, 28 November 2026). v0.1.x: Theorems A–C. v0.2.x adds NOTE.md §§5–8. v0.3.0 adds §5.1 (Question 4.10 at prime order).

## The conjecture and the question

E. A. Lauret and B. Linowitz (New York J. Math. 30 (2024) 682–721, after Thm 1.7; restated by Álzaga–Lauret, Rev. Un. Mat.
Argentina 69 (2026), no. 1, 71–91, §1) conjecture: **for every n ≥ 3, the isospectral non-isometric pairs of (2n−1)-dimensional
spherical space forms of largest volume are lens spaces.** Their Question 4.10 asks whether isospectral non-isometric
(2n−1)-dimensional lens spaces of order q exist with n ≡ −1 (mod φ(q)/2); their computations suggested not.

## New in v0.3.0 (NOTE §5.1): Question 4.10 at prime order

| Result | Statement | Status |
|---|---|---|
| Lemma 5.3 | Isospectral lens spaces (any order q) have the same maximal multiplicity: the pole of Ikeda's function at e^{2πi/q} has order max N (positivity in the real embedding). Removes the equal-max scope restriction of the searches. | paper proof; elementary core Lean-checked (`lean/PoleOrder.lean`) |
| Proposition 5.4 | Subfield lift: a relative collision over K^H (H ≤ G of order h) plus any H-invariant f gives absolute isospectral pairs in degrees D ∈ \|a\| + hℤ. Explains every prime-order collision found with D > k (the q = 23 pair has D = k). A prime-order Question 4.10 pair is a lift of a residue-1 (mod h) relative collision or a primitive collision with D ≥ k + 1. | paper proof; lifted q = 41 pairs checked exactly |
| Proposition 5.6 | No relative collisions over a subfield of index 2. | paper proof; core identity Lean-checked |
| Searches | No prime-order Question 4.10 pair: q = 37 at D = 19 (4.8·10^8 orbits), q = 29 at D = 29 (1.8·10^9), q = 41 at D = 21 (6.6·10^9, v0.3.1), deeper ranges for q ≤ 23; no residue-1 relative collisions in a bounded scan (h = 2 up to q = 449, h ≥ 3 for q ≤ 181, mostly degree h + 1). Complete: none of order 11 with n ≡ 4 (mod 5), n ≤ 59; order 13 with n ≡ 5 (mod 6), n ≤ 23; order 17 with n = 7. | exact-scope C searches (`csearch/v030/`) |

Review: a fresh Fable referee (own exact rechecks, brute-force orbit counts, reruns of the new search rows) found §5.1 OVERALL CORRECT; expository fixes applied ([reviews/fable-referee-v0.3.0-section-5.1.md](reviews/fable-referee-v0.3.0-section-5.1.md)).

v0.3.1 also adds: no relative collisions for h = 3 in a bounded scan of all primes q ≤ 397 (degrees ≤ 56 at q = 13, only ≤ 3 for q ≥ 223) (Conjecture 5.7: h = 3 is rigid), and a Lean formalization of the algebraic core of the dicyclic case of the cyclic reduction lemma (`lean/Dicyclic.lean`: M² = −1 ⇒ det(1 − XM) = (1 + X²)^(N/2)).

v0.3.1 review: a fresh Fable referee found the q = 41 row, the h = 3 paragraph and `lean/Dicyclic.lean` CORRECT (minor fixes applied; [reviews/fable-referee-v0.3.1.md](reviews/fable-referee-v0.3.1.md)).

Prime-order Question 4.10 itself remains open.

## New in v0.2.0

| Result | Statement | Status |
|---|---|---|
| Proposition 5.2 | **Question 4.10 has a positive answer** (also at order 25, reading the same lists mod 25): L(50; 1,1,1,3,3,7,9,9,9,11,13,17,19,19,21,21,21,23,23) and L(50; 1,1,1,3,3,7,7,9,9,11,11,13,19,19,21,21,21,23,23) (n = 19 ≡ −1 mod 10) are isospectral and non-isometric. | exact group-ring check + independent 60-digit check of Ikeda's generating function |
| Proposition 5.1 | The residue n ≡ 0 is not rigid either: an order-23 pair at n = 22 ≡ 0 (mod 11), hence pairs of order 23 for all n ≡ 0 (mod 11), n ≥ 22. | same checks |
| Theorem D | A non-cyclic group of order ≤ 66 never carries a highest-volume isospectral pair: any isospectral non-isometric pair with such a group yields a lens pair of smaller order (cyclic reduction lemma; Wolf's classification). | paper proof + group computations |
| Theorem E | **The conjecture holds for every even n ≥ 4.** | paper proof + computer checks |
| Main Theorem (§8) | **The Lauret–Linowitz conjecture holds for every n ≥ 3**: odd n by Theorem B plus the staircase pairs, and Proposition 5.2 for the residual odd n ≡ −1 (mod 32760). | paper proof + computer checks |

Exact C searches (`csearch/`) found no Question 4.10 pairs for prime q ≤ 31 in the ranges searched (NOTE §5; extended to q ≤ 41 in v0.3.0–v0.3.1).

## v0.1 results (see [NOTE.md](NOTE.md))

| Result | Statement | Status |
|---|---|---|
| Theorem A | For every prime q ≥ 11, explicit "staircase" pairs of isospectral non-isometric lens spaces of order q exist in every dimension 2n − 1 with n mod (q−1)/2 ∉ {0, −1} (above an explicit threshold). The staircase leaves the residues 0 and −1; Proposition 5.1 realizes residue 0 at prime order 23 and Proposition 5.2 realizes residue −1 (Question 4.10) at composite orders 25 and 50. | paper proof; the core trace identity is **Lean-checked** ([lean/](lean/), Lean v4.33.1 / Mathlib 0df444a, axioms propext, Classical.choice, Quot.sound) |
| Theorem B | If n ≥ 3 is odd, every non-cyclic group acting freely and orthogonally on S^{2n−1} has order ≥ (2p+1)p², p the least prime factor of n (so ≥ 63). | paper proof |
| Theorem C | The conjecture holds: for all 3 ≤ n ≤ 1439 (**new: n = 144**, via an order-23 lens pair; n = 935 follows from Theorem B together with Lauret–Linowitz's own order-≤ 64 lens search, and we give an explicit order-29 witness); for every odd n, except possibly some n > e^998000 whose least prime factor exceeds 10^6; for every odd n under GRH; and for every even n outside the classes n ≡ 0, 1440, 1584, 3024 (mod 3960), which were left open by v0.1 and are settled in v0.2.0 (Theorem E). | paper proof + computer checks ([code/](code/)) |

## Review status of v0.2.0 (honest scope)

- Propositions 5.1 and 5.2: a fresh Fable referee wrote and ran its own exact check (eigenvalue-multiplicity counts
  N_k for all k up to the polynomial bound) and found both pairs isospectral and non-isometric: CORRECT
  ([reviews/fable-referee-v0.2-props-5.1-5.2.md](reviews/fable-referee-v0.2-props-5.1-5.2.md)).
- The §8 deduction (Main Theorem from Theorems B, C, E and Proposition 5.2): Gemini 4 Neon referee, CORRECT
  ([reviews/gemini-4-neon-referee-v0.2-main-theorem.md](reviews/gemini-4-neon-referee-v0.2-main-theorem.md)).
- Theorem D (§6), Theorem E (§7) and Proposition 5.1: a fresh Fable referee re-derived the arguments, re-enumerated Wolf's
  types for order ≤ 66, and recomputed Proposition 5.1 and the Theorem E arithmetic: OVERALL CORRECT (expository fixes applied)
  ([reviews/fable-referee-v0.2-theorems-D-E.md](reviews/fable-referee-v0.2-theorems-D-E.md)).
- Astra 6.2 read-only review of v0.2.1 (clean copy, no prior verdicts): OVERALL CORRECT for both headline claims; fixes in v0.2.2:
  the multiplier c_e in Lemma 6.3(b) (1 + 2^{a−2} only when v_2(e) = 2), the shift citation (LL24 Thm 4.6 with the corrected proof
  in Álzaga–Lauret Rem 5.2), stale rigidity statements, search scope; it also observed the order-25 pair
  ([reviews/astra-6.2-referee-v0.2.1.md](reviews/astra-6.2-referee-v0.2.1.md)).
- Novelty check (28 Nov 2026; arXiv, OpenAlex citers of LL24 and AL25, Zenodo, GitHub, MathOverflow, Gornet–McGowan tables up to
  dimension 13): no prior answer to Question 4.10, no prior pairs at n ≡ 0, no prior proof of the conjecture. Related: Colantonio
  arXiv:2609.01920 (dicyclic isospectral pairs of order ≥ 52, consistent with Theorem D; NOTE §6).
- Paper only, not in Lean: everything except Theorem A's core identity.

## Review status of v0.1 (honest scope)

- Two independent fresh-context referees (Fable; Gemini 4 Neon): **OVERALL CORRECT WITH FIXES**, nothing fatal;
  all fixes applied ([reviews/](reviews/)).
- Paper only: Theorems B and C and the use of Ikeda's isospectrality criterion. Only Theorem A's core identity is in Lean.
- The GRH statement uses the Bach–Sorenson bound as stated in Chow–Ghitza (arXiv:1304.1832); its locator in the
  original paper (Thm 5.3) is not independently confirmed.
- Recency check (28 Nov 2026): the published Álzaga–Lauret version still lists n = 144 and 935 as open; no arXiv,
  Zenodo or GitHub claims found.
- Astra 6.2 pre-publication review (v0.1.1): Theorems A and B correct, Theorem C fixable; all requested fixes are in v0.1.2.
- Not yet done: full novelty check.

## Lean

`lean/Staircase.lean` (with `lean/Axioms.lean`) is checked with `lake env lean` inside a formal-conjectures checkout
pinned to Lean v4.33.1 / Mathlib 0df444a; the axiom output is in `lean/AXIOMS-LOG.txt`.

## Credits and disclosure

The conjecture, Question 4.10, the reduction to lens pairs of small order, and Ikeda's criterion are due to the
cited authors. The text and code were written by Claude Code agents directed by the author, who is responsible for
the work; the referees (Fable, Gemini 4 Neon) are AI models.

License: Apache-2.0.

## Code and run logs

`code/cover_noLL.py` (staircase-only coverage; `run_cover_noLL_2e5.out`), `code/exact.py` (exact group-ring
isospectrality check with a common clearing exponent R; `run_q23_n144_R14.out`, `run_q29_n935_R67.out`,
`run_q16_n5.out`), `code/linnik.py` ((L_p) for p < 10^6, M(1201) > 10^65, primorial(< 10^6) > 2^1440000;
`run_linnik_1e6.out`). The floating-point searches (`lens.py`, `lens2.py`, `lensD.py`, `lensDtop.py`, `irred.py`,
`sweep.py`, `sweepD.py`) give evidence only, not certified negative results.

## Changes in v0.2.2

- Astra review fixes (see Review status); order-25 Question 4.10 pair; Colantonio 2026 cited; Lean: `lean/TypeIArith.lean`
  (arithmetic of Lemma 6.3(a): units mod g ∈ {1,2,3,4,6} are ±1, CRT lift, unit lift, order lemma) and `lean/TheoremB.lean`
  (2·ord + 1 ≤ ℓ and the final order bound of Theorem B), standard axioms.

## Changes in v0.2.0

- New §5 (Propositions 5.1, 5.2 and the exact C searches), §6 (Theorem D), §7 (Theorem E). New scripts: `code/classify66.py`, `groups66.py`, `classes47.py`, `classes_even.py`, `q23n22_check.py`, `q50n19_check.py`, `ikeda275.py`; `csearch/` (C searches, sweep logs, exact re-checks in `run_verify.out`).

## Changes in v0.1.2

- Theorem B: the bound (2p+1)p² is attained exactly when 2p+1 is prime (v0.1.0 wrongly said strict for p ∉ {3,5});
  added the prime-power-to-prime reduction for the order of r.
- n = 935: credited to Lauret–Linowitz's search (Rem 4.9) plus Theorem B; our order-29 pair is an explicit witness.
- Theorem C part 3: certified by an exact primorial inequality in `code/linnik.py`.
- Remark 4.1 (GRH): non-strict Bach–Sorenson bound, strict comparisons spelled out.
- `code/exact.py` takes the clearing exponent R; run logs added. Negative-results table labelled floating-point evidence.
- Citations completed.
