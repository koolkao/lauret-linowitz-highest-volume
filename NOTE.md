# Highest-volume isospectral spherical space forms: a proof of the Lauret–Linowitz conjecture (all n ≥ 3) and a positive answer to Lauret–Linowitz Question 4.10

Version 0.3.1 (preliminary), 28 Nov 2026 (v0.1.x: Theorems A–C; v0.2.0 adds §§5–8; v0.3.0 adds §5.1: Question 4.10 at prime order; v0.3.1: q = 41 search, h = 3 data, Lean for Lemma 6.3(c)). Paper proofs plus computer checks (scripts and run logs in `code/`, Lean in `lean/`).

## 0. Setting and the questions

A lens space L(q; s_1, …, s_n) = S^{2n−1}/⟨γ⟩, γ = diag(R(s_1/q), …, R(s_n/q)) with gcd(s_j, q) = 1, has
fundamental group of order q and volume vol(S^{2n−1})/q. Two lens spaces L(q; s), L(q; s′) are isometric iff
there are a unit t mod q, signs ε_j and a permutation σ with s′_{σ(j)} ≡ ε_j t s_j (mod q) [Ik80c, Thm 2.1].
By Ikeda they are isospectral (Laplacian on functions) iff F_s(z) = F_{s′}(z), where

  F_s(z) = (1/q) Σ_{l=0}^{q−1} (1 − z²) / Π_j (z − ξ^{l s_j})(z − ξ^{−l s_j}),   ξ = e^{2πi/q}.

**Conjecture (Lauret–Linowitz [LL24, after Thm 1.7], restated in [AL25, §1]).** For every n ≥ 3, the
isospectral non-isometric pairs of (2n−1)-dimensional spherical space forms of largest volume are lens spaces.

[LL24, Thm 1.7] proves it when n satisfies the congruence conditions (1.3) there; for 3 ≤ n ≤ 1000 the only
exceptions are n = 144 and n = 935. Their tool: non-cyclic space forms with |Γ| < 24 have no isospectral
non-isometric partners ([LL24, Lem 4.4, Prop 4.3], corrected in [AL25, Lem 5.1]), so a lens pair of order < 24
in dimension 2n − 1 settles the conjecture there. [LL24, Rem 4.9] remarks that raising the bound 24 is feasible but
"not the main obstruction", and that lens pairs with q ≤ 64 (from their base search) leave only
n ∈ {5039, 6479, 22319, 23759, 28799} below 30000. (All five are odd and are settled below: 5039 and 28799 by
q = 23, the other three by q = 29 and Theorem B.) In particular their search already gives a lens pair of order
≤ 64 for n = 935; since 64 < 275, **n = 935 already follows from that search combined with Theorem B** below.
Our explicit order-29 witness for 935 is an independent, checkable certificate, not the new ingredient; the new
ingredient there is Theorem B.

**Question 4.10 [LL24].** Are there isospectral non-isometric (2n−1)-dimensional lens spaces of order q with
n ≡ −1 (mod φ(q)/2)? (Their computations suggest not.)

**Results of this note.**
* Theorem A: for every prime q ≥ 11, explicit isospectral non-isometric lens spaces of order q exist in every
  dimension 2n − 1 with n mod k ∉ {0, −1} (k = (q−1)/2) and n above an explicit threshold. The staircase leaves
  the residues 0 and −1; Proposition 5.1 realizes residue 0 at prime order 23, and Proposition 5.2 realizes
  residue −1 at composite orders 25 and 50. The prime-order searches of §5 found no residue −1 pair within their
  stated bounds.
* Theorem B (parity): if n ≥ 3 is odd, every non-cyclic group acting freely and orthogonally on S^{2n−1} has order
  ≥ (2p + 1)p², p the least prime factor of n (≥ 63 always).
* **New in v0.2.0.** Proposition 5.1: an isospectral non-isometric pair of order 23 at n = 22 ≡ 0 (mod 11), so
  the residue 0 is not rigid; Proposition 5.2: an order-50 pair at n = 19 ≡ −1 (mod 10), **a positive answer to
  [LL24, Question 4.10]** (for prime q ≤ 41 our exact searches still find no such pairs; §5.1). Theorem D:
  non-cyclic groups of order ≤ 66 never carry highest-volume isospectral pairs (cyclic reduction lemma).
  **Theorem E: the conjecture holds for every even n.** **Main Theorem (§8): with Theorem B and Proposition 5.2
  (which covers the odd n ≡ −1 mod 32760 left by the staircase), the conjecture holds for every n ≥ 3.**
* **New in v0.3.0 (§5.1).** Lemma 5.3: isospectral lens spaces have the same maximal multiplicity (so the searches
  need no equal-max restriction). Proposition 5.4: subfield lifts, which explain all prime-order collisions found with
  D > k except q = 23. Proposition 5.6: no relative collisions over subfields of index 2. Extended prime-order searches
  (q ≤ 41) and complete small cases (orders 11, 13, 17) of Question 4.10. Prime-order Question 4.10 remains open.
