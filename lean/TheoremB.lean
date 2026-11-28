import Mathlib

/-!
# Arithmetic core of Theorem B (NOTE.md §3(c)): order bound for Type I groups in dimensions ≡ 1 (mod 4)

* `two_ord_add_one_le`: if ℓ is an odd prime and u ∈ (ZMod ℓ)ˣ has odd order o, then 2o + 1 ≤ ℓ.
* `order_bound`: if ℓ ∣ m, 2p + 1 ≤ ℓ, p² ≤ n' and m, n' > 0, then (2p+1)p² ≤ m n'.
-/

namespace TheoremB

theorem two_ord_add_one_le (ℓ : ℕ) [hℓ : Fact ℓ.Prime] (h2 : ℓ ≠ 2) (u : (ZMod ℓ)ˣ)
    (hodd : Odd (orderOf u)) : 2 * orderOf u + 1 ≤ ℓ := by
  have hdvd : orderOf u ∣ ℓ - 1 := ZMod.orderOf_units_dvd_card_sub_one u
  have hℓodd : Odd ℓ := hℓ.out.odd_of_ne_two h2
  have h2dvd : 2 ∣ ℓ - 1 := by
    obtain ⟨k, hk⟩ := hℓodd
    exact ⟨k, by omega⟩
  have hcop : Nat.Coprime 2 (orderOf u) := (Nat.coprime_two_left).mpr hodd
  have h2o : 2 * orderOf u ∣ ℓ - 1 := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop h2dvd hdvd
  have hpos : 0 < ℓ - 1 := by have := hℓ.out.two_le; omega
  have := Nat.le_of_dvd hpos h2o
  omega

theorem order_bound (p ℓ m n' : ℕ) (hℓm : ℓ ∣ m) (hm : 0 < m) (hℓ : 2 * p + 1 ≤ ℓ)
    (hn : p ^ 2 ≤ n') : (2 * p + 1) * p ^ 2 ≤ m * n' := by
  have : ℓ ≤ m := Nat.le_of_dvd hm hℓm
  calc (2 * p + 1) * p ^ 2 ≤ m * p ^ 2 := Nat.mul_le_mul_right _ (le_trans hℓ this)
    _ ≤ m * n' := Nat.mul_le_mul_left _ hn

end TheoremB
