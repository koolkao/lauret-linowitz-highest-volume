# Highest-volume isospectral spherical space forms: the Lauret–Linowitz conjecture for all n ≤ 1439, for odd n (unconditionally below e^{998000}, in general under GRH), and explicit lens space pairs in every residue class except 0 and −1

Version 0.1.2 (preliminary), 28 Nov 2026. Paper proofs plus computer checks (scripts and run logs in `code/`, Lean in `lean/`).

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
  dimension 2n − 1 with n mod k ∉ {0, −1} (k = (q−1)/2) and n above an explicit threshold. So the only residues
  that can be rigid are exactly 0 and −1 (Question 4.10 and its n ≡ 0 companion); computations support that
  they are rigid (§5).
* Theorem B (parity): if n ≥ 3 is odd, every non-cyclic group acting freely and orthogonally on S^{2n−1} has order
  ≥ (2p + 1)p², p the least prime factor of n (≥ 63 always).
* Theorem C: the conjecture holds for all 3 ≤ n ≤ 1439 (new: n = 144, by an order-23 pair; n = 935 follows from
  Theorem B together with LL24's order-≤ 64 lens search, and we give an explicit order-29 witness); for every odd n except
  possibly some n with least prime factor > 10^6 and n + 1 divisible by every prime below 10^6 (so n > e^{998000});
  for every odd n ≥ 3 under GRH; and for every even n outside the four classes n ≡ 0, 1440, 1584, 3024 (mod 3960),
  which are left open by this proof.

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
(iii) Corollary A covers every residue class mod k except n ≡ 0 and n ≡ −1, i.e. exactly the classes of
Question 4.10 and its n ≡ 0 companion; whether those two are rigid is open.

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

## 5. Question 4.10: evidence for rigidity at n ≡ 0, −1 (mod k)

For composite q, Ikeda's sum splits by e = q/gcd(l, q) into "levels" e | q, e ≥ 3; the poles of different
levels are disjoint, so isospectrality means equality level by level, and each level has the form (1.1) with
(ℤ/e)^×/±1 in place of G (multiplicities pushed forward mod e). By (1.1) a lens pair at n corresponds to a collision T(a) = T(a′) in degree D ≡ −n (mod k); so the claim
"no pairs at n ≡ 0, −1" is "T is injective on G-orbits in degrees D ≡ 0, 1 (mod k)". Computations (code/lensD.py,
all multisets a, all levels, **double-precision floating point** with separation margins reported; collisions
re-checked exactly with code/exact.py). This table is floating-point evidence only: an exact recheck certifies a
reported collision, but a collision missed by the floating-point filter would not be recovered; it is not a
certified exhaustive negative result. Scope: no collision at D ≡ 0, 1 for D ≤ D_max excludes pairs at n ≡ 0, −1 only
among lens spaces with deficit D = k·max N − n ≤ D_max (and, by Theorem 4.6 of [LL24] read backwards, their
shifts by 𝟙); it does not cover all lens spaces in any dimension beyond the smallest ones. "Injective" below
means injective on G-orbits modulo shifts by 𝟙:

| q | k | degrees D checked | collisions at D ≡ 0, 1 (mod k) |
|---|---|---|---|
| 11 | 5 | 1–20 | none |
| 13 | 6 | 1–17 | none |
| 17 | 8 | 1–17 | none |
| 19 | 9 | 1–12 | none |
| 15, 16, 20, 21, 22 | 4, 4, 4, 6, 5 | up to 21–30 | none |

The stronger statement "every collision with D ≥ k is a shift a + 𝟙" holds for q = 11, 13, 19 in these ranges
but fails for q = 17 (D = 10). The composite q = 16 has collisions at the top level alone in degrees ≡ 1 (mod 4)
that the lower levels remove.

Consequence for the open even classes. If Question 4.10 and its n ≡ 0 analogue have negative answers for all
q ≤ 23 (including composite q), then for n ≡ 0, 1440, 1584, 3024 (mod 3960) there is no lens pair of order
≤ 23, for each such n the least lens order is ≤ q(n) := the least prime q with S(q, n) (q(n) ≤ 31 unless
n ≡ 0, 25200 (mod 27720), e.g. q(1440) = q(1584) = 29, q(3024) = 31), and the conjecture at n is decided by the
non-cyclic groups of orders 24 to q(n) acting freely on S^{4m−1} (orders 24: SL(2,3), Q8 × C3, Q24, C3 ⋊ C8;
28: Q28 ≅ C7 ⋊ C4; none of orders 25–27, 29–31) and the lens spaces of orders 24 to q(n): a finite question for
each n.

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
- [Wo] J. A. Wolf, Spaces of constant curvature (6th ed., AMS Chelsea 2011). [Wo01] J. A. Wolf, Isospectrality for
  spherical space forms, Result. Math. 40 (2001) 321–338, doi:10.1007/BF03322715.
