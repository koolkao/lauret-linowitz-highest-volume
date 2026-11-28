# astra (293 s)

**Referee verdict: Theorem A — CORRECT. Theorem B — CORRECT, with a false sharpness remark. Theorem C — FIXABLE.** The two highlighted cases work as stated. In particular, \(n=144\) has an order-23 witness and \(n=935\) has an order-29 witness. I also recover the full interval \(3\le n\le1439\) directly from the stated criteria. The main publication issues are the mismatch between the claimed computations and the supplied scripts, the missing certificate for the unconditional cutoff, and the citation and presentation of the GRH argument.

I used only the pasted files. The Lean axiom assessment below is from the supplied log. I did not run Lean or Python, inspect CI, or independently check the cited publications. Line numbers refer to the pasted files.

### 1. Theorem A — CORRECT

At `NOTE.md:45–55`, the \(l=0\) term gives \((t-2)^{-n}\). For prime \(q\), each real Galois automorphism occurs exactly twice among the other terms. Multiplication by the Galois-invariant \(\Psi^R\), using the **same** \(R\) for both spaces, gives (1.1). The comparison is for spaces of the same dimension. This is a direct application of Ikeda’s function-spectrum generating function.

At `NOTE.md:59–73`, the exponents \(i-2r\pm x\) are nonzero and have absolute value at most \(i+x<2x<q\). Each therefore contributes \(-1\) to the full cyclotomic trace. Dividing by two gives the stated real trace \(-2^i\). The binomial expansion then proves the required polynomial identity. For \(j\ge2\), the unique minimum pins down the multiplier in \(G\). For \(j=1\), the only possible nonidentity matching interchanges the two exceptional classes, exactly when \(xy\equiv\pm1\bmod q\).

At `NOTE.md:81–93`, put \(D=k-r\). The requirement \(R=(n+D)/k\ge D-1\) is precisely \(n\ge k(D-1)-D\). The choices \(x=j+1,\ y=j+2\) stay within \(1,\ldots,k\), and \(2\cdot3\not\equiv\pm1\bmod q\) for every prime \(q\ge11\). The numerical starting values in the remarks agree with that formula. The two excluded residues are exclusions from this construction. Their rigidity remains open, and LL24’s quoted Question 4.10 asks specifically about \(-1\).

### 2. Theorem B — CORRECT

At `NOTE.md:100–110`, the \(Q_8\) restriction works. Its central involution must act as \(-I\), and every real constituent on which it acts this way has dimension four. Thus odd \(n\) rules out a generalized quaternion Sylow subgroup. Using the Type I classification in the form stated in the note, every constituent of the complexification is fixed-point-free and has degree \(d\), so \(d\mid 2n\).

There is one missing justification at `NOTE.md:111`. In general, the order of \(r\) modulo \(m\) is the lcm of its orders modulo the **prime powers** dividing \(m\). Here the reduction from \(\ell^a\) to \(\ell\) preserves the order because its kernel is an \(\ell\)-group and \(d\mid n'\) with \(\gcd(n',m)=1\). This supplies the prime \(\ell\) used in the inversion argument.

The rest of the parity argument at `NOTE.md:112–121` works. The inverting element cannot be an involution, since a free involution acts as the central matrix \(-I\). For \(w\ge3\), the indicated nonreal central character forces complex type. For \(w=2\), the character sum over the abelian subgroup vanishes because the squared \(C_\ell\)-character is nontrivial, and the other coset contributes \(-4\ell\). The indicator is indeed \(-1\). Either case forces real dimension divisible by four. Hence \(d\) is odd and divides \(n\).

