### Section-by-Section Verification Summary

* **§1 (Reformulation for prime $q$).** Verified. $(z-w)(z-w^{-1}) = (1-wz)(1-w^{-1}z) = z(t-(w+w^{-1}))$ for $t = z+z^{-1}$, the $l\ne 0$ sum restricts $2$-to-$1$ onto $\mathrm{Gal}(K/\mathbb{Q})\cong G$, and multiplying by $\Psi(t)^R \in \mathbb{Z}[t]$ moves inside the trace to yield (1.1). Since $\deg T(a) = |a|$ (leading term $k t^{|a|}$), $T(a)=T(a')$ forces $|a|=|a'|$.
* **§2 (Lemma 2.1, Theorem A, Corollary A).** Verified. In Lemma 2.1, $|i-2r\pm x|\in [x-i, x+i]\subset [1, 2k-1]\subset [1, q-2]$, so $q\nmid e$ and $\operatorname{Tr}_{K/\mathbb{Q}}(c_1^i c_x)=-2^i$. In Theorem A, $T(a_x)-T(a_y)=\operatorname{Tr}_{K/\mathbb{Q}}[(t-c_1)^j(c_y-c_x)]=0$ by Lemma 2.1; non-isometry holds for $j\ge 2$ (unique minimum $R-j$ at $1$) and for $j=1$ when $xy\not\equiv \pm 1\pmod q$ ($h\{1,y\}=\{1,x\}$). In Corollary A, $R\ge j \iff n\ge (k-r-1)k-(k-r)$, and for $j=1$, $xy=6\not\equiv\pm 1\pmod q$ for all primes $q\ge 11$. All Remark (i)–(ii) thresholds ($3,7,11$ for $q=11$; $41,55,89$ for $q=17,19,23$) check out.
* **§3 (Theorem B & Corollary B).** The group-theoretic and representation-theoretic proof is sound for $n\ge 3$: $Q_8\subset \Gamma$ forces $4\mid 2n$; all Sylow subgroups cyclic gives Type I $H_d(m,n',r)$ with (I.1)–(I.4); every fixed-point-free real irrep of $H_d(m,n',r)$ is the realification of $\pi_{k,l}=\mathrm{Ind}_{\langle A,B^d\rangle}^\Gamma(\chi_{k,l})$ of complex degree $d$ (for $n'/d>2$, $\pi_{k,l}\not\cong\bar\pi_{k,l}$; for $n'/d=2$, $d$ is a power of $2$ and self-dual $\pi_{k,l}$ has Frobenius–Schur indicator $-1$, still real dimension $2d$), so $d\mid n$, $d\ge 3$ is odd, $n'\ge d\operatorname{rad}(d)\ge p_d^2\ge p^2$, and any prime $\ell\mid m$ satisfies $\ell\equiv 1\pmod{2\operatorname{ord}_\ell(r)}$, hence $\ell\ge 2p_d+1\ge 2p+1$. Corollary B follows since volume is spectral. (One hypothesis omission for $n=1$; see below.)
* **§4 (Theorem C & Remark 4.1).**
  * *Even $n$:* Verified. $\mathrm{lcm}(5,6,8,9,11)=3960$; for even $n\ge 121$ (even $n\ge 89$), failing all five primes forces $n\equiv 0\pmod{72}$, $n\bmod 5\in\{0,4\}$, $n\bmod 11\in\{0,10\}$, whose four CRT solutions are indeed $0, 1440, 1584, 3024\pmod{3960}$. Even $4\le n\le 120$ all satisfy $S(q,n)$ for some $q\in\{11,13,17,19,23\}$ (hand-checkable: $n=4$ via $13$, $n=6$ via $17$, $n=8,12$ via $11$, $n=10$ via $13$, and all multiples of $6$ in $[14,120]$ that are $\equiv 0,4\pmod 5$ via $17$ or $19$). $n=144$ checks out via $q=23$.
  * *Odd $n$, Steps 1–4:* Verified. $n=5$ is covered by $L(16;1,1,3,3,5)$ and $L(16;1,1,3,3,7)$ ($16<275$), and $n=935$ by $q=29<275$. Step 1: $\mathrm{lcm}(6,8,14,18,20,26,30)=32760$, giving $p\ge 11$, $B\ge 23\cdot 121=2783$. Step 2: $q=67$ ($k=33$) gives $360360\mid n+1$, $p\ge 17$, $B\ge 35\cdot 289=10115$, $n\ge 360359\ge 600^2$. Step 3: $M > 10^{65}$ checks out ($\log_{10}M \ge 65.7$ from primes $\le 97$, prime powers $2^7,3^3,5^2,7^2,13^2$, and primes $101,107,127,131,137,139,149,163,193,199,277$ dividing $k_q$ for $q\le 1201$). Step 4: the deduction $p>10^6$ and $n+1\ge e^{\theta(10^6)}>e^{998000}$ is valid (contingent on `num/cover_noLL.py` and `num/linnik.py`), with a minor inequality-chain slip noted below.
  * *GRH (Remark 4.1):* Strategy works with massive margin, but needs an exact citation/constant and an explicit Chebyshev bound; see below.
* **§5 (Question 4.10 & open even classes).** The reformulation of rigidity at $n\equiv 0,-1\pmod k$ for prime $q$ is exact, and every $q\le 23$ (including composite $q$) indeed satisfies $n\bmod (\varphi(q)/2)\in\{0,-1\}$ on the four classes mod $3960$. However, the concluding claim that the least lens order is $\le 31$ on all four classes is **false**, and the order-$28$ group list double-counts a group.

---

### Issues

#### FIXABLE

1. **[§5, final paragraph] False claim that the least lens order is $\le 31$ for all $n\equiv 0, 1440, 1584, 3024\pmod{3960}$.**
   For $n\equiv 0$ or $1440\pmod{3960}$, we already have $15\mid n$, so Corollary A with $q=31$ ($k=15$) **always fails**. If additionally $7\mid n$ — i.e., $n\equiv 0$ or $25200\pmod{27720}$ (explicit counterexamples: $n=25200$ and $n=27720$) — then $14\mid n$ as well, so Corollary A with $q=29$ ($k=14$) **also fails**. In fact, $\mathrm{lcm}\{\varphi(q)/2 : q\le 31\} = 27720$, so at $n=27720$ (and $n=25200$, where $n\equiv -1\pmod{11}$ and $k_q\mid n$ for all other $q\le 31$) *every* $q\le 31$ has $n\bmod k_q\in\{0,-1\}$. Consequently, orders $24$–$31$ do **not** decide the conjecture for all $n$ in the four classes mod $3960$ (only for those with $n\not\equiv 0, 25200\pmod{27720}$, e.g. $n=1440$ or $n\equiv 1584, 3024\pmod{3960}$).
   *Fix:* Restrict the "$\le 31$" statement to $n\not\equiv 0, 25200\pmod{27720}$, or state more generally that for each fixed $n$ there is a prime $q$ with $n\bmod k_q\notin\{0,-1\}$ (so the conjecture at $n$ is a finite question bounded by the smallest such $q$, which is $\le 31$ away from $0,25200\pmod{27720}$).

2. **[§5, final paragraph] Duplicate group in the list of non-cyclic free-action groups of orders $24$–$31$.**
   The list gives `$Q_{28}, C_7 \rtimes C_4$`, but these are the **same** group: $\mathrm{Dic}_7 = Q_{28} = \langle a,b\mid a^{14}=1, b^2=a^7, bab^{-1}=a^{-1}\rangle$ has $A=a^2$ of order $7$ and $B=b$ of order $4$ with $BAB^{-1}=A^{-1}$, so $Q_{28}\cong C_7\rtimes C_4 = H_2(7,4,-1)$ (the unique non-cyclic fixed-point-free group of order $28$). The order-$24$ list ($SL(2,3)$, $Q_8\times C_3$, $Q_{24}$, $C_3\rtimes C_8$) is complete and non-redundant, and orders $25,26,27,29,30,31$ have none.
   *Fix:* Remove the duplicate (write `$Q_{28} \cong C_7\rtimes C_4$`).

3. **[§4, Remark 4.1 & References] Uncited GRH AP bound with unverified range/constant, and asymptotic rather than explicit contradiction at $n>10^{65}$.**
   * Remark 4.1 asserts $q_\ell < (2\ell\log 4\ell)^2$ under GRH without citation, while `[LLS15]` is marked `CHECK` in the bibliography (and omits the Corrigendum, *Math. Comp.* **86** (2017), 2551–2554). Note that $p(a,m)\le (\varphi(m)\log m)^2$ does **not** hold for all $m\ge 3$ without verifying the range of $m$ (e.g. $m=3, a=1$ has least prime $7 > (2\log 3)^2\approx 4.83$). Either cite the exact valid range and constant from `[LLS15]`+Corrigendum, or simply use Bach–Sorenson (1996, Thm. 1), $p(a,m) < 2(m\log m)^2$ for all $m\ge 2$, which gives $q_\ell < 32\ell^2(\log 4\ell)^2$; combined with Step 4's $p>10^6$, $32(\log 4p)^2 < 7400 \ll 2p+1$ still holds trivially in the $X=B$ case, and $L = \sqrt{X}/(6\log X)$ still works in the $X=2\sqrt{n}$ case.
   * In the $X=2\sqrt{n}$ case, writing "$\prod_{\ell<L,\ell\ne p}\ell\le n+1$ with $L\asymp n^{1/4}/\log n$, false for $n>10^{65}$" is an asymptotic heuristic rather than an explicit inequality. *Fix:* Cite an explicit Chebyshev lower bound (e.g. Rosser–Schoenfeld, $\theta(x) > 0.99x$ for $x\ge 10^6$); at $n=10^{65}$, $L = \sqrt{X}/(2\log X) > 1.6\cdot 10^{14}$, so $\theta(L)-\log L > 10^{14} \gg 150 > \log(n+1)$ (and $L$ increases faster than $\log(n+1)$ for all $n\ge 10^{65}$).

4. **[§0, §3 Theorem B & Corollary B, §4 Theorem C(4)] Missing $n\ge 3$ hypothesis.**
   Theorem B, Corollary B, and Theorem C(4) state "Let $n$ be odd" / "for every odd $n$" and then refer to "the least prime factor $p$ of $n$", which is undefined for $n=1$. (The conjecture itself is only stated for $n\ge 3$.)
   *Fix:* Replace "odd $n$" with "odd $n\ge 3$" in Theorem B, Corollary B, Theorem C(4), and the §0 summary.

---

#### MINOR

5. **[§4, Step 4] Slight slip in numerical chain of inequalities.**
   Step 4 first states $q_\ell < (2\ell+1)\ell^2 < 2.000001\cdot 10^{18}$, and then writes "$B > 2\cdot 10^{18} > q_\ell$" in the second bullet. The bound $2.000001\cdot 10^{18}$ is *larger* than $2\cdot 10^{18}$, so the chain doesn't literally connect as written. The conclusion $q_\ell < B$ is still true either directly via $q_\ell < (2\ell+1)\ell^2 < (2p+1)p^2 = B$ (since $\ell < 10^6 < p$), or via $t\le 99 \implies q_\ell < 4\cdot 10^8 < 2\cdot 10^{18} < B$.

6. **[§4, Remark 4.1] Minor exposition details.**
   * $q_\ell$ was only defined in Step 4 for *odd* primes $\ell$; for $\ell=2$, $2\mid n+1$ holds trivially because $n$ is odd, which should be noted before taking $\prod_{\ell<L, \ell\ne p} \ell \le n+1$.
   * Under the standing contradiction assumption (no $q<B$ has $S(q,n)$), $\ell=p$ cannot have $q_p<X$ either, so excluding $\ell\ne p$ from the product is unnecessary (though harmless).
   * In the $X=B\le 2\sqrt{n}$ case, citing "the computation of Step 4 for $p<70$" is slightly awkward since Step 4 already establishes $p>10^6 > 70$; if the intention is to keep Remark 4.1 independent of the $10^6$ run, say "by direct check for $p<70$" (or just use Step 4's $p>10^6$).

7. **[§5] Undefined "levels" terminology for composite $q$.**
   Section 1 develops (1.1) only for prime $q$, whereas Section 5 includes composite $q\in\{15,16,20,21,22\}$ in the table and refers to "all levels" and "collisions at the top level alone... that the lower levels remove" without defining the multi-level decomposition of $F_s(z)$ for composite $q$ (splitting the sum over $l$ by $\gcd(l,q)$). Add a one-sentence explanation.

8. **[Title & References] Draft-level polish.**
   * The title says "the Lauret–Linowitz conjecture for odd dimensions $2n-1\equiv 1\pmod 4$" without qualifying "under GRH" (or "up to $e^{998000}$").
   * Two explicit `CHECK` placeholders remain in the bibliography (`[Ik97]`, whose key says 1997 while the text cites 1988/1989, and `[LLS15]`).
   * Note that Step 1 and Step 2 only require $n\ge 33^2 = 1089$, so the computer check in `num/cover_noLL.py` actually only needs to run up to $1088$ rather than $2\cdot 10^5$ (not an error, just a nice simplification).

---

OVERALL: CORRECT WITH FIXES
