# Highest-volume isospectral spherical space forms: the Lauret–Linowitz conjecture for n ≤ 1439 and for odd n (preliminary)

Version 0.1.0 (preliminary, 28 November 2026).

## The conjecture

E. A. Lauret and B. Linowitz (New York J. Math., 2024, after Thm 1.7; restated by Álzaga–Lauret, Rev. Un. Mat.
Argentina 69 (2026), §1) conjecture: **for every n ≥ 3, the isospectral non-isometric pairs of (2n−1)-dimensional
spherical space forms of largest volume are lens spaces.** They prove it when n satisfies certain congruence
conditions; for 3 ≤ n ≤ 1000 the only open values in both papers are n = 144 and n = 935.

## Results (see [NOTE.md](NOTE.md))

| Result | Statement | Status |
|---|---|---|
| Theorem A | For every prime q ≥ 11, explicit "staircase" pairs of isospectral non-isometric lens spaces of order q exist in every dimension 2n − 1 with n mod (q−1)/2 ∉ {0, −1} (above an explicit threshold). The two excluded classes are exactly those of [LL24, Question 4.10] (and its companion), which **remains open**; numerics support rigidity there. | paper proof; the core trace identity is **Lean-checked** ([lean/](lean/), Lean v4.33.1 / Mathlib 0df444a, axioms propext, Classical.choice, Quot.sound) |
| Theorem B | If n ≥ 3 is odd, every non-cyclic group acting freely and orthogonally on S^{2n−1} has order ≥ (2p+1)p², p the least prime factor of n (so ≥ 63). | paper proof |
| Theorem C | The conjecture holds: for all 3 ≤ n ≤ 1439 (**new: n = 144**, via an order-23 lens pair, and **n = 935**, via an order-29 pair); for every odd n, except possibly some n > e^998000 whose least prime factor exceeds 10^6; for every odd n under GRH; and for every even n outside the classes n ≡ 0, 1440, 1584, 3024 (mod 3960), which **remain open**. | paper proof + computer checks ([code/](code/)) |

## Review status (honest scope)

- Two independent fresh-context referees (Fable; Gemini 4 Neon): **OVERALL CORRECT WITH FIXES**, nothing fatal;
  all fixes applied ([reviews/](reviews/)).
- Paper only: Theorems B and C and the use of Ikeda's isospectrality criterion. Only Theorem A's core identity is in Lean.
- To be re-checked against the source: the Bach–Sorenson (1996) bound used for the GRH statement; bibliographic
  details of the published Álzaga–Lauret paper.
- Recency check (28 Nov 2026): the published Álzaga–Lauret version still lists n = 144 and 935 as open; no arXiv,
  Zenodo or GitHub claims found.
- Not yet done: Astra review, full novelty check.

## Lean

`lean/Staircase.lean` (with `lean/Axioms.lean`) is checked with `lake env lean` inside a formal-conjectures checkout
pinned to Lean v4.33.1 / Mathlib 0df444a; the axiom output is in `lean/AXIOMS-LOG.txt`.

## Credits and disclosure

The conjecture, Question 4.10, the reduction to lens pairs of small order, and Ikeda's criterion are due to the
cited authors. The text and code were written by Claude Code agents directed by the author, who is responsible for
the work; the referees (Fable, Gemini 4 Neon) are AI models.

License: Apache-2.0.
