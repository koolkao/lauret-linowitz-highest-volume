**Result:** Task 1 (h = 2) is proved below. For Task 2 I have no proof that residue 1 is forbidden, only two necessary conditions that hold for every h and a heuristic. Nothing here was machine-checked.

## 1. The case h = 2 (proved)

**Lemma A (any H).** If T_H(a) = T_H(a′), then a and a′ have the same sum on every coset O of H: b_O := Σ_{g∈O} a_g = b′_O.

*Proof.* The t^{n−1} coefficient of T_H(P_a) is −Σ_g a_g·Tr_{K/K^H}(c_g) = −Σ_O b_O τ_O, where τ_O = Σ_{g∈O} c_g. The c_g (g ∈ G) are linearly independent over Q, because ξ, …, ξ^{q−1} is a Q-basis of Q(ξ). The τ_O are sums over disjoint sets of the c_g, so they are independent too, and b_O = b′_O. ∎

**Corollary.** N_H(P_a) = Π_{s∈H} sP_a = Π_O Q_O^{b_O}, with Q_O = Π_{g∈O}(t − c_g). So N_H(P_a) = N_H(P_{a′}).

**Theorem (h = 2).** If P + sP = P′ + sP′, then P′ ∈ {P, sP}.

*Proof.* Substituting P′ + sP′ = P + sP gives the identity

(P − P′)(P − sP′) = P² − P(P + sP) + P′·sP′ = N(P′) − N(P).

By the corollary the right side is 0. K[t] is a domain, so P = P′ or P = sP′, and the latter means P′ = sP. ∎

Equivalently, P and P′ are both roots of X² − T(P)X + N(P). The proof uses neither real-rootedness nor distinctness of the roots, and equal degree is forced by the hypothesis. This explains why your search found nothing at h = 2.

## 2. General h: what is proved

**(a) Why h ≥ 3 is not rigid.** Let Φ_a(X) = Π_{s∈H}(X − sP_a) ∈ K^H[t][X]. Lemma A fixes the coefficients e_1 and e_h of Φ_a, so a collision satisfies

Π_{s∈H}(P′ − sP) = Σ_{i=2}^{h−1} (−1)^{i+1} (e_i − e′_i) P′^{h−i}.

The h − 2 intermediate symmetric functions are unconstrained. A degree count gives no contradiction: deg(e_i − e′_i) ≤ in − 2, against a left side of degree ≤ h(n−1). So no argument of the Section 1 type survives for h ≥ 3.

**(b) Mod-λ criterion.** Let λ be the prime above q and π = 2 − c_1. Substitute t = 2 − πu, which is an invertible change of variable over K. Then

sP_a = (−π)^n Π_g (u − (2 − c_{sg})/π)^{a_g} ≡ (−π)^n Π_g (u − s²g²)^{a_g} (mod λ).

Write Π_g (u − g²)^{a_g} = Σ_j (−1)^j ε_j(a) u^{n−j} in F_q[u]. The values s² for s ∈ H are exactly μ_h ⊂ F_q^*, and Σ_{ζ∈μ_h} ζ^j equals h if h | j and 0 otherwise. Since h is invertible mod q:

> T_H(a) = T_H(a′) ⟹ ε_j(a) = ε_j(a′) in F_q for every j ≡ 0 (mod h), j ≤ n.

Here ε_j is the j-th elementary symmetric function of the multiset {g²}^a ⊂ F_q. This is a cheap pre-filter for the search.

**(c) The condition in (b) does not depend on n mod h.** It imposes ⌊n/h⌋ leading-order constraints and none when n < h. That fits the fact that your smallest collisions sit at |a| = 2, …, h−1. It does not separate residue 1 from residue 2.

## 3. What is heuristic

- **No mechanism can forbid residues 0 and 1 together.** The q = 23, h = 11, |a| = 11 collision is a genuine residue-0 example. A proof for residue 1 must therefore use something that fails at residue 0, and I do not have such a property.
- **The trivial base cases explain only part of the data.** At |a| = 0 and 1 there are no collisions, since Lemma A pins the coset and so a′ lies in the H-orbit of a. If every collision were an H-invariant lift (a + f, a′ + f) of one with |a| < h, residues 0 and 1 would be excluded. That is false in general: q = 17, h = 4 has primitive collisions at |a| = 6, and q = 23 is the residue-0 exception. I can give no proof that primitive collisions avoid residue 1.
- **Grading picture (not a proof).** K_λ/K^H_λ is tame and totally ramified of degree h, and T_H keeps only the ϖ-grade ≡ 0 (mod h). Grade j of the u-expansion involves ε_j at leading order plus corrections from the higher terms of (2 − c_g)/π = g²(1 + O(π)). Collisions need the non-leading grades to cancel through those corrections. I could not turn this into a residue-1 obstruction.

The natural next step is to push (b) to second order in π. The quantity to compute is the O(π) correction to (2 − c_g)/π ≡ g², then the resulting constraint on ε_j for j ≡ 1 (mod h). If that constraint is linear in a, like Lemma A, it might be the invariant that separates residue 1.