At `NOTE.md:122–124`, \(n'\ge d\,\mathrm{rad}(d)\ge p^2\). For \(\ell\mid m\), the order of \(r\bmod\ell\) is a nontrivial odd divisor of \(d\), and twice that order divides \(\ell-1\). This proves the claimed lower bound.

**The last sentence of `NOTE.md:128` is false.** Equality also occurs for \(p=11\). Take \(H_{11}(23,121,2)\). The order of \(2\bmod23\) is \(11\), the Type I conditions hold, and the group has a free complex representation of degree \(11\). Its order is \(23\cdot121=(2p+1)p^2\). More generally, whenever \(2p+1\) is prime, choose an action of order \(p\) on \(C_{2p+1}\) and take \(n'=p^2\).

### 3. Theorem C — FIXABLE

**Volume reduction.** `NOTE.md:130–140` uses the right quantifiers. At fixed dimension and unit curvature, volume is \(\operatorname{vol}(S^{2n-1})/|\Gamma|\), and isospectrality fixes the volume. One lens witness of order strictly below the noncyclic lower bound therefore forces **every** maximum-volume pair to have cyclic groups. For even \(n\), the input at 24 is different: it excludes non-isometric isospectral pairs involving a noncyclic group below that order. The cited cyclicity and small-group rigidity results, as stated, suffice. A tie at the bound would require separate treatment.

**Parts 1 and 2 are correct.** For even \(n\ge121\), simultaneous failure gives \(6\mid n,\ 8\mid n\), and \(n\bmod9\in\{0,8\}\). Since \(3\mid n\), this gives \(9\mid n\), hence \(72\mid n\). Imposing the two alternatives modulo each of 5 and 11 gives precisely \(0,1440,1584,3024\bmod3960\).

The finite coverage can also be recovered without relying on the missing `cover_noLL.py`. Here is my arithmetic check using the sharp thresholds in Corollary A.

| Range | Check |
|---|---|
| Even \(4\le n<55\) | Orders 11 and 13 leave \(6,24,30,54\). Order 17 covers \(6,30,54\), and 19 covers 24. |
| Even \(55\le n\le120\) | Failure for \(11,13,17,19\) would require \(72\mid n\) and \(n\bmod5\in\{0,4\}\). The sole multiple of 72 fails the latter condition. |
| Odd \(3\le n<41\) | Orders 11 and 13 leave \(5,29,35\). Order 17 covers \(29,35\). The stated order-16 pair covers 5. |
| Odd \(41\le n<196\) | Failure for 13 and 17 forces \(n\equiv-1\bmod24\). Order 11 covers those candidates except \(95,119\), both covered by 19. |
| Odd \(196\le n<900\) | Failure for \(13,17,29\) forces \(168\mid n+1\). The candidates \(335,503,671,839\) are all covered by 11 or 19. |
| Odd \(900\le n\le200000\) | Step 1 already applies and gives \(32760\mid n+1\). Then \(n\ge32759>33^2\), so Step 2 applies and gives \(360360\mid n+1\), impossible in this interval. |

For the order-16 witness at \(n=5\), the level-8 multiplicities are interchanged by a unit. At level 16, clearing with \(R=2\) and scaling the doubled deficit to class 1 gives the two deficits \(2\delta_1+\delta_3\) and \(2\delta_1+\delta_5\). For \(i\le2\), the exponents in \(c_1^i c_3\) and \(c_1^i c_5\) are nonzero with absolute value at most 7, so their primitive order-16 traces vanish. Level 4 is common. A multiplier preserving the adjacent doubled classes \(\{1,3\}\) in \((\mathbb Z/16)^\times/\{\pm1\}\cong C_4\) must be the identity, which proves non-isometry.

The two advertised witnesses are particularly straightforward. At \(n=144\), use \((q,k,j,R,x,y)=(23,11,9,14,10,11)\), with \(23<24\). At \(n=935\), use \((29,14,2,67,3,4)\), with \(29<275\). Both conclusions follow on paper from Theorem A.

**Part 3 is a finite prime calculation, with no appeal to Linnik’s theorem.** At `NOTE.md:170–185`, the lcms \(32760\) and \(360360\) are correct. Step 2 uses \(3\nmid n\) to exclude residue zero modulo 33. The resulting \(n\ge360359\) suffices for Step 3. Given the stated \(M\) and the finite witnesses \(q_\ell\), Step 4 works. If \(\ell=p\), neither exceptional residue is possible. Once \(p>10^6\), failure forces every odd prime below \(10^6\) to divide \(n+1\), and \(2\mid n+1\) already.

The gap in the supplied computational record is specific. `code/linnik.py` checks the strict bound on each \(q_\ell\) using integers and primality tests, tracks the greatest multiplier, and computes \(M\) as an integer. Its final print gives \(\lfloor\log_{10}M\rfloor\), despite the label `log10 M`. It **never computes the primorial or \(\theta(10^6)\)**. The quoted value \(998484.1\ldots\), if used, has ample margin for \(n>e^{998000}\), including the subtraction of one. A cleaner certificate is to form \(P=\prod_{\ell<10^6}\ell\) and assert the integer inequality \(P>2^{1440000}\). Since \(1440000\log2>998064\), this directly gives \(P-1>e^{998000}\). That assertion is a proposed check, not a reported run.

**Part 4 follows from the explicit ERH bound supplied in the question.** `NOTE.md:189–197` needs \(q\le2(m\log m)^2\) for the relevant moduli, with natural logarithms. Substituting \(m=4\ell\) gives \(q_\ell\le32\ell^2\log^2(4\ell)\). The asymptotic result involving \(\varphi(m)\) does not supply the numerical cutoff used here. The non-strict explicit bound suffices because the next comparison is strict. I cannot authenticate the draft’s “Thm 1” locator from the supplied text.

In case (a), \(32\log^2(4p)<2p+1\) at \(p=10^6\), and \(p/\log^2(4p)\) is increasing thereafter. In case (b), take \(L=\sqrt X/(6\log X)\). For every odd prime **\(\ell\le L\)**, one has \(4\ell<X\) and
\[
32\ell^2\log^2(4\ell)\le (32/36)X<X.
\]
Failure of the staircase criterion forces \(\ell\mid n+1\), including an immediate contradiction if \(\ell=p\). Thus \(\theta(L)\le\log(n+1)\), with no endpoint or omitted-prime issue. The quoted Rosser–Schoenfeld estimate gives \(\theta(L)>0.9L\) at these large \(L\). Finally \(L\ge n^{1/4}/(6\log n)\), and \(n^{1/4}/(\log n)^2\) is increasing above \(e^8\). Checking \(n^{1/4}>14(\log n)^2\) at \(10^{65}\) therefore gives \(0.9L>\log(n+1)\) throughout the range. This supplies the contradiction.

### 4. Lean and computational scope

`lean/Staircase.lean`, theorem `Staircase.staircase`, states the correct equality in \(\mathbb C[X]\). The sum over `Ico 1 q` runs through \(1,\ldots,q-1\), and `sum_pow_mul_c` gives \(-2\cdot2^i\), precisely twice Lemma 2.1’s real trace. Primality is unnecessary for this finite-sum identity. It is used in the paper to identify the sum with twice the real-field trace. For composite \(q\), the sum includes nonunits. The theorem does not formalize the geometric step. `lean/Axioms.lean:2–3` requests the two relevant axiom reports, and both entries in `lean/AXIOMS-LOG.txt` list exactly `propext`, `Classical.choice`, and `Quot.sound`. The log itself contains no compiler or Mathlib revision identifier.

`code/cover.py` performs integer congruence and threshold tests. Its `covered` function **returns `'LL'` before trying staircase witnesses** whenever `ll24(n)` holds. In particular it returns `'LL'` for \(n=5\). Its output cannot establish the specific staircase-only coverage attributed to `num/cover_noLL.py`. The prime-list cap is harmless for positive witnesses.

`code/exact.py`, functions `level_poly` and `trace_e`, uses exact integer group-ring arithmetic and Ramanujan sums. Omitting levels 1 and 2 is valid for these equal-dimensional lens spaces with unit weights. But `level_poly` hardcodes `ex=n-cls.get(g,0)`. For \(q=29,n=935\) it constructs a polynomial of degree **12155**, not degree 3. The \(R=67\) execution claimed at `NOTE.md:168–169` is unavailable in this version. For \(q=23,n=144\), the supplied implementation uses degree 1440 and could check the witness; no run record is supplied.

`code/lens.py` evaluates floating-point features at three complex points. Exact rechecking can certify a proposed collision. It cannot recover an exact collision missed by floating-point filtering. Moreover, `irred.py` imports `lensD` and `sweep.py` imports `lens2`, neither supplied. The negative table at `NOTE.md:201–221` is therefore numerical evidence of limited deficit range, without a reproducible or certified exhaustive negative result in this package. Theorems A–C do not depend on that table.

### 5. Required fixes before publication

1. **Correct the group-theoretic text.** At `NOTE.md:111`, justify reduction from prime powers to primes. At `NOTE.md:126–128`, delete the false claim of strictness for every other \(p\), or state the general equality construction above.
2. **Make the finite coverage evidence match the proof.** At `NOTE.md:155–169`, use the arithmetic check above or supply the actual staircase-only verifier and its output. Replace the `num/` and development-tree references with the distributed paths. For the two highlighted cases, the six integer parameters above suffice as paper witnesses.
3. **Correct the exact-verification claim.** At `NOTE.md:168–169`, supply a verifier taking a common \(R\ge\max(N,N')\) and a reproducible \(R=67\) invocation, or remove the claim that the distributed code performed the degree-3 check.
4. **Certify the unconditional constant.** At `NOTE.md:176–185` and in `code/linnik.py`, assert the needed lower bound on \(M\), include the primorial comparison, and record the run with cutoff \(10^6\). Attribute the cutoff to the finite computation.
5. **Repair Remark 4.1.** At `NOTE.md:189–197`, give the verified locator and hypotheses for the explicit Bach–Sorenson inequality, use \(\le\), and include the strict downstream comparisons. The derivation above also removes the ambiguity between primes \(<L\) and \(\le L\).
6. **Qualify rigidity and novelty.** At `NOTE.md:201–221`, supply the missing search modules and runs or narrow the description to the available evidence. In the README, describe the four even classes as *left by this proof* unless their current open status is independently sourced. The conjecture as quoted concerns every maximizing pair in each fixed dimension. Credit LL24 for the small-order strategy, Álzaga–Lauret for the cited corrected rigidity input, Ikeda for the criterion and the existing \(j=1\) family, and Wolf for the classification. In particular, **on the draft’s own account of LL24 Remark 4.9**, \(935\) already has a lens witness of order at most 64. Since \(64<275\), Theorem B already settles that dimension using the prior search. The explicit order-29 witness is a separate contribution. The pasted material supports these mathematical distinctions but does not establish publication priority, the published Álzaga–Lauret metadata, or the claimed recency search.

