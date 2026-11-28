**Verdict:** I could not prove the h = 3 claim in general. What follows is a rigorous reduction, a complete proof for degree |a| = 2 at every q, and a precise statement of the missing input.

## Proved

**1. No argument from Galois theory plus (A) alone can work.** In a cyclic cubic extension, equal trace and norm do not force conjugacy. Your identity ∏(P′ − sP) = E·P′ is exactly this: e₁ and e₃ agree and nothing formal controls e₂. A proof has to use the Chebyshev relations.

**2. Linearisation (exact reformulation).** Write a as a multiset A = {g₁,…,g_D} in F_q^*/±1, and let μ₆ ⊂ F_q^* (this is ±H). From c_g c_h = c_{g+h} + c_{g−h}:

- e_j(c_A) = Σ_{|I|=j} Σ_{signs mod ±} c_{Σ ε_i g_i}, with c₀ = 2.
- Tr_H c_σ is the period η of the class of σ in F_q^*/μ₆, and the periods are linearly independent with Σ η_C = −1.
- Comparing total counts forces the number of zero sums to agree too.

So T_H(a) = T_H(a′) holds iff, for every j, the multiset S_j(A) of signed j-subset sums, read in F_q/μ₆, equals S_j(A′). The claim becomes: this forces A′ = λA with λ ∈ μ₆.

**3. Collisions are linear-algebraic.** S₁ gives g′_i = ω_i g_i with ω_i ∈ μ₆. Each matched pair in S_j is a homogeneous linear equation Σ_{I} ε_i g_i = ζ Σ_{I′} ε′_i ω_i g_i with ζ ∈ μ₆. Fixing the combinatorial data (the ω_i, the matchings, the ζ's) gives a matrix M over Z[ζ₆], and a collision is a kernel vector of M mod π (π | q) that is nondegenerate. Degeneracy (some g_i = 0, or A′ = λA) is a finite union of proper subspaces.

**4. Finiteness in q for each D.** Minors of M have norm at most (4D)^D by Hadamard, since entries have absolute value ≤ 2. For q > (4D)^D the kernel mod π is the reduction of the characteristic-0 kernel. Hence for fixed D, either

- the characteristic-0 statement C_D fails (some z ∈ Q(ζ₆)^D is a nondegenerate solution), giving collisions for all large q; or
- C_D holds, and collisions are possible only for q ≤ (4D)^D.

**5. Degree 2, all q.** Normalise A = {1, g}, A′ = {1, ωg} with ω ≠ ±1. The S₂ condition is 1 + ωg = ζ(1 + g), 1 − ωg = ζ′(1 − g). Eliminating g gives

2ζζ′ + 2ω = (ζ + ζ′)(1 + ω) in Z[ζ₆].

I enumerated all (ω, ζ, ζ′) exactly in Eisenstein integers:

- The only characteristic-0 solutions have g ∈ μ₁₂, i.e. g² ∈ μ₆, which is the degenerate case A′ = λA.
- Every nonzero value of the left side minus the right has norm divisible only by primes in {2, 3, 5, 7}.
- At q = 7, H = G, so there is nothing to prove.

So for |a| = 2 and h = 3 the claim holds for every q. A direct brute force over q < 400 agrees. The script is at `/tmp/f3chk/d2.py` (temporary, not in the repo).

## Heuristic, not proved

**6. Why h = 3 may differ from h = 4, 5.** μ₂ₕ is the full unit group of an imaginary quadratic order exactly for h = 1, 2, 3, which matches your data. For h = 3 the matrix M lives over Z[ζ₆], with F_q = Z[ζ₆]/π and μ₆ = Z[ζ₆]^×, so C_D is a statement about multisets of Eisenstein numbers up to units, where absolute values are available. I expect a proof of C_D by an extremal argument: order z by |·|, look at the largest signed sums, and peel off. I did not carry this out. For h = 5, μ₁₀ ⊂ Z[ζ₅] has infinitely many other units and no such ordering. I have not checked whether your q = 41 collision is sporadic or comes from characteristic 0.

**7. Small q is not covered by C_D.** Even with C_D for all D, primes q ≤ (4D)^D need a separate argument, and for fixed q this covers every D ≥ log q / log log q or so. Your q = 13, |a| ≤ 50 data sits in this regime, so a uniform proof needs genuinely modular or π-adic input. The natural candidate is the isomorphism F_q[F_q] ≅ F_q[z]/z^q, x^g ↦ exp(gz), under which Tr_H keeps exactly the coefficients of z^{3n} in ∏(1 + 2y·cosh(g_i z)), lifted π-adically. I have no proof along this line.

**8. The equivalent target.** T_H(a) = T_H(a′) ⇒ T_H(2a) = T_H(2a′) reads combinatorially as "S_j-equivalence is preserved by doubling the multiset". That is the cleanest form to attack, and I do not know how to prove it.

## Extra input needed

- **(i)** C_D for all D: a characteristic-0 rigidity statement over Z[ζ₆], plausible by an extremal argument.
- **(ii)** A mechanism for q ≤ (4D)^D. Without it, the claim is established only for |a| = 2 (item 5) and, by your computations, in the ranges you tested.
