import Mathlib

/-!
# Staircase identity behind Theorem A (isospectral lens spaces in every residue class ≠ 0, −1)

Let `q` be a prime (here: any `q > 1` with a primitive `q`-th root of unity `ζ`), `c v = ζ^v + ζ^{-v}`.
For a lens space of order `q`, Ikeda's isospectrality criterion (after clearing the common factor `Ψ(t)^R`)
compares the polynomials `T(a) = ∑_{u=1}^{q-1} ∏_g (t - c(u g))^{a g}` (see `pp/main.md`, (1.1)).
For the staircase deficits `a_x = j δ₁ + δ_x`, `T(a_x) = ∑_u (t - c u)^j (t - c (u x))`.
We prove `T(a_x) = T(a_y)` whenever `j < x`, `j < y` and `2x, 2y < q`.
-/

open Polynomial Finset

namespace Staircase

/-- `c ζ v = ζ^v + ζ^{-v}`. -/
noncomputable def c (ζ : ℂ) (v : ℤ) : ℂ := ζ ^ v + ζ ^ (-v)

variable {q : ℕ} {ζ : ℂ}

lemma sum_Ico_pow (hζ : IsPrimitiveRoot ζ q) (hq : 1 < q) (e : ℤ) (he : ¬ (q : ℤ) ∣ e) :
    ∑ u ∈ Ico 1 q, ζ ^ ((u : ℤ) * e) = -1 := by
  set w := ζ ^ e with hwdef
  have hw1 : w ≠ 1 := fun h => he ((hζ.zpow_eq_one_iff_dvd e).1 h)
  have hwq : w ^ q = 1 := by
    rw [hwdef, ← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul, zpow_natCast, hζ.pow_eq_one, one_zpow]
  have hgeom : ∑ u ∈ range q, w ^ u = 0 := by
    rw [geom_sum_eq hw1, hwq, sub_self, zero_div]
  have hsplit : ∑ u ∈ range q, w ^ u = 1 + ∑ u ∈ Ico 1 q, w ^ u := by
    rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot (by omega)]
    simp
  have h2 : ∀ u : ℕ, ζ ^ ((u : ℤ) * e) = w ^ u := by
    intro u
    rw [hwdef, ← zpow_natCast, ← zpow_mul, mul_comm]
  simp_rw [h2]
  linear_combination hgeom - hsplit

/-- `(c ζ u)^i * c ζ (u x)` expanded into powers of `ζ`. -/
lemma pow_mul_c (hz : ζ ≠ 0) (u : ℤ) (i : ℕ) (x : ℤ) :
    c ζ u ^ i * c ζ (u * x) =
      ∑ r ∈ range (i + 1), (i.choose r : ℂ) *
        (ζ ^ (u * (2 * (r : ℤ) - i + x)) + ζ ^ (u * (2 * (r : ℤ) - i - x))) := by
  unfold c
  rw [add_pow, sum_mul]
  refine sum_congr rfl fun r hr => ?_
  have hri : r ≤ i := Nat.lt_succ_iff.mp (mem_range.mp hr)
  have e1 : (ζ ^ u) ^ r * (ζ ^ (-u)) ^ (i - r) = ζ ^ (u * (2 * (r : ℤ) - i)) := by
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_mul, ← zpow_mul, ← zpow_add₀ hz]
    congr 1
    push_cast [Nat.cast_sub hri]
    ring
  rw [e1]
  have e2 : ζ ^ (u * (2 * (r : ℤ) - i)) * (ζ ^ (u * x) + ζ ^ (-(u * x))) =
      ζ ^ (u * (2 * (r : ℤ) - i + x)) + ζ ^ (u * (2 * (r : ℤ) - i - x)) := by
    rw [mul_add, ← zpow_add₀ hz, ← zpow_add₀ hz]
    congr 2 <;> ring
  rw [← e2]
  ring