* Theorem C (v0.1): the conjecture holds for all 3 ≤ n ≤ 1439 (new: n = 144, by an order-23 pair; n = 935 follows from
  Theorem B together with LL24's order-≤ 64 lens search, and we give an explicit order-29 witness); for every odd n except
  possibly some n with least prime factor > 10^6 and n + 1 divisible by every prime below 10^6 (so n > e^{998000});
  for every odd n ≥ 3 under GRH; and for every even n outside the four classes n ≡ 0, 1440, 1584, 3024 (mod 3960),
  which were left open by v0.1 and are settled by Theorem E.

## 1. Reformulation for prime q

Let q be an odd prime, k = (q−1)/2, K = ℚ(ξ + ξ^{−1}), G = (ℤ/q)^×/{±1} (cyclic of order k), and
c_g = ξ^g + ξ^{−g} (g ∈ G); represent G by {1, …, k}. Encode L(q; s) by its multiplicity function
N: G → ℤ_{≥0}, N(g) = #{j : s_j ≡ ±g}, |N| = n. Isometry: N′ = N ∘ μ_h for some h ∈ G (μ_h = multiplication).

With t = z + z^{−1} one has (z − w)(z − w^{−1}) = z(t − (w + w^{−1})), so

  F_s(z) = (1 − z²)/(q zⁿ) · [ (t − 2)^{−n} + 2 Tr_{K/ℚ} Π_{g∈G} (t − c_g)^{−N(g)} ],

because the terms l ≠ 0 run over the Galois group of ℚ(ξ)/ℚ, which restricts 2-to-1 onto Gal(K/ℚ) ≅ G
(σ_h(c_g) = c_{hg}). Hence L(q; s), L(q; s′) are isospectral iff Tr_{K/ℚ} Π_g (t − c_g)^{−N(g)} agree. Let
Ψ(t) = Π_{g∈G}(t − c_g) ∈ ℚ[t]. For R ≥ max(N, N′) multiply by Ψ^R: with a = R·𝟙 − N ≥ 0 ("deficit"),

  (1.1)  L, L′ isospectral  ⇔  T(a) = T(a′),   T(a) := Tr_{K/ℚ} Π_{g∈G} (t − c_g)^{a(g)} ∈ ℤ[t],

and D := |a| = kR − n ≡ −n (mod k). (This is Ikeda's complement map ω [Ik80c, §1–2] extended to multisets.)

## 2. Theorem A (staircase pairs)

**Lemma 2.1.** Let 0 ≤ i < x ≤ k. Then Tr_{K/ℚ}(c_1^i c_x) = −2^i.

*Proof.* c_1^i c_x = Σ_{r=0}^{i} C(i,r) (ξ^{i−2r+x} + ξ^{i−2r−x}). Since |i − 2r| ≤ i < x, each exponent
e = i − 2r ± x satisfies 0 < |e| < 2x ≤ 2k < q, so q ∤ e and Tr_{ℚ(ξ)/ℚ} ξ^e = −1. Thus
Tr_{ℚ(ξ)/ℚ}(c_1^i c_x) = −2·2^i, and Tr_{K/ℚ} is half of it because c_1^i c_x ∈ K. ∎

**Theorem A.** Let q ≥ 11 be prime, k = (q−1)/2, 1 ≤ j ≤ k − 2, j < x < y ≤ k, and R ≥ j. Put
N_x = R·𝟙 − j·δ_1 − δ_x and N_y likewise (δ_g the indicator of g). Then the lens spaces L_x, L_y of order q
and dimension 2n − 1, n = kR − j − 1, with multiplicities N_x, N_y are isospectral. They are non-isometric if
j ≥ 2, or if j = 1 and xy ≢ ±1 (mod q).

*Proof.* Here a_x = jδ_1 + δ_x, so T(a_x) − T(a_y) = Tr_{K/ℚ}[(t − c_1)^j (c_y − c_x)]
= Σ_{i=0}^{j} C(j,i) (−1)^i t^{j−i} Tr_{K/ℚ}(c_1^i (c_y − c_x)) = 0 by Lemma 2.1 (i ≤ j < x < y). Use (1.1).
Non-isometry: an isometry is N_y = N_x ∘ μ_h. If j ≥ 2, class 1 is the unique class where N_x (resp. N_y)
takes its minimum R − j, so h fixes class 1, h = 1 in G, and then x = y. If j = 1, the classes where N_x (resp. N_y) equals R − 1 are {1, x} (resp. {1, y}), and N_y = N_x ∘ μ_h means h{1, y} = {1, x}: either h = 1 and x = y, or h = x and hy = 1 in G, i.e. xy ≡ ±1 (mod q). ∎

**Lean.** The identity T(a_x) = T(a_y) of Theorem A (with the trace written as the sum over u = 1, …, q−1, which
for prime q is Tr_{ℚ(ξ)/ℚ} = 2 Tr_{K/ℚ}) is formalized in `lean/Staircase.lean` (theorem `Staircase.staircase`,
hypotheses j < x, j < y, 2x < q, 2y < q, ζ a primitive q-th root of unity in ℂ); it compiles on the pinned
Mathlib (Lean v4.33.1) with axioms propext, Classical.choice, Quot.sound only. Not formalized: Ikeda's
criterion, non-isometry, Theorems B and C.

**Corollary A.** Let q ≥ 11 be prime and n ≥ 1 with r := n mod k ∈ {1, …, k − 2}. If
n ≥ (k − r − 1)k − (k − r), there are isospectral non-isometric lens spaces of order q and dimension 2n − 1.

*Proof.* Take D = k − r ∈ [2, k−1], j = D − 1, R = (n + D)/k ∈ ℤ (R ≥ j by the bound), x = j + 1, y = j + 2
(for j = 1: x = 2, y = 3, and 6 ≢ ±1 mod q). ∎

Remarks. (i) For q = 11 the minimal n per residue are 3, 7, 11 (r = 3, 2, 1), exactly the first entries of
[LL24, Table 2]; the j = 1 case is Ikeda's (q−6)-dimensional family [Ik80c, Thm 3.1(i)].
(ii) New residue classes beyond the range n ≤ 14 of [LL24]: q = 17, n ≡ 1 (mod 8), n ≥ 41; q = 19, n ≡ 1
(mod 9), n ≥ 55; q = 23, n ≡ 1 (mod 11), n ≥ 89. (Whether smaller n in these classes have pairs of these
orders was not settled: our deficit-form search only covers small deficits D.)
(iii) Corollary A covers every residue class mod k except n ≡ 0 and n ≡ −1 (Question 4.10 and its n ≡ 0
companion). Both residues are realized by other pairs (Propositions 5.1, 5.2); for prime q the residue −1 is open.

## 3. Theorem B (non-cyclic space forms in dimensions ≡ 1 mod 4)

**Theorem B.** Let n ≥ 3 be odd and let Γ ⊂ O(2n) be a finite non-cyclic group acting freely on S^{2n−1}. Let p
be the least prime factor of n. Then |Γ| ≥ (2p + 1)p². In particular |Γ| ≥ 63, and |Γ| ≥ 275 if 3 ∤ n.

*Proof.* (a) Every Sylow subgroup of Γ is cyclic. Odd Sylow subgroups of a group acting freely on a sphere
are cyclic, and the Sylow 2-subgroup is cyclic or generalized quaternion [Wo, Ch. 5–6]. A
generalized quaternion group contains Q8, whose central involution acts freely, hence as −I, on ℝ^{2n}; the
real irreducible representations of Q8 on which −1 acts as −I are 4-dimensional, so 4 | 2n, contradicting
n odd.
(b) A group acting freely on a sphere with all Sylow subgroups cyclic is of Type I,
H_d(m, n′, r) = ⟨A, B | A^m = B^{n′} = 1, BAB^{−1} = A^r⟩ with (I.1) gcd(n′(r − 1), m) = 1, (I.2) r^{n′} ≡ 1
(mod m), (I.3) d = ord_m(r), (I.4) every prime divisor of d divides n′/d ([Wo, §6.1]; [LL24, (4.3)]; [CL26, §2]);
it is non-cyclic iff d ≥ 2. By Wolf's classification ([Wo, Ch. 5–7], [Wo01, §4–5], as recalled in [CL26, §2]),
all irreducible fixed-point-free complex representations of such a group have degree d (the π_{k,l}), so
the complexification of ℝ^{2n} gives d | 2n.
d is odd: suppose d is even. The order d of r mod m is the lcm of its orders mod the prime powers ℓ^a ‖ m, and
the order mod ℓ^a equals the order mod ℓ: the kernel of (ℤ/ℓ^a)^× → (ℤ/ℓ)^× is an ℓ-group, while the order of r
divides n′ and gcd(n′, m) = 1. So d is the lcm of the orders of r mod the primes ℓ | m, and
some prime ℓ | m has ord_ℓ(r) = 2^f·o with f ≥ 1;
let b generate the Sylow 2-subgroup of ⟨B⟩ (order 2^v, v ≥ 2 by (I.4)) and a = A^{m/ℓ}. A suitable power b′ of b
acts on ⟨a⟩ ≅ C_ℓ by inversion; b′ has order ≥ 4, since a fixed-point-free involution is −I and central. So
H = ⟨a, b′⟩ ≅ C_ℓ ⋊ C_{2^w} (w ≥ 2, inversion). Its fixed-point-free complex irreducibles are induced from
the abelian subgroup ⟨a, b′²⟩ (index 2), of degree 2 (a degree-1 character kills [b′, a] = a^{−2}, so is not
fixed-point free), and the central involution z = b′^{2^{w−1}} acts by −1. If w ≥ 3, the character value at b′² is
2ε with ε a primitive 2^{w−1}-th root of unity (ε^{2^{w−2}} = −1), not real, so the representation is of complex
type. If w = 2, H is dicyclic and (b′a^i)² = z for all i, so the Frobenius–Schur indicator is
(1/4ℓ)(Σ_{h∈⟨a,z⟩} χ(h²) + 2ℓ χ(z)) = (0 − 4ℓ)/4ℓ = −1 (quaternionic type). In both cases each real irreducible
fixed-point-free constituent of ℝ^{2n}|_H has dimension 4, so 4 | 2n, contradicting n odd. Hence d is odd, d | n (this matches the remark before [CL26, Question 5.3]: in dimensions ≡ 1 mod 4
the groups are of Type I with d odd), d ≥ 3, and the least prime factor p_d of d satisfies p_d ≥ p.
(c) Order bound. By (I.4), n′ ≥ d · rad(d) ≥ p_d² ≥ p². By (I.1), r − 1 is a unit mod m; take a prime ℓ | m
(m > 1 since d ≥ 2). Then r ≢ 1 (mod ℓ), so ord_ℓ(r) > 1 divides d, hence is odd and ≥ p_d; ℓ ≠ 2 (r would
be even or ≡ 1 mod 2), so ℓ ≡ 1 (mod 2·ord_ℓ(r)) and ℓ ≥ 2p_d + 1 ≥ 2p + 1. So |Γ| = mn′ ≥ (2p+1)p². ∎

The bound is attained exactly when 2p + 1 is prime: then H_p(2p + 1, p², r) with ord_{2p+1}(r) = p satisfies
(I.1)–(I.4), has order (2p + 1)p², and its fixed-point-free representations (degree p, complex type) act freely on
S^{2n−1} whenever p | n. Examples: H_3(7, 9, 2) (order 63), H_5(11, 25, 3) (order 275, which carries Ikeda's
non-cyclic isospectral pair in dimension 9 [LL24, Rem 4.8], [Ik97]), H_11(23, 121, 2) (order 2783). If 2p + 1 is
not prime, the proof gives |Γ| > (2p + 1)p²: either ord_ℓ(r) = p and ℓ ≡ 1 (mod 2p), ℓ ≠ 2p + 1, so ℓ ≥ 4p + 1, or
ord_ℓ(r) ≥ p + 2 and ℓ ≥ 2p + 5. (v0.1.0 wrongly said the bound is strict for every p ∉ {3, 5}.)

**Corollary B.** Let n ≥ 3 be odd. If some lens space pair of order q < (2p + 1)p² (p the least prime factor of
n) is isospectral and non-isometric in dimension 2n − 1, then the conjecture holds for n.

*Proof.* Volume is a spectral invariant, so both members of an isospectral pair have the same |Γ|. Let q* be
the least order of an isospectral non-isometric pair in dimension 2n − 1; q* ≤ q < (2p+1)p². By Theorem B both
groups of any pair of order q* are cyclic. ∎

For even n the corresponding bound is 24: by Ikeda [LL24, Prop 4.3] isospectral space forms have groups of
the same order, one cyclic iff the other is; the non-cyclic groups of order < 24 acting freely are Q8, P12, Q16,
P20 (one per order) [LL24, Lem 4.4]; and two isospectral (4m−1)-dimensional space forms with the same such group
are isometric [AL25, Lem 5.1]. So every isospectral non-isometric pair of order < 24 consists of lens spaces.

## 4. Theorem C (the conjecture)

Write S(q, n) for "q ≥ 11 is prime, r = n mod k_q ∈ [1, k_q − 2] and n ≥ (k_q − r − 1)k_q − (k_q − r)"
(k_q = (q − 1)/2); by Corollary A it gives a lens pair. Note S(q, n) holds whenever r ∈ [1, k_q − 2] and
n ≥ k_q².

**Theorem C.** The Lauret–Linowitz conjecture holds
1. for every 3 ≤ n ≤ 1439;
2. for every even n ≥ 4 with n ≢ 0, 1440, 1584, 3024 (mod 3960);
3. for every odd n ≥ 3, except possibly odd n whose least prime factor exceeds 10^6 and such that n + 1 is
   divisible by every prime below 10^6 (so n > e^{998000});
4. for every odd n ≥ 3, if GRH holds (via the Bach–Sorenson bound for the least prime in an arithmetic progression).

*Proof.* Even n (part 2, and the even part of 1). Bound 24: we need S(q, n) for some q ∈ {11, 13, 17, 19, 23}
(k = 5, 6, 8, 9, 11). For n ≥ 121 = 11² the condition depends only on n mod lcm(5,6,8,9,11) = 3960; it fails
iff n mod k ∈ {0, k − 1} for all five k, which for even n means n ≡ 0 (mod 72) and n mod 5 ∈ {0, 4}, n mod 11 ∈
{0, 10}, i.e. n ≡ 0, 1440, 1584, 3024 (mod 3960). Small even n (4 ≤ n ≤ 120) and all even n up to 2·10^5 were
checked by computer (code/cover_noLL.py: uses only Corollary A); the first uncovered even n is 1440.
In particular n = 144 is settled by q = 23 (144 = 11·14 − 10, r = 1, j = 9, R = 14); this pair was also
verified exactly (code/exact.py: exact group-ring arithmetic in ℤ[C_23], common clearing exponent R = 14; log
code/run_q23_n144_R14.out). As a paper witness: (q, k, j, R, x, y) = (23, 11, 9, 14, 10, 11) in Theorem A.

Odd n. Let n be odd, p its least prime factor, B = (2p + 1)p² ≥ 63. By Corollary B it suffices to find a
prime q < B with S(q, n).
* n ≤ 2·10^5: checked by computer (code/cover_noLL.py); every odd n in [3, 2·10^5] except n = 5 satisfies
  S(q, n) for a prime q < B. For n = 5, the pair L(16; 1,1,3,3,5), L(16; 1,1,3,3,7) [LL24, Table 1] (verified
  exactly; code/run_q16_n5.out) has 16 < 275 = B.
  n = 935 = 5·11·17: S(29, 935) holds (935 mod 14 = 11; (q, k, j, R, x, y) = (29, 14, 2, 67, 3, 4)), 29 < 275;
  the pair was checked exactly in deficit form (1.1) (degree D = 3 polynomials over ℤ[C_29]:
  `python3 code/exact.py 29 <N_3> <N_4> 67`, log code/run_q29_n935_R67.out). (As noted in §0, LL24's own search
  plus Theorem B also settles n = 935.)
* n > 2·10^5, suppose no prime q < B has S(q, n). For a prime q ≡ 1 (mod 4), k_q is even, so k_q ∤ n; if also
  k_q² ≤ n and q < B, the failure of S forces n ≡ −1 (mod k_q).
  Step 1 (q ∈ {13, 17, 29, 37, 41, 53, 61}, all < 63 ≤ B, k_q ≤ 30): 32760 = lcm(6,8,14,18,20,26,30) divides
  n + 1, so 3, 5, 7, 13 ∤ n and p ≥ 11, B ≥ 23·121 = 2783.
  Step 2 (q = 67, k = 33): n ≢ 0 (mod 33) as 3 ∤ n, so n ≡ −1 (mod 33) and 11 ∤ n. Thus p ≥ 17,
  B ≥ 35·289 = 10115 and 360360 | n + 1, n ≥ 360359 ≥ 600².
  Step 3 (all primes q ≡ 1 mod 4 with q ≤ 1201 < B, k_q ≤ 600): M := lcm{k_q : q ≡ 1 (4), 13 ≤ q ≤ 1201}
  divides n + 1; M > 10^{65} (asserted in code/linnik.py). So n > 10^{65}.
  Step 4. Let ℓ be an odd prime with ℓ < 10^6. By computer (code/linnik.py) there is a prime q_ℓ ≡ 1 (mod 4ℓ)
  with q_ℓ < (2ℓ + 1)ℓ² < 2.000001·10^{18} (property (L_ℓ); the multiplier t in q_ℓ = 4ℓt + 1 never exceeds
  99). Also k_{q_ℓ}² < 10^{37} < n.
  – If ℓ = p (i.e. p < 10^6): q_p < B, k_{q_p} is even and divisible by p, so n mod k_{q_p} is ≠ 0 (n odd)
    and ≠ k − 1 (p | n, p | k). Hence S(q_p, n) holds — contradiction. So p > 10^6.
  – Then q_ℓ < (2ℓ+1)ℓ² < (2p+1)p² = B for every prime ℓ < 10^6 (indeed q_ℓ ≤ 4ℓ·99 + 1 < 4·10^8), so
    S(q_ℓ, n) fails, k_{q_ℓ} (even) divides n + 1, and ℓ | n + 1. Hence every prime below 10^6
    divides n + 1, so n + 1 ≥ P := Π_{ℓ < 10^6} ℓ. code/linnik.py asserts the exact integer inequality
    P > 2^{1440000} (log code/run_linnik_1e6.out); as 1440000·log 2 > 998128, n + 1 > e^{998000}. This is part 3.
  Part 4 (GRH): see Remark 4.1.
Part 1 combines the even computation (first exception 1440) with the odd results. ∎

Remark 4.1 (proof of part 4). Assume GRH. We use the explicit bound of Bach–Sorenson [BS96, Thm 5.3], as stated
in Chow–Ghitza [CG13] (we have not confirmed the locator in the original): for m ≥ 3 and gcd(a, m) = 1 the least
prime ≡ a (mod m) is ≤ 2(m log m)² (natural logarithms). So the least prime q_ℓ ≡ 1 (mod 4ℓ) satisfies
q_ℓ ≤ 32 ℓ² (log 4ℓ)². Let n be odd and uncovered; by Steps 1–4, n > 10^{65} and p > 10^6. Put X = min(B, 2√n);
every prime q < X satisfies q < B and k_q² < n.
(a) If X = B: q_p ≤ 32p²(log 4p)² < (2p+1)p² = B, because 32(log 4p)² < 2p + 1 at p = 10^6 and p/(log 4p)² is
increasing there; then S(q_p, n) holds as in Step 4, contradiction.
(b) If X = 2√n < B: put L = √X/(6 log X). For every odd prime ℓ ≤ L we have 4ℓ < X and
q_ℓ ≤ 32ℓ²(log 4ℓ)² ≤ (32/36)X < X, so S(q_ℓ, n) fails and (as in Step 4) ℓ | n + 1 — and if ℓ = p this is
already a contradiction (S(q_p, n) holds as in Step 4). Also 2 | n + 1. Hence θ(L) ≤ log(n + 1). But
θ(x) > x(1 − 1/log x) for x ≥ 41 [RS62], so θ(L) > 0.9L; L ≥ n^{1/4}/(6 log n), and n^{1/4}/(log n)² is increasing
for n > e^8, while n^{1/4} > 14 (log n)² at n = 10^{65}; so 0.9L > log(n + 1) for all n > 10^{65}. Contradiction. ∎

## 5. The two exceptional residues: n ≡ −1 (Question 4.10) and n ≡ 0 (mod k) — both occur

For composite q, Ikeda's sum splits by e = q/gcd(l, q) into "levels" e | q; the poles of different levels are
disjoint, so isospectrality means equality level by level, and each level e ≥ 3 with φ(e) > 2 has the form (1.1)
with (ℤ/e)^×/±1 in place of G (deficits pushed forward mod e, clearing exponent R·φ(q)/φ(e)); levels with
φ(e) ≤ 2 agree automatically for spaces of the same dimension. By (1.1) a lens pair at n corresponds to a
collision T(a) = T(a′) (all levels) in degree D = k·R − n ≡ −n (mod k) with a common clearing exponent R. The
searches below use R = max N = max N′ (min a = min a′ = 0). By Lemma 5.3 below (new in v0.3.0) this is no
restriction: isospectral lens spaces always have max N = max N′.

**Proposition 5.1 (the class n ≡ 0 is not rigid).** For q = 23 (k = 11) the lens spaces
L(23; 1,1,1,2,2,3,3,5,5,5,6,6,7,7,8,8,9,9,10,10,11,11) and L(23; 1,1,1,2,3,3,4,5,5,5,6,6,6,7,7,8,8,9,9,10,10,11)
(n = 22 ≡ 0 mod 11, dimension 43) are isospectral and non-isometric. Consequently (LL24 Thm 4.6, with the corrected proof in [AL25, Rem 5.2]; adding
t(23) r times) there are isospectral non-isometric lens spaces of order 23 in every dimension 2n − 1 with
n ≡ 0 (mod 11), n ≥ 22.

*Proof.* In deficit form (R = 3, classes listed as 1, 5, 2, 10, 4, 3, 8, 6, 7, 11, 9) the deficits are
a = (0,0,1,1,3,1,1,1,1,1,1), a′ = (0,0,2,1,2,1,1,0,1,2,1), D = 11. Isospectrality was checked in exact
arithmetic (code/exact.py, all levels, group ring ℤ[C_23]; also for R = 4, 5) and independently with 60-digit
evaluation of Ikeda's F at random points (code/q23n22_check.py); non-isometry: the multisets of classes are not
related by any unit (exact.py's isometry test, which is the criterion of §0). ∎

**Proposition 5.2 (Question 4.10 has a positive answer).** For q = 50 (φ(q)/2 = 10) the lens spaces
L(50; 1,1,1,3,3,7,9,9,9,11,13,17,19,19,21,21,21,23,23) and L(50; 1,1,1,3,3,7,7,9,9,11,11,13,19,19,21,21,21,23,23)
(n = 19 ≡ −1 mod 10, dimension 37) are isospectral and non-isometric. Hence (LL24 Thm 4.6, with the corrected proof in [AL25, Rem 5.2]) there are isospectral
non-isometric lens spaces of order 50 in every dimension 2n − 1 with n ≡ 9 (mod 10), n ≥ 19.

*Proof.* Deficit form (classes 1, 3, 7, 9, 11, 13, 17, 19, 21, 23; R = 3): a = (0,1,2,0,2,2,2,1,0,1),
a′ = (0,1,1,1,1,2,3,1,0,1), D = 11 ≡ 1 (mod 10). Isospectrality: exact group-ring check of all levels
e ∈ {5, 10, 25, 50} (code/exact.py via csearch/verify.py, run_verify.out) and, independently, 60-digit evaluation of
Ikeda's F at four random points (relative differences < 10^{−60}; code/q50n19_check.py, run_q50n19_check.out).
Non-isometry: no unit t mod 50 maps the second parameter multiset to ± the first (same script); more simply,
the two lists occupy 10 and 9 sign classes mod 50, and units permute sign classes. ∎

The same two parameter lists, read modulo 25, give isospectral non-isometric lens spaces of order 25 (φ(25)/2 = 10,
n = 19): exact check `python3 code/exact.py 25 <s1> <s2>` and 60-digit check `code/q50n19_check.py 25`
(run_q25n19_check.out) (observation of the Astra referee; order 25 was not in the composite sweep). So Question 4.10
already has a positive answer at order 25, and pairs of order 25 exist for all n ≡ 9 (mod 10), n ≥ 19.

The search found further Question 4.10 pairs of order 50 (D = 11: n = 19, 29; D = 21: n = 29, 39), and none for any
other q in the ranges below; in particular none for prime q. So the "curious fact" behind Question 4.10 holds in
our prime-q ranges but fails for composite q = 50, and it fails for the residue 0 already at the prime q = 23. Composite orders behave the same way:
the search below finds isospectral non-isometric lens spaces at n ≡ 0 (mod φ(q)/2) for q = 27 (n = 18), 28 (n = 6),
32 (n = 8), 35 (n = 12), 36 (n = 12), 40, 44, 45, 46, 48, 54, 60, all re-checked exactly (csearch/verify.py → code/exact.py).

**Search (C, `csearch/lenscol.c` for prime q, `csearch/lenscolg.c` for all q).** All deficits a with
min a = 0 and |a| = D up to the unit action, fingerprinted by T_e(a)(t_0) mod three primes p ≡ 1 (mod q) near
2^61 (every level e); equal polynomials give equal fingerprints, so no collision is missed, and every
fingerprint collision is re-checked exactly. Timings are in csearch/sweep.log, sweepg.log (largest run: q = 31,
D = 16, 9.7·10^6 orbits, 70 s).

| q | k | D ≡ 0, 1 (mod k) checked | collisions at D ≡ 1 (Question 4.10) | collisions at D ≡ 0 |
|---|---|---|---|---|
| 11 | 5 | D ≤ 151 | none | none |
| 13 | 6 | D ≤ 61 | none | none |
| 17 | 8 | D ≤ 33 | none | none |
| 19 | 9 | D ≤ 28 | none | none |
| 23 | 11 | D ≤ 23 | none | **D = 11** (Prop. 5.1) |
| 29, 31 | 14, 15 | D ≤ 15, 16 | none | none |
| composite 15–60 (25 values, see sweepg.log) | | D up to a size cap (≥ 12) | **q = 50** (D = 11, 21; Prop. 5.2); none otherwise | q = 27, 28, 32, 35, 36, 40, 44, 45, 46, 48, 54, 60 |

Scope: "none" means no pair whose deficit degree D = k·max N − n is in the range checked (composite orders not in
the sweep, e.g. 25, were not searched). Since v0.3.0 the earlier restriction to equal maximal multiplicities is
removed by Lemma 5.3. This is evidence, not a proof, of rigidity at n ≡ −1 for these prime q. The v0.3.0 searches
(§5.1) extend the prime-q ranges.

### 5.1 New in v0.3.0: Question 4.10 at prime order

**Lemma 5.3 (the maximal multiplicity is a spectral invariant).** Let q ≥ 3 and let L = L(q; s), L′ = L(q; s′) be
isospectral lens spaces, with multiplicity functions N, N′ on (ℤ/q)^×/{±1}. Then max N = max N′.

*Proof.* Consider the top level e = q. Write G_q = (ℤ/q)^×/{±1}, c_u = 2cos(2πu/q) (u ∈ G_q represented in
[1, q/2]), Ψ_q(t) = Π_u (t − c_u) (the minimal polynomial of c_1 = 2cos(2π/q)), and T_q(a) = Σ_{h∈G_q} Π_u (t − c_{hu})^{a(u)}
(for prime q this is (1.1)). By level separation (§5, first paragraph; for prime q, §1: each level sum is a rational function vanishing at ∞
whose poles are exactly at the primitive e-th roots of unity, so it is determined by its principal parts and
F = F′ forces equality level by level), isospectrality gives
T_q(R𝟙 − N) = T_q(R𝟙 − N′) for every R ≥ max(max N, max N′). Suppose R := max N > R′ := max N′. Then a = R𝟙 − N has
min a = 0, while a′ = R𝟙 − N′ = m𝟙 + b with m = R − R′ ≥ 1, so T_q(a′) = Ψ_q^m T_q(b) and Ψ_q | T_q(a), i.e.
T_q(a)(c_1) = 0. But in the embedding ℝ ⊃ ℚ(c_1), c_1 = 2cos(2π/q) > c_u for every u ≠ 1 in G_q, so

  T_q(a)(c_1) = Σ_{h ∈ G_q} Π_u (c_1 − c_{hu})^{a(u)}

is a sum of terms that are 0 (when a(h^{−1}) > 0, from the factor u = h^{−1}) or strictly positive (when
a(h^{−1}) = 0); the term with a(h^{−1}) = 0 exists because min a = 0. Hence T_q(a)(c_1) > 0, a contradiction. ∎

Equivalently: the pole of Ikeda's generating function at z = e^{2πi/q} has order exactly max N; the leading Laurent
coefficients of the terms of maximal order have a common argument and cannot cancel. (This positivity argument was
suggested by the Fable and Gemini 4 Neon brainstorms, `csearch/v030/brainstorm-*.md`, and checked by us. We did not
find it stated in [Ik80c], [LL24] or [AL25], but it is elementary and may be folklore.) The fingerprint search below also
tests T(a)(c_1) ≡ 0 independently and never finds it, as the lemma predicts.

**Proposition 5.4 (subfield lift).** Let q be prime, H ≤ G a subgroup of order h (so h | k), K^H its fixed field and
T_H(a) = Tr_{K/K^H} Π_g (t − c_g)^{a_g} = Σ_{s∈H} Π_g (t − c_{sg})^{a_g}. If T_H(a) = T_H(a′) and f: G → ℤ_{≥0} is
constant on H-cosets, then T(a + f) = T(a′ + f). Here |f| ∈ hℤ, so the degree D = |a| + |f| runs over |a| + hℤ_{≥0}.

*Proof.* Π_f = Π_g (t − c_g)^{f_g} is fixed by every s ∈ H (s(Π_f) = Π_g (t − c_g)^{f(s^{−1}g)} = Π_f), so
T(a + f) = Tr_{K^H/ℚ}(Π_f · T_H(a)) by transitivity of the trace, and likewise for a′. ∎

Lifts explain all collisions with D > k that the searches find for prime q (the q = 23 pair has D = k): for q = 17 the pairs at D = 10, 14, 18, 22
are all lifts (by multiples of the indicator of the non-square coset) of relative collisions over ℚ(√17) (h = 4) of
degree 6, or of degree 2 with a′ = u·a for a unit u ∉ H (`csearch/v030/q17_lifts.py`, `q17_lifts.out`); the latter
shows that relative collisions inside one G-orbit matter: their lifts need not be isometric. Example (exact,
csearch/v030/lift_test.out): for q = 41, h = 5, the relative collision a = δ_{12} + δ_{13} + δ_{16},
a′ = δ_8 + δ_{12} + δ_{17} (log indices for the primitive root 6, as in `lensfp.c`) lifts to isospectral non-isometric
pairs at D = 13 and D = 18 (n = 47, 42), checked by code/exact.py on all levels. Since h | k, a lift reaches
D ≡ 1 (mod k) (Question 4.10) only from a relative collision with |a| ≡ 1 (mod h).

Call an absolute collision *primitive* if it is not such a lift (from any 1 < h < k).

**Corollary 5.5 (where a prime-order answer to Question 4.10 must come from; a dichotomy by definition).** A prime-order pair at n ≡ −1 (mod k)
is either a lift (Prop. 5.4) of a relative collision (T_H(a) = T_H(a′) with a′ not in the H-orbit of a; a′ may lie in
the G-orbit of a, since then a + f and a′ + f need not be isometric) of degree ≡ 1 (mod h) over some proper subfield K^H ⊋ ℚ
(h | k, 1 < h < k; by Proposition 5.6, h ≥ 3), or a primitive absolute collision at D ≡ 1 (mod k), D ≥ k + 1. (Relative collisions over K itself,
h = 1, are trivial by unique factorization.)

**Proposition 5.6 (no relative collisions for h = 2).** Let q be prime and H = {1, s} ≤ G of order 2. If
T_H(a) = T_H(a′), then a′ ∈ {a, s·a}.

*Proof.* (Fable brainstorm, `csearch/v030/brainstorm-fable-relative.md`; checked by us.) First, a and a′ have the
same sum b_O on every H-coset O: the t^{|a|−1} coefficient of T_H(a) is −Σ_O b_O τ_O with τ_O = Σ_{g∈O} c_g, and the
c_g (g ∈ G) are linearly independent over ℚ (they have disjoint supports in the basis ξ, …, ξ^{q−1} of ℚ(ξ)), so the τ_O
are too. (This holds for every H.) Hence the norms agree: P·sP = Π_O Q_O^{b_O} = P′·sP′, where P = Π_g (t − c_g)^{a_g},
P′ likewise and Q_O = Π_{g∈O}(t − c_g). With P + sP = P′ + sP′,

  (P − P′)(P − sP′) = P² − P(P′ + sP′) + P′·sP′ = P² − P(P + sP) + P·sP = 0,

so P = P′ or P = sP′ in the domain K[t], and unique factorization gives a′ = a or a′ = s·a. ∎

So for h = 2 the relative route of Corollary 5.5 is closed by proof, not only by search; for h ≥ 3 the argument fails
(the intermediate symmetric functions of the H-conjugates of P are not determined by the coset sums), and residues
other than 0 and 1 (mod h) do occur for some h ≥ 4 (examples below; for h = 3 none was found).

**Lean (v0.3.0).** `lean/PoleOrder.lean` formalizes the elementary cores: `cos_gap` (2cos(2πu/q) < 2cos(2π/q) for
1 < u ≤ q/2), `sum_pos` (the positivity step of Lemma 5.3 for real numbers c with a strict maximum at i₀) and
`quad_rigid` (x + y = x′ + y′, xy = x′y′ in a domain ⇒ x = x′ or x = y′, the last step of Proposition 5.6). It compiles
on the pinned Mathlib (Lean v4.33.1) with axioms propext, Classical.choice, Quot.sound (`lean/AXIOMS-LOG-v0.3.0.txt`).
Not formalized: Ikeda's criterion, level separation, the trace and coset-sum arguments.
`lean/Dicyclic.lean` (v0.3.1) formalizes the determinant part (R2) of Lemma 6.3(c) (not R1, R3): a real N × N matrix with M² = −1 has
N = 2j and det(1 − X·M) = (1 + X²)^j (`det_one_sub_X_smul_of_sq_neg_one`), hence for any real representation ρ of
`QuaternionGroup m` with ρ(a m) = −1 every element `xa i` off the cyclic subgroup has det(1 − Xρ(xa i)) = (1 + X²)^j
(`xa_detPoly`), the same for all i and all such ρ of dimension N (axioms: `lean/AXIOMS-LOG-v0.3.1-dicyclic.txt`).

**Searches (v0.3.0; `csearch/v030/`).** `lensfp.c` (OpenMP C; two primes p < 2^31, p ≡ 1 mod q, 62-bit keys; canonical
necklaces with prefix pruning; orbit counts agree with `lenscol.c`, and it reproduces every known collision) and
`lensrel.c` (relative traces) give:

| q | k | absolute collisions at D ≡ 1 (mod k), new range | result |
|---|---|---|---|
| 11 | 5 | 156 ≤ D ≤ 251 | none |
| 13 | 6 | 67 ≤ D ≤ 121 | none |
| 17 | 8 | 41 ≤ D ≤ 73 | none |
| 19 | 9 | D = 37, 46, 55 | none |
| 23 | 11 | D = 34 | none |
| 29 | 14 | D = 29 (1.82·10^9 orbits) | none |
| 37 | 18 | D = 19 (4.78·10^8 orbits) | none |
| 41 | 20 | D = 21 (6.56·10^9 orbits, 6 passes; v0.3.1) | none (4 key collisions, all accidents: they fail 3 fresh primes, `keycheck.py`, `q41keys_check.out`) |

Relative collisions of degree ≡ 1 (mod h), including those with a′ in the G-orbit of a (`relscan.py`: for every
prime q ≤ 449 and every divisor 2 ≤ h < k of k, degrees h + 1, 2h + 1, … while at most 10^6 vectors; logs
`relscan.log` (with rotation pairs) and `relscan_part0.log` (q = 13, 17, cap 2·10^7); the exact (q, h, degree) list is
`relscan_coverage.txt`): none. With this cap, h ≥ 3 was reached only for q ≤ 181, mostly only at degree h + 1
(e.g. q = 37, h = 9: degree 10; q = 41, h = 5: degree 6; q = 13, h = 3: degrees ≤ 58), and some pairs (q, h)
not at all (e.g. q = 41, h = 10); for q > 181 only h = 2 was run, which Proposition 5.6 settles anyway (those rows
serve as a check of the code). In contrast, relative collisions at other residues (mod h) are plentiful for larger h (e.g. q = 29, h = 7: degrees 2–5 and 9–12; q = 41, h = 10: 2–6 and 8), mirroring the staircase (`relall_residues.log`, all degrees 2–12 for (q, h) = (17, 4), (29, 7), (41, 5), (41, 10)).
So at every level the searches see the same pattern: residue 1 is rigid in the searched ranges, and the residue 0
(mod k) collision at q = 23 is the only collision at a residue 0 or 1 that is not a lift.

**Complete small cases.** Combining Lemma 5.3 with the ranges: a pair of order q at n = mk − 1 has R = max N ∈ [m, n]
and D = k(R − m) + 1 ≤ k(n − m) + 1. Hence there are **no isospectral non-isometric lens spaces of order 11 with
n ≡ 4 (mod 5), n ≤ 59, of order 13 with n ≡ 5 (mod 6), n ≤ 23, or of order 17 with n = 7** (all cases searched).

**h = 3 (v0.3.1).** For h = 3 the searches find no relative collisions in the range scanned: `h3scan.log` covers every
prime q ≤ 397 with 3 | k (k > 3) and every degree D0 ≥ 2 while at most 2·10^6 vectors (189 runs, including pairs with
a′ in the G-orbit of a); the depth is uneven: D0 ≤ 56 (q = 13), 22 (19), 11 (31), 9 (37), 8 (43), 6 (61–73),
5 (79–109), 4 (127–211), only 3 for q = 223–397. By the argument of Proposition 5.6, h = 3 rigidity is equivalent to e₂ being determined,
i.e. to T_H(a) = T_H(a′) ⇒ T_H(2a) = T_H(2a′); equal trace and norm alone do not force this in a cyclic cubic
extension, so a proof presumably must use the Chebyshev relations c_g c_h = c_{g+h} + c_{g−h}. We leave it as a conjecture:
**Conjecture 5.7.** Let q be prime with 3 | k, k > 3, and H ≤ G the subgroup of order 3. For all a, a′: G → ℤ_{≥0},
T_H(a) = T_H(a′) implies a′ ∈ H·a. (By Corollary 5.5 it would close the h = 3 route
to a prime-order Question 4.10 pair; residue-1 relative collisions for h ≥ 4 and primitive collisions would remain.)

**Status of Question 4.10 at prime q.** Open. A proof would have to explain residue 1 at every level h | k; a
counterexample would be a primitive collision at D ≥ k + 1 or a residue-1 relative collision, both absent from the
searches above.

## 6. Theorem D: non-cyclic groups of order ≤ 66 never give highest-volume pairs

Let Γ act freely on S^{2n−1} through a real representation ρ; write S_e(Γ, ρ) = Σ_{γ ∈ Γ, ord γ = e}
det(1 − zρ(γ))^{−1}.

**Lemma 6.1 (levels).** Two space forms S^{2n−1}/ρ(Γ), S^{2n−1}/ρ′(Γ′) are isospectral iff |Γ| = |Γ′| and
S_e(Γ, ρ) = S_e(Γ′, ρ′) for every e. In particular isospectral groups have the same number of elements of each
order (S_e(0) = #{γ : ord γ = e}).

*Proof.* Freeness makes every eigenvalue of ρ(γ) a primitive ord(γ)-th root of unity, so S_e is a rational
function vanishing at ∞ with poles only at primitive e-th roots of unity; Ikeda's generating function is
(1 − z²)/|Γ| · Σ_e S_e, and partial fractions are unique; |Γ| is read off from the e = 1 term
(1 − z)^{−2n}/|Γ| (or from the volume). ∎ In particular Γ′ is cyclic iff Γ is (an element of order |Γ| exists).

For e with φ(e) ≤ 2 (e ∈ {1, 2, 3, 4, 6}) the eigenvalues of ρ(γ), ord γ = e, are forced (the primitive e-th
roots, each conjugate pair with multiplicity n), so S_e(Γ, ρ) = #{ord e}·(fixed function of n).

**Lemma 6.2 (cyclic reduction).** Let Γ be non-cyclic and Z < Γ cyclic such that
(R1) the character of every free real representation of Γ vanishes off Z;
(R2) for each e | exp(Z) with φ(e) > 2 there is c_e > 0 with S_e(Γ, ρ) = c_e·S_e(Z, ρ|_Z) for all free ρ;
(R3) every automorphism α of Z equals ±ψ|_Z for some ψ ∈ Aut(Γ) with ψ(Z) = Z.
If S^{2n−1}/ρ(Γ) and S^{2n−1}/ρ′(Γ) are isospectral and non-isometric, then so are the lens spaces
S^{2n−1}/ρ(Z) and S^{2n−1}/ρ′(Z), of order |Z| < |Γ|.

*Proof.* By Lemma 6.1, (R2) and the remark above, S_e(Z, ρ|_Z) = S_e(Z, ρ′|_Z) for all e | exp(Z), so the lens
spaces are isospectral. If they were isometric, ρ′|_Z ≅ ρ|_Z∘α for some α ∈ Aut(Z) [isometry criterion for
space forms, e.g. CL26 §2.1]; write α = εψ|_Z. Then (ρ′∘ψ^{−1})|_Z ≅ ρ|_Z∘(ε·id) ≅ ρ|_Z (a real character
satisfies χ(z^{−1}) = χ(z)). By (R1) the characters of ρ and ρ′∘ψ^{−1} (both free) agree on all of Γ, so
ρ ≅ ρ′∘ψ^{−1} over ℝ and the space forms are isometric, a contradiction. ∎

**Lemma 6.3 (where (R1)–(R3) hold).**
(a) Type I, Γ = H_d(m, n′, r) with d ≥ 2 and g := gcd(d, n′/d) ∈ {1, 2, 3, 4, 6}, Z = ⟨A, B^d⟩ (order mn′/d).
(b) Γ = Q_{2^a} × C_m (a ≥ 3, m odd; m = 1 allowed), Z = ⟨x⟩ × C_m with ⟨x⟩ the cyclic subgroup of index 2 in
the generalized quaternion group Q_{2^a}.
(c) Dicyclic Γ = Q_{4m} = ⟨a, b | a^{2m} = 1, b² = a^m, bab^{−1} = a^{−1}⟩ (m ≥ 2), Z = ⟨a⟩.

*Proof.* (c) Every element off Z is a^j b with (a^j b)² = a^m, the unique involution, which acts as −I; so ρ(a^j b)
has eigenvalues ±i, each of multiplicity n: trace 0 (R1) and det(1 − zρ) = (1 + z²)^n, a level with φ(4) = 2,
so c_e = 1 for φ(e) > 2 (R2). For u ∈ (ℤ/2m)^× (u odd), a ↦ a^u, b ↦ b is an automorphism (R3).
(a) Z is normal of index d and all free irreducibles are induced from characters of Z [Wo, §5.5; CL26 §2]; so
characters vanish off Z (R1). For γ = A^iB^j ∉ Z (d ∤ j), the image of γ in Γ/⟨A⟩ ≅ C_{n′} has order
n′/gcd(j, n′), which does not divide n′/d; as gcd(m, n′) = 1, ord γ ∤ exp(Z) = mn′/d. So every element of order
e | exp(Z) lies in Z and c_e = 1 (R2). Aut(Z) = (ℤ/m)^× × (ℤ/(n′/d))^×. Given (s, u), choose ε = ±1 with
εu ≡ 1 (mod g) (possible as every unit mod g is ±1 for g ∈ {1,2,3,4,6}) and t ≡ 1 (mod d), t ≡ εu (mod n′/d)
(compatible mod g); every prime of n′ divides n′/d (by (I.4)), so t is a unit mod n′. Then ψ: A ↦ A^{εs},
B ↦ B^t is an automorphism (BA^{εs}B^{−1} = (A^{εs})^r; B^t A B^{−t} = A^{r^t} = A^r as t ≡ 1 mod d) with
ψ|_Z = ε·(s, u) (R3).
(b) The free irreducibles are σ ⊗ χ, σ a faithful 2-dimensional irreducible of Q_{2^a} and χ a faithful
character of C_m. Elements off Z are (y, c), y ∈ Q_{2^a} ∖ ⟨x⟩, of order 4·ord c; σ(y) has eigenvalues ±i, trace 0
(R1), and the same eigenvalues as σ(x′) and σ(x′^{−1}) for the elements x′^{±1} of order 4 in ⟨x⟩, for every σ.
Every element off Z has order with 2-part exactly 4. For e | exp(Z) with φ(e) > 2: if v_2(e) = 2, i.e. e = 4e′
with e′ | m odd (e′ > 1), the elements of order e are (x′^{±1}, c) ∈ Z and (y, c) ∉ Z (ord c = e′); for each such c
the 2 + 2^{a−1} elements give the same determinant, so S_e(Γ) = (1 + 2^{a−2})·S_e(Z); if v_2(e) ≠ 2, all elements
of order e lie in Z and c_e = 1 (R2). (v0.2.0/0.2.1 stated the multiplier for every e = 4e′, which is wrong for
e = 8, 16, …; corrected after the Astra review.) Aut(Z) =
(ℤ/2^{a−1})^× × (ℤ/m)^×, and x ↦ x^u, y ↦ y (u odd) extends to Aut(Q_{2^a}), times power maps on C_m (R3). ∎

**Proposition 6.4 (groups of order ≤ 66).** The non-cyclic groups of order ≤ 66 acting freely and orthogonally on
some sphere are, by Wolf's Types I–VI ([Wo, Ch. 6–7]; parameters as in [LL24, (4.3)–(4.6)]; Types III and IV have
orders 8mn′ and 16mn′ with 3 | n′ odd, Types V–VI contain SL(2,5)):
* Type I: H_2(m, 4, −1) = Q_{4m} for m = 3, 5, 7, 9, 11, 13, 15; H_2(3, 8, −1), H_2(5, 8, −1), H_4(5, 8, 2),
  H_2(7, 8, −1), H_2(3, 16, −1), H_2(3, 20, −1), H_2(5, 12, −1), H_3(7, 9, 2); all with g = gcd(d, n′/d) ∈ {2, 3};
* Type II: Q_{2^a} × C_m (Q8, Q16, Q32, Q64, Q8×C3, Q8×C5, Q8×C7, Q16×C3), dicyclic Q_{4m} (m = 6, 10, 12, 14), and
  C3 ⋊ Q16 with kernel Q8 (order 48);
* Type III: SL(2,3) (order 24); Type IV: the binary octahedral group O* (order 48).
(code/classify66.py enumerates all parameter tuples; code/groups66.py builds every group from a free
representation and checks freeness and the order statistics below.) Independent cross-check (GAP 4.16.1,
SmallGroups; code/fpf66.g, run_fpf66_gap.out): among all groups of order ≤ 66, the non-cyclic ones with a
fixed-point-free complex irreducible character (tested by Σ_k χ(g^k) = 0 for all g ≠ 1; a representation is free
iff all its constituents are) are exactly these 30 groups, with the same order statistics; GAP also confirms that
SL(2,3) and C3 ⋊ Q16 (SmallGroup(48,18)) have a unique free irreducible and O* (SmallGroup(48,28)) exactly two.

**Theorem D.** Let Γ be non-cyclic of order ≤ 66 acting freely on S^{2n−1}. If S^{2n−1}/ρ(Γ) is isospectral to a
non-isometric spherical space form, then there is an isospectral non-isometric pair of lens spaces of dimension
2n − 1 and order < |Γ|. Hence, if some isospectral non-isometric lens pair of order ≤ 67 exists in dimension
2n − 1, every highest-volume isospectral non-isometric pair in that dimension consists of lens spaces.

*Proof.* Let S^{2n−1}/ρ′(Γ′) be the partner. By Lemma 6.1 (or [LL24, Prop 4.3]) |Γ′| = |Γ| and Γ′ is non-cyclic, so Γ′ is in
the list of Proposition 6.4. Groups of the same order in that list that are not isomorphic have different numbers
of elements of some order (code/groups66.py output; tuples with equal statistics are isomorphic: Q_{4m} as
Type I or II, H_4(5,8,2) ≅ H_4(5,8,3) and H_3(7,9,2) ≅ H_3(7,9,4) by [CL26, Prop 2.5], and the two Type II tuples
of C3 ⋊ Q16 differ by the automorphism B ↦ B, R ↦ BR of Q16), so by Lemma 6.1 Γ′ ≅ Γ. Then:
SL(2,3) has a unique free complex irreducible (the natural one; σ⊗ω^{±1} have the eigenvalue 1 on elements of
order 3), and C3 ⋊ Q16 (kernel K = C3 × Q8) has a unique one (Ind_K(σ⊗ω), since the elements outside K swap
σ⊗ω and σ⊗ω̄): in both cases there is one space form per dimension, contradiction. For O*, the free irreducibles
are σ and σ′ = σ⊗sgn (sgn: O* → O*/T* = C2), and ψ(γ) = sgn(γ)γ is an automorphism with σ∘ψ = σ′; for
ρ_ℂ = xσ + yσ′, the 12 elements of order 8 give S_8 = 6[P_1^{−x}P_3^{−y} + P_3^{−x}P_1^{−y}], P_u =
(1 − zζ_8^u)(1 − zζ_8^{−u}), whose pole order at ζ_8^{−1} is max(x, y); with x + y = n fixed this determines
{x, y}, so the forms are isometric, contradiction. Every other group satisfies (a), (b) or (c) of Lemma 6.3, and
Lemma 6.2 gives the lens pair of order |Z| < |Γ|. For the last sentence: let q* ≤ 67 be the least order of an
isospectral non-isometric pair; groups of order 67 are cyclic, and a non-cyclic pair of order q* ≤ 66 would give
a lens pair of smaller order. ∎

Remark 6.4′. The non-cyclic isospectral pairs of Colantonio [Co26] (dicyclic, order 4m, m ≥ 13 prime) show that
Theorem D cannot be strengthened to "no non-cyclic pairs"; it asserts only that such pairs are never of highest
volume.

Remark 6.5. Lemma 6.3(a) fails exactly for Type I groups with g ∉ {1, 2, 3, 4, 6}, the smallest being Ikeda's
H_5(11, 25, 3) of order 275: its two Aut-classes of free real irreducibles R_1, R_2 are Galois conjugate, and
Galois conjugation preserves Ikeda's generating function (the eigenvalues of ρ^σ(γ) are those of ρ(γ^s)), so
(N·R_1, N·R_2) is an isospectral non-isometric pair in every dimension 10N − 1 (checked numerically and by
enumerating Aut in code/ikeda275.py). The reduction to lens pairs of order < 275 in Theorem C is therefore
necessary whenever 5 | n.

## 7. Theorem E: the conjecture for every even n

**Theorem E.** For every even n ≥ 4 the isospectral non-isometric pairs of (2n − 1)-dimensional spherical space
forms of largest volume are lens spaces.

*Proof.* By Theorem D it suffices to find an isospectral non-isometric lens pair of order ≤ 67 in dimension
2n − 1. If 11 | n and n ≥ 22, Proposition 5.1 gives one of order 23. Otherwise use Corollary A with primes
11 ≤ q ≤ 67. For n ≥ 33² = 1089 the condition S(q, n) depends only on n mod k_q. With the primes q ≤ 47
(k ∈ {5, 6, 8, 9, 11, 14, 15, 18, 20, 21, 23}, lcm 637560) the even residues failing for all of them are
0, 191520, 249480, 579600 (mod 637560) (code/classes47.py); the first and third are ≡ 0 (mod 11) (handled
above); the other two are ≡ 0 (mod 3) and ≡ 10 (mod 11), so n ≡ 21 (mod 33) and S(67, n) holds (k_67 = 33,
21 ∈ [1, 31]). All even 4 ≤ n ≤ 2·10^5 are covered by these witnesses by direct computation
(code/classes_even.py). ∎

**Corollary (updated Theorem C).** The Lauret–Linowitz conjecture holds for every even n ≥ 4, for every odd n
except possibly odd n > e^{998000} of the special form in Theorem C(3), and, under GRH, for every n ≥ 3. In
particular it holds for all 3 ≤ n ≤ e^{998000}.


## 8. Main Theorem: the Lauret–Linowitz conjecture holds for every n ≥ 3

**Main Theorem.** For every n ≥ 3, the isospectral non-isometric pairs of (2n − 1)-dimensional spherical space forms
of largest volume are lens spaces.

*Proof.* Even n: Theorem E. Odd n: by Corollary B (Theorem B) it suffices to find an isospectral non-isometric lens
pair of order q < (2p + 1)p², p the least prime factor of n; note (2p + 1)p² ≥ 63. For 3 ≤ n ≤ 2·10^5 this was done
in the proof of Theorem C (code/cover_noLL.py; n = 5 by the order-16 pair). Let n > 2·10^5 be odd. If S(41, n)
holds, Corollary A gives a pair of order 41 < 63. Otherwise, since k_41 = 20 and n ≥ 20², n mod 20 ∈ {0, 19}; n is
odd, so n ≡ 19 (mod 20), n ≡ 9 (mod 10), and Proposition 5.2 gives a pair of order 50 < 63. ∎

So parts 3 and 4 of Theorem C (the e^{998000} cutoff and GRH) are no longer needed; they are kept as a record of v0.1.
The only computational inputs are the exact checks of Propositions 5.1–5.2, the finite coverage checks, and the
group computations of §6.

## References
- [AL25] A. Álzaga, E. A. Lauret, Isospectral spherical space forms and orbifolds of highest volume, Rev. Un. Mat. Argentina 69 (2026), no. 1, 71–91, doi:10.33044/revuma.4943;
  arXiv:2409.02213v2 (Feb 2025).
- [Ik80c] A. Ikeda, On lens spaces which are isospectral but not isometric, Ann. Sci. ÉNS (4) 13 (1980) 303–315,
  doi:10.24033/asens.1384.
- [Ik97] A. Ikeda, On space forms of real Grassmann manifolds which are isospectral but not isometric, Kodai Math. J.
  20 (1997) 1–7, doi:10.2996/kmj/1138043715 (as cited in [LL24, Rem 4.8]).
- [LL24] E. A. Lauret, B. Linowitz, The spectral geometry of hyperbolic and spherical manifolds: analogies and
  open problems, New York J. Math. 30 (2024) 682–721; arXiv:2305.10950.
- [BS96] E. Bach, J. Sorenson, Explicit bounds for primes in residue classes, Math. Comp. 65 (1996) 1717–1735,
  doi:10.1090/S0025-5718-96-00763-6.
- [CG13] K. Chow, A. Ghitza, arXiv:1304.1832 (statement of the Bach–Sorenson bound used in Remark 4.1).
- [RS62] J. B. Rosser, L. Schoenfeld, Approximate formulas for some functions of prime numbers, Illinois J. Math. 6
  (1962) 64–94.
- [CL26] M. Colantonio, E. A. Lauret, arXiv:2602.12939 (2026), §2 and Question 5.3.
- [Co26] M. Colantonio, arXiv:2609.01920 (2026): isospectral non-isometric space forms with Type I groups
  Γ_2(m, 4, m−1) ≅ Q_{4m} (m ≥ 13 prime), smallest of order 52 in dimension 15. These are consistent with Theorem D
  (for Q_{52}, order 52 ≤ 66, Lemma 6.3(c) restricts such a pair to an order-26 lens pair in the same dimension;
  consistently, L(26; 1,1,3,3,9,9,11,11) and L(26; 1,1,3,3,5,5,11,11) are isospectral and non-isometric (n = 8,
  code/exact.py), and order-11 and order-13 lens pairs exist at n = 8, so these are not of highest volume).
- [Wo] J. A. Wolf, Spaces of constant curvature (6th ed., AMS Chelsea 2011). [Wo01] J. A. Wolf, Isospectrality for
  spherical space forms, Result. Math. 40 (2001) 321–338, doi:10.1007/BF03322715.
