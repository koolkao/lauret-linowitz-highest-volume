import Mathlib

/-!
# Arithmetic core of Lemma 6.3(a) (cyclic reduction for Type I groups), NOTE.md §6

* `units_pm_one_*`: for g ∈ {1,2,3,4,6}, every unit of ZMod g is ±1.
* `crt_lift`: if u ≡ 1 (mod gcd d M) then some t has t ≡ 1 (mod d) and t ≡ u (mod M).
* `coprime_lift`: if t ≡ u (mod M), gcd(u, M) = 1 and every prime factor of N divides M, then gcd(t, N) = 1.
* `order_not_dvd`: if d ∣ N, 0 < N and d ∤ j, then N / gcd j N does not divide N / d
  (elements A^i B^j with d ∤ j have order not dividing exp Z).
-/

namespace TypeIArith

theorem units_pm_one_1 : ∀ x : (ZMod 1)ˣ, x = 1 ∨ x = -1 := by decide
theorem units_pm_one_2 : ∀ x : (ZMod 2)ˣ, x = 1 ∨ x = -1 := by decide
theorem units_pm_one_3 : ∀ x : (ZMod 3)ˣ, x = 1 ∨ x = -1 := by decide
theorem units_pm_one_4 : ∀ x : (ZMod 4)ˣ, x = 1 ∨ x = -1 := by decide
theorem units_pm_one_6 : ∀ x : (ZMod 6)ˣ, x = 1 ∨ x = -1 := by decide

theorem crt_lift (d M u : ℕ) (h : u ≡ 1 [MOD Nat.gcd d M]) :
    ∃ t, t ≡ 1 [MOD d] ∧ t ≡ u [MOD M] := by
  obtain ⟨t, ht⟩ := Nat.chineseRemainder' (n := d) (m := M) (a := 1) (b := u) h.symm
  exact ⟨t, ht.1, ht.2⟩

theorem coprime_lift (t u M N : ℕ) (htu : t ≡ u [MOD M]) (hu : Nat.Coprime u M)
    (hp : ∀ p, p.Prime → p ∣ N → p ∣ M) : Nat.Coprime t N := by
  have htM : Nat.gcd t M = 1 := by rw [htu.gcd_eq]; exact hu
  apply Nat.coprime_of_dvd
  intro p pp hpt hpN
  have h1 := Nat.dvd_gcd hpt (hp p pp hpN)
  rw [htM] at h1
  exact pp.one_lt.ne' (Nat.dvd_one.mp h1)

theorem order_not_dvd (d N j : ℕ) (hN : 0 < N) (hd : d ∣ N) (hj : ¬ d ∣ j) :
    ¬ (N / Nat.gcd j N) ∣ (N / d) := by
  have hg : Nat.gcd j N ∣ N := Nat.gcd_dvd_right j N
  have hgpos : 0 < Nat.gcd j N := Nat.gcd_pos_of_pos_right j hN
  rintro ⟨c, hc⟩
  have h1 : N = d * (N / d) := (Nat.mul_div_cancel' hd).symm
  have h2 : N = Nat.gcd j N * (N / Nat.gcd j N) := (Nat.mul_div_cancel' hg).symm
  have hpos : 0 < N / Nat.gcd j N := Nat.div_pos (Nat.le_of_dvd hN hg) hgpos
  have h3 : Nat.gcd j N * (N / Nat.gcd j N) = (d * c) * (N / Nat.gcd j N) := by
    rw [← h2]
    calc N = d * (N / d) := h1
      _ = d * ((N / Nat.gcd j N) * c) := by rw [hc]
      _ = (d * c) * (N / Nat.gcd j N) := by ring
  have hgdc : Nat.gcd j N = d * c := Nat.eq_of_mul_eq_mul_right hpos h3
  exact hj (dvd_trans ⟨c, hgdc⟩ (Nat.gcd_dvd_left j N))

end TypeIArith
