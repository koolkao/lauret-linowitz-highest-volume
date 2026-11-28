import Mathlib

/-!
# Elementary cores of Lemma 5.3 and Proposition 5.6 (NOTE.md §5.1, v0.3.0)

* `PoleOrder.cos_gap`: for 1 < u and 2u ≤ q, cos(2πu/q) < cos(2π/q) (so c_1 = 2cos(2π/q) is the largest c_u).
* `PoleOrder.term_nonneg`, `PoleOrder.term_pos`, `PoleOrder.sum_pos`: if c i₀ > c g for all g ≠ i₀, then each term
  ∏_g (c i₀ − c g)^(e h g) is ≥ 0, it is > 0 when e h i₀ = 0, so the sum over h is > 0 as soon as some e h i₀ = 0
  (Lemma 5.3: T_q(a)(c_1) > 0 when min a = 0).
* `PoleOrder.quad_rigid`: in a domain, x + y = x' + y' and x y = x' y' imply x = x' or x = y'
  (Proposition 5.6, with x = P, y = sP, x' = P', y' = sP').
Not formalized: Ikeda's criterion, level separation, the trace expansion, unique factorization in K[t].
-/

namespace PoleOrder

open Real

theorem cos_gap (q u : ℕ) (hq : 0 < q) (hu : 1 < u) (h2u : 2 * u ≤ q) :
    cos (2 * π * u / q) < cos (2 * π / q) := by
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have hur : (1 : ℝ) < u := by exact_mod_cast hu
  have h2ur : 2 * (u : ℝ) ≤ q := by exact_mod_cast h2u
  apply Real.cos_lt_cos_of_nonneg_of_le_pi
  · positivity
  · rw [div_le_iff₀ hqr]; nlinarith [Real.pi_pos]
  · rw [div_lt_div_iff_of_pos_right hqr]; nlinarith [Real.pi_pos]

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]

theorem term_nonneg (c : ι → ℝ) (i₀ : ι) (hc : ∀ g, g ≠ i₀ → c g < c i₀) (e : ι → ℕ) :
    0 ≤ ∏ g, (c i₀ - c g) ^ e g := by
  apply Finset.prod_nonneg
  intro g _
  apply pow_nonneg
  by_cases hg : g = i₀
  · subst hg; simp
  · linarith [hc g hg]

theorem term_pos (c : ι → ℝ) (i₀ : ι) (hc : ∀ g, g ≠ i₀ → c g < c i₀) (e : ι → ℕ) (he : e i₀ = 0) :
    0 < ∏ g, (c i₀ - c g) ^ e g := by
  apply Finset.prod_pos
  intro g _
  by_cases hg : g = i₀
  · subst hg; simp [he]
  · exact pow_pos (by linarith [hc g hg]) _

theorem sum_pos (c : ι → ℝ) (i₀ : ι) (hc : ∀ g, g ≠ i₀ → c g < c i₀) (e : κ → ι → ℕ)
    (h0 : ∃ h, e h i₀ = 0) : 0 < ∑ h, ∏ g, (c i₀ - c g) ^ e h g := by
  obtain ⟨h, hh⟩ := h0
  apply Finset.sum_pos' (fun j _ => term_nonneg c i₀ hc (e j))
  exact ⟨h, Finset.mem_univ _, term_pos c i₀ hc (e h) hh⟩

theorem quad_rigid {R : Type*} [CommRing R] [IsDomain R] (x y x' y' : R)
    (hs : x + y = x' + y') (hp : x * y = x' * y') : x = x' ∨ x = y' := by
  have h : (x - x') * (x - y') = 0 := by
    have : (x - x') * (x - y') = x * x - x * (x' + y') + x' * y' := by ring
    rw [this, ← hs, ← hp]; ring
  rcases mul_eq_zero.mp h with h | h
  · left; exact sub_eq_zero.mp h
  · right; exact sub_eq_zero.mp h

end PoleOrder
