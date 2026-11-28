**Q2 (proof): the claim is true, and the proof is archimedean positivity in the identity embedding.**

Since Ψ is irreducible, Ψ ∣ T(a) iff T(a)(c_1) = 0. The Galois element σ_h sends c_g to c_{hg}, so

T(a)(c_1) = Σ_{h∈G} Π_g (c_1 − c_{hg})^{a_g}.

In the embedding ξ = e^{2πi/q}, c_1 = 2cos(2π/q) is the strictly largest conjugate, so c_1 − c_j > 0 for every j ≠ 1 in G. Explicitly, c_1 − c_j = 4 sin(π(j+1)/q) sin(π(j−1)/q) > 0 for 2 ≤ j ≤ k.

Hence each term is either 0 (when a_{h^{-1}} > 0, because of the factor c_1 − c_1) or strictly positive (when a_{h^{-1}} = 0). Because min a = 0, at least one h gives a positive term, so T(a)(c_1) > 0. ∎

On the lens-space side this is the statement that all leading Laurent coefficients have the same argument. Using (ξ − ξ^j)(ξ − ξ^{−j}) = ξ(c_1 − c_j), the term of Ikeda's sum with pole order max N at z = ξ has leading coefficient

(1 − ξ²) / [ ξ^{n−N}(ξ − ξ^{−1})^{N} ] × (positive real), with N = max N and n = ΣN_g.

The phase is the same for every such term, so nothing cancels.

The q-adic route fails because the residues Π(g² − h²)^{a_g} mod q have no sign structure and their sum can vanish mod q. That only pushes the valuation up; it cannot show the sum is nonzero.

**Q1 (is it known):** I do not know of a place where it is stated in this form, and I have not searched the literature for this answer. The "same argument, so no cancellation" pole analysis is the standard device in Ikeda's generating-function papers, so I would expect it to be implicit there. Given the three-line proof, I would cite it as an elementary lemma, not as a new result.

**Q3 (no pairs with |a| ≡ 1 mod k):** I have no proof. Three observations that may help:

1. **What T(a) encodes.** Since Tr(Π_{i≤j} c_{g_i}) = q·#{ε ∈ {±1}^j : Σ ε_i g_i ≡ 0 mod q} − 2^j, T(a) is equivalent to the numbers Z_j(a), j ≤ |a|. Here Z_j(a) counts pairs (size-j sub-multiset of a, sign vector) with zero signed sum mod q.
   - For small j these counts are mostly zero or forced, which is why 2 ≤ |a| < k has many coincidences.
   - For example, every a = δ_g + δ_{g'} with g ≠ g' gives T = kt² + 2t − 2. This is Ikeda's n = k − 2 family.
   - For |a| > k there are |a| − 1 nontrivial coefficients against about |a|^{k−1}/k! orbits, with coefficient sizes growing, so accidental coincidences should be rare and the q = 23, |a| = 11 pair looks sporadic.

2. **An invariant in class 0 that is absent in class 1.** With 𝔭 the prime above q, Π(2 − c_g)^{a_g} has 𝔭-valuation |a|, and the different of K is 𝔭^{k−1}.
   - If |a| = mk, then T(a)(2)/q^m mod q is k times the leading digit, so T determines Π g^{2a_g} mod q, which is rotation-invariant.
   - If |a| = mk + 1, the trace has an extra factor of q and its residue depends on a digit k places deeper, so there is no such simple invariant.
   - So class 1 is not more constrained by this mechanism; if anything it is less. I do not see a q-adic reason for rigidity there.

3. **A control worth running.** Your data as stated does not separate "class 1 is special" from "pairs essentially stop once |a| > k". Do pairs exist with |a| > k in classes 2..k−1? If not, the real phenomenon is rigidity for |a| > k with one sporadic exception at |a| = k, and the class-1 statement is a corollary. In that case the only small member of class 1 is |a| = 1, which is trivially rigid.

If classes 2..k−1 do have pairs beyond k, the natural next step is to compare the second-order invariants. The t^{|a|−2} coefficient already fixes Σ a_g², via Tr((2 − c_g)(2 − c_{g'})) = 2q + q·[g = g'].
