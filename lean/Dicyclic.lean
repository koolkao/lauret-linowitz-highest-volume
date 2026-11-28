import Mathlib

/-!
# Algebraic core of the dicyclic case of the cyclic reduction lemma (NOTE.md, Lemma 6.3(c))

For the dicyclic group Q_{4m} = `QuaternionGroup m` acting freely and orthogonally on S^{N−1}, every element off the
cyclic subgroup ⟨a 1⟩ has order 4 and squares to the central involution `a m`, which acts by −1. Hence its matrix M
satisfies M * M = −1, and then

  det(1 − X·M) = (1 + X²)^(N/2)       (`det_one_sub_X_smul_of_sq_neg_one`),

independently of M. So in Ikeda's sum Σ_γ det(1 − zρ(γ))^{−1} the 2m elements off ⟨a 1⟩ contribute the same rational
function 2m/(1 + z²)^(N/2) for every such representation of the given dimension (`xa_detPoly`); only the cyclic part
depends on ρ. This is the step that reduces isospectrality of Q_{4m} space forms to that of the cyclic quotients.
Only the determinant part (R2) of Lemma 6.3(c) is formalized. Not formalized: trace 0 (R1; it is the X-coefficient
of the result), the automorphism a ↦ a^u (R3), Ikeda's criterion, freeness ⇒ ρ(a m) = −1, isometry classification.
Built with Lean v4.33.1 / Mathlib 0df444a (the pinned Left to Solve environment).
-/

open Polynomial Matrix

namespace Dicyclic

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- `detPoly M = det(1 − X • M)` in `ℝ[X]`. -/
noncomputable def detPoly (M : Matrix ι ι ℝ) : ℝ[X] := (1 - (X : ℝ[X]) • M.map C).det

theorem prime_X_sq_add_one : Prime (X ^ 2 + 1 : ℝ[X]) := by
  apply Irreducible.prime
  apply Polynomial.irreducible_of_degree_le_three_of_not_isRoot
  · have : (X ^ 2 + 1 : ℝ[X]).natDegree = 2 := by
      rw [natDegree_add_eq_left_of_natDegree_lt] <;> simp
    simp [this]
  · intro x hx
    simp only [IsRoot, eval_add, eval_pow, eval_X, eval_one] at hx
    nlinarith [sq_nonneg x]

theorem natDegree_X_sq_add_one_pow (j : ℕ) : ((X ^ 2 + 1 : ℝ[X]) ^ j).natDegree = 2 * j := by
  have h : (X ^ 2 + 1 : ℝ[X]).natDegree = 2 := by
    rw [natDegree_add_eq_left_of_natDegree_lt] <;> simp
  rw [natDegree_pow, h, mul_comm]

/-- The key factorization (1 − X M)(1 + X M) = (1 + X²)·1 when M² = −1. -/
theorem mul_conj (M : Matrix ι ι ℝ) (hM : M * M = -1) :
    (1 - (X : ℝ[X]) • M.map C) * (1 + (X : ℝ[X]) • M.map C) = (X ^ 2 + 1 : ℝ[X]) • (1 : Matrix ι ι ℝ[X]) := by
  have hM' : M.map C * M.map C = -1 := by
    have := congrArg (fun A => A.map (C : ℝ → ℝ[X])) hM
    simpa [Matrix.map_mul, Matrix.map_neg, Matrix.map_one] using this
  set B := (X : ℝ[X]) • M.map C with hB
  have h1 : (1 - B) * (1 + B) = 1 - B * B := by noncomm_ring
  have h2 : B * B = (X ^ 2 : ℝ[X]) • (M.map C * M.map C) := by
    rw [hB, smul_mul_smul_comm, sq]
  rw [h1, h2, hM', smul_neg, sub_neg_eq_add, add_smul, one_smul, add_comm]

/-- `detPoly M ∣ (X² + 1)^N`. -/
theorem detPoly_dvd (M : Matrix ι ι ℝ) (hM : M * M = -1) :
    detPoly M ∣ (X ^ 2 + 1 : ℝ[X]) ^ Fintype.card ι := by
  refine ⟨(1 + (X : ℝ[X]) • M.map C).det, ?_⟩
  rw [detPoly, ← Matrix.det_mul, mul_conj M hM, Matrix.det_smul, Matrix.det_one, mul_one]

theorem detPoly_eval_zero (M : Matrix ι ι ℝ) : (detPoly M).eval 0 = 1 := by
  rw [detPoly, ← Polynomial.coe_evalRingHom, RingHom.map_det]
  have : (RingHom.mapMatrix (evalRingHom (0 : ℝ))) (1 - (X : ℝ[X]) • M.map C) = 1 := by
    ext i j
    simp [Matrix.one_apply]
    split_ifs <;> simp
  rw [this, Matrix.det_one]

/-- `det(1 + X M)` is `detPoly M` with `X ↦ −X`. -/
theorem detPoly_neg (M : Matrix ι ι ℝ) :
    (detPoly M).comp (-X) = (1 + (X : ℝ[X]) • M.map C).det := by
  change (Polynomial.compRingHom (-X : ℝ[X])) (detPoly M) = _
  rw [detPoly, RingHom.map_det]
  congr 1
  ext i j
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply,
    smul_eq_mul, Matrix.one_apply, Polynomial.coe_compRingHom_apply]
  split_ifs <;> simp

