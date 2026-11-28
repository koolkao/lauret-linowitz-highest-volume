# Highest-volume isospectral spherical space forms: the Lauret–Linowitz conjecture for n ≤ 1439 and for odd n (preliminary)

Version 0.1.2 (preliminary, 28 November 2026). Changes from v0.1.0/v0.1.1 are listed at the end.

## The conjecture

E. A. Lauret and B. Linowitz (New York J. Math. 30 (2024) 682–721, after Thm 1.7; restated by Álzaga–Lauret, Rev. Un. Mat.
Argentina 69 (2026), no. 1, 71–91, §1) conjecture: **for every n ≥ 3, the isospectral non-isometric pairs of (2n−1)-dimensional
spherical space forms of largest volume are lens spaces.** They prove it when n satisfies certain congruence
conditions; for 3 ≤ n ≤ 1000 the only open values in both papers are n = 144 and n = 935.

## Results (see [NOTE.md](NOTE.md))

| Result | Statement | Status |
|---|---|---|
| Theorem A | For every prime q ≥ 11, explicit "staircase" pairs of isospectral non-isometric lens spaces of order q exist in every dimension 2n − 1 with n mod (q−1)/2 ∉ {0, −1} (above an explicit threshold). The two excluded classes are exactly those of [LL24, Question 4.10] (and its companion), which **remains open**; numerics support rigidity there. | paper proof; the core trace identity is **Lean-checked** ([lean/](lean/), Lean v4.33.1 / Mathlib 0df444a, axioms propext, Classical.choice, Quot.sound) |
| Theorem B | If n ≥ 3 is odd, every non-cyclic group acting freely and orthogonally on S^{2n−1} has order ≥ (2p+1)p², p the least prime factor of n (so ≥ 63). | paper proof |
| Theorem C | The conjecture holds: for all 3 ≤ n ≤ 1439 (**new: n = 144**, via an order-23 lens pair; n = 935 follows from Theorem B together with Lauret–Linowitz's own order-≤ 64 lens search, and we give an explicit order-29 witness); for every odd n, except possibly some n > e^998000 whose least prime factor exceeds 10^6; for every odd n under GRH; and for every even n outside the classes n ≡ 0, 1440, 1584, 3024 (mod 3960), which are **left open by this proof**. | paper proof + computer checks ([code/](code/)) |

## Review status (honest scope)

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

## Changes in v0.1.2

- Theorem B: the bound (2p+1)p² is attained exactly when 2p+1 is prime (v0.1.0 wrongly said strict for p ∉ {3,5});
  added the prime-power-to-prime reduction for the order of r.
- n = 935: credited to Lauret–Linowitz's search (Rem 4.9) plus Theorem B; our order-29 pair is an explicit witness.
- Theorem C part 3: certified by an exact primorial inequality in `code/linnik.py`.
- Remark 4.1 (GRH): non-strict Bach–Sorenson bound, strict comparisons spelled out.
- `code/exact.py` takes the clearing exponent R; run logs added. Negative-results table labelled floating-point evidence.
- Citations completed.