/-- The key trace computation (Lemma 2.1 of the note): for `i < x` and `2x < q`,
`∑_{u=1}^{q-1} (c u)^i c(u x)` does not depend on `x`. -/
lemma sum_pow_mul_c (hζ : IsPrimitiveRoot ζ q) (hq : 1 < q) (i x : ℕ) (hix : i < x) (hxq : 2 * x < q) :
    ∑ u ∈ Ico 1 q, c ζ u ^ i * c ζ ((u : ℤ) * x) = -2 * 2 ^ i := by
  have hz : ζ ≠ 0 := hζ.ne_zero (by omega)
  simp_rw [pow_mul_c hz]
  rw [sum_comm]
  have hnd : ∀ r ∈ range (i + 1), ∀ s : ℤ, (s = 1 ∨ s = -1) →
      ¬ (q : ℤ) ∣ (2 * (r : ℤ) - i + s * x) := by
    intro r hr s hs hdvd
    have hri : r ≤ i := Nat.lt_succ_iff.mp (mem_range.mp hr)
    have habs : |2 * (r : ℤ) - i + s * x| < q := by
      rcases hs with rfl | rfl <;> rw [abs_lt] <;> constructor <;> omega
    have h0 := Int.eq_zero_of_abs_lt_dvd hdvd habs
    rcases hs with rfl | rfl <;> omega
  have key : ∀ r ∈ range (i + 1),
      ∑ u ∈ Ico 1 q, (i.choose r : ℂ) *
        (ζ ^ ((u : ℤ) * (2 * (r : ℤ) - i + x)) + ζ ^ ((u : ℤ) * (2 * (r : ℤ) - i - x)))
        = (i.choose r : ℂ) * (-2) := by
    intro r hr
    rw [← mul_sum, sum_add_distrib]
    have h1 := sum_Ico_pow hζ hq (2 * (r : ℤ) - i + x) (by simpa using hnd r hr 1 (Or.inl rfl))
    have h2 := sum_Ico_pow hζ hq (2 * (r : ℤ) - i - x)
      (by simpa [sub_eq_add_neg] using hnd r hr (-1) (Or.inr rfl))
    rw [h1, h2]
    ring
  rw [sum_congr rfl key, ← sum_mul]
  have hb : ∑ r ∈ range (i + 1), (i.choose r : ℂ) = 2 ^ i := by
    exact_mod_cast Nat.sum_range_choose i
  rw [hb]
  ring

/-- **Staircase identity.** For `j < x, y` with `2x, 2y < q`, the staircase lens spaces have the same Ikeda
polynomial: `∑_u (t - c u)^j (t - c(u x)) = ∑_u (t - c u)^j (t - c(u y))`. -/
theorem staircase (hζ : IsPrimitiveRoot ζ q) (hq : 1 < q) (j x y : ℕ) (hx : j < x) (hy : j < y)
    (hxq : 2 * x < q) (hyq : 2 * y < q) :
    ∑ u ∈ Ico 1 q, (X - C (c ζ u)) ^ j * (X - C (c ζ ((u : ℤ) * x))) =
      ∑ u ∈ Ico 1 q, (X - C (c ζ u)) ^ j * (X - C (c ζ ((u : ℤ) * y))) := by
  apply Polynomial.funext
  intro t
  simp only [eval_finsetSum, eval_mul, eval_pow, eval_sub, eval_X, eval_C]
  rw [← sub_eq_zero, ← sum_sub_distrib]
  have hexp : ∀ u ∈ Ico 1 q,
      (t - c ζ u) ^ j * (t - c ζ ((u : ℤ) * x)) - (t - c ζ u) ^ j * (t - c ζ ((u : ℤ) * y)) =
        ∑ i ∈ range (j + 1), t ^ i * (j.choose i : ℂ) * (-1) ^ (j - i) *
          (c ζ u ^ (j - i) * c ζ ((u : ℤ) * y) - c ζ u ^ (j - i) * c ζ ((u : ℤ) * x)) := by
    intro u _
    rw [sub_eq_add_neg t (c ζ u), add_pow, ← mul_sub, sum_mul]
    refine sum_congr rfl fun i _ => ?_
    rw [neg_pow]
    ring
  rw [sum_congr rfl hexp, sum_comm]
  refine sum_eq_zero fun i hi => ?_
  have hij : j - i ≤ j := Nat.sub_le j i
  rw [← mul_sum, sum_sub_distrib, sum_pow_mul_c hζ hq (j - i) y (by omega) hyq,
    sum_pow_mul_c hζ hq (j - i) x (by omega) hxq]
  ring

end Staircase