theorem X_sq_add_one_pow_comp_neg (j : ℕ) : ((X ^ 2 + 1 : ℝ[X]) ^ j).comp (-X) = (X ^ 2 + 1) ^ j := by
  simp [pow_comp]

/-- **Main lemma.** If M² = −1 (real N×N), then N = 2j and det(1 − X M) = (1 + X²)^j. -/
theorem det_one_sub_X_smul_of_sq_neg_one (M : Matrix ι ι ℝ) (hM : M * M = -1) :
    ∃ j, Fintype.card ι = 2 * j ∧ detPoly M = (X ^ 2 + 1 : ℝ[X]) ^ j := by
  obtain ⟨j, -, hj⟩ := (dvd_prime_pow prime_X_sq_add_one _).1 (detPoly_dvd M hM)
  obtain ⟨u, hu⟩ := hj.symm
  -- hu : (X²+1)^j * u = detPoly M ; u is a unit, i.e. a nonzero constant; evaluate at 0
  have hu0 : ((X ^ 2 + 1 : ℝ[X]) ^ j * (u : ℝ[X])).eval 0 = 1 := by rw [hu, detPoly_eval_zero]
  obtain ⟨c, hc0, hc⟩ := Polynomial.isUnit_iff.1 u.isUnit
  rw [← hc] at hu0
  simp at hu0
  have hp : detPoly M = (X ^ 2 + 1 : ℝ[X]) ^ j := by
    rw [← hu, ← hc, hu0, C_1, mul_one]
  refine ⟨j, ?_, hp⟩
  -- the cofactor det(1 + X M) is detPoly M ∘ (−X) = (X²+1)^j, so (X²+1)^(2j) = (X²+1)^N
  have hprod : detPoly M * (1 + (X : ℝ[X]) • M.map C).det = (X ^ 2 + 1 : ℝ[X]) ^ Fintype.card ι := by
    rw [detPoly, ← Matrix.det_mul, mul_conj M hM, Matrix.det_smul, Matrix.det_one, mul_one]
  rw [← detPoly_neg, hp, X_sq_add_one_pow_comp_neg, ← pow_add] at hprod
  have := congrArg natDegree hprod
  rw [natDegree_X_sq_add_one_pow, natDegree_X_sq_add_one_pow] at this
  omega

/-- **Dicyclic corollary.** Let ρ be a real representation of `QuaternionGroup m` in which the central involution
`a m` acts by −1 (true for every fixed-point-free representation). Then every element `xa i` off the cyclic subgroup
has det(1 − X ρ(xa i)) = (1 + X²)^j with 2j = N, the same for all i and all such ρ of dimension N. -/
theorem xa_detPoly {m : ℕ} (ρ : QuaternionGroup m →* Matrix ι ι ℝ)
    (hρ : ρ (QuaternionGroup.a (m : ZMod (2 * m))) = -1) (i : ZMod (2 * m)) :
    ∃ j, Fintype.card ι = 2 * j ∧ detPoly (ρ (QuaternionGroup.xa i)) = (X ^ 2 + 1 : ℝ[X]) ^ j := by
  apply det_one_sub_X_smul_of_sq_neg_one
  rw [← map_mul, ← sq, QuaternionGroup.xa_sq, hρ]

end Dicyclic
