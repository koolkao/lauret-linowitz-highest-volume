### Q1. Literature context
Pole-order analysis of Ikeda’s generating function $F_L(z)$ at primitive $q$-th roots of unity goes back to Ikeda (*Ann. Sci. ÉNS*, 1980) and underlies later lens-space isospectrality work (e.g., Lauret–Miatello–Rossetti 2016; DeFord–Doyle 2018). The fact that $\max N$ is a spectral invariant (no leading-coefficient cancellation at $z=e^{2\pi i/q}$) follows directly from the positivity argument below; I cannot verify a specific theorem number in those papers without checking them.

---

### Q2. Proof of the Claim and why the $q$-adic approach fails

**Proof (positivity at the extremal real embedding).**
Fix the standard real embedding $\xi = e^{2\pi i/q}$. Every $x \in G = (\mathbb{Z}/q)^\times/\{\pm 1\}$ has a unique representative in $\{1,\dots,k\}$. For every $x \in G \setminus \{1\}$,
$$0 < \frac{2\pi}{q} < \frac{2\pi x}{q} \le \pi\frac{q-1}{q} < \pi.$$
Since $\cos\theta$ is strictly decreasing on $[0,\pi]$, we have $c_1 > c_x$ for all $x \in G \setminus \{1\}$. Evaluating $T(a)$ at $c_1$ gives
$$T(a)(c_1) = \sum_{h \in G} \prod_{g \in G} (c_1 - c_{hg})^{a_g} = \sum_{\substack{h \in G \\ a_{h^{-1}} = 0}} \prod_{g \neq h^{-1}} (c_1 - c_{hg})^{a_g}.$$
Every factor in every surviving term has $hg \neq 1$, hence $c_1 - c_{hg} > 0$. Since $\min a = 0$, the sum is nonempty, so $T(a)(c_1) > 0$. As $\Psi$ is the minimal polynomial of $c_1$ over $\mathbb{Q}$, $\Psi \nmid T(a)$. (Equivalently, $\operatorname{ord}_\Psi T(a) = \min a$; the same proof works for any composite $q \ge 3$ using $G=(\mathbb{Z}/q)^\times/\{\pm 1\}$.) $\square$

**Why the $q$-adic approach fails.**
At the unique prime $\mathfrak{q}=(2-c_1)$ of $\mathcal{O}_K$ above $q$, we have $2-c_x \equiv x^2(2-c_1) \pmod{\mathfrak{q}^2}$, so $c_1-c_x \equiv (x^2-1)(2-c_1)\pmod{\mathfrak{q}^2}$. Letting $y=h^2$ run over the subgroup $H=(\mathbb{F}_q^\times)^2$ of order $k$,
$$\frac{T(a)(c_1)}{(2-c_1)^{|a|}} \equiv \sum_{y \in H} \prod_{g \in G} (g^2 y - 1)^{a_g} \equiv k \sum_{\substack{0 \le j \le |a| \\ k \mid j}} [y^j]\!\prod_{g \in G}(g^2 y - 1)^{a_g} \pmod{\mathfrak{q}}.$$
- For $|a| < k$, only $j=0$ contributes, giving $k(-1)^{|a|} \not\equiv 0 \pmod q$, so the $q$-adic proof succeeds.
- For $|a| = k$, both $j=0$ and $j=k$ contribute, yielding $k\bigl((-1)^k + \prod_g g^{2a_g}\bigr) \pmod q$, which vanishes whenever $\prod_g g^{2a_g} \equiv (-1)^{k+1} \pmod q$ — e.g. $a = k e_1$ for any $q \equiv 3 \pmod 4$, or $a = \frac{k}{2}(e_1 + e_g)$ (with $g$ generating $G$) for $q \equiv 1 \pmod 4$, $q \ge 13$.

---

### Q3. Why $|a| \equiv 1 \pmod k$ resists pairs $T(a)=T(a')$

Summing over $(\mathbb{Z}/q)^\times$ gives
$$2T(a)(t) = q\, W_a(t) - (t-2)^n, \qquad W_a(t) := [\xi^0]\!\prod_{g \in G}(t - \xi^g - \xi^{-g})^{a_g} \in \mathbb{Z}[t],$$
where $n=|a|$. Thus $T(a)=T(a') \iff W_a = W_{a'}$. Three structural effects separate $|a|\equiv 1 \pmod k$ from the other regimes:

1. **Small $n \in \{2,\dots,k-1\}$ is underdetermined and has explicit families.** For every $n \in \{3,\dots,k-1\}$ ($q \ge 7$) and $n=2$ ($q \ge 11$), $(t-\xi-\xi^{-1})^{n-1}$ uses only frequencies $\xi^m$ with $|m| \le k-2$, so neither $x=k-1$ nor $x=k$ hits $\xi^0$; hence $a=(n-1)e_1+e_{k-1}$ and $a'=(n-1)e_1+e_k$ satisfy $T(a)=T(a')$. By contrast, $n=1$ is trivially a single $G$-orbit.

2. **Threshold shift at $n \ge k$.** The simplex $\{a:\min a = 0, |a|=n\}$ has $k-2$ free integer parameters ($O(n^{k-2})$ orbits), while $W_a$ imposes $n-1$ integer equations (coefficients of $t^{n-2},\dots,t^0$, whose sizes grow exponentially in $n$). Thus $n=k$ ($|a|\equiv 0\pmod k$) sits right at the overdetermination threshold — explaining an isolated coincidence at $q=23, n=11$ — whereas the first nontrivial $n \equiv 1 \pmod k$ is already $n=k+1$, strictly overdetermined, and becomes rapidly more overdetermined as $n$ increases.

3. **Subgroup lifts are also blocked at $|a|\equiv 1 \pmod k$.** When $k$ is composite and $H < G$ has order $d$ ($L=K^H$, $[L:\mathbb{Q}]=m=k/d$), any $H$-inequivalent seeds $a_0, a'_0$ with $\operatorname{Tr}_{K/L}(f_{a_0}) = \operatorname{Tr}_{K/L}(f_{a'_0})$ lift via any $H$-invariant $b$ (keeping $\min=0$) to pairs $T(a_0+b)=T(a'_0+b)$ of size $|a_0|+rd$. For instance, at $q=29, H=\langle 4\rangle$ ($d=7, m=2$), $a_0=e_1+e_2$ and $a'_0=e_1+e_3$ both have $H$-trace $7t^2+t-1$, yielding infinite pairs $a_0+r\mathbf{1}_H$ at $|a|=7r+2$ ($r\ge 1$). Reaching $|a|\equiv 1\pmod k$ this way requires $|a_0|\equiv 1\pmod d$; since the Gaussian periods form a $\mathbb{Q}$-basis of $L$, the $t^{|a_0|-1}$ coefficient fixes all coset sums, making $|a_0|=1$ trivial, while the next seed $|a_0|=d+1$ already imposes $dm = k$ rational equations.
