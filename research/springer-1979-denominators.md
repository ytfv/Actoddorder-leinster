# A uniform bound for arbitrary denominators

**Supplement to the [growth argument](springer-1979-growth.md), 30 December 2026.** This is a mathematical argument outside Lean. It addresses the range where the repeated-quotient comparison stops giving a strict inequality. The statement below does not require the arithmeticity preprint. Its application to a potential counterexample via the preceding growth argument depends on that argument.

Let $H\le\mathrm{SL}_2(\mathbb Q)$, $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z)$, and let $D(x)$ be the least positive denominator of all four entries. Write $\|x\|=\max_{ij}|x_{ij}|$, $B(T)=\{g\in\Gamma:\|g\|\le T\}$ and
$$
\alpha=\limsup_{T\to\infty}\frac{\log |B(T)|}{\log T}.
$$

**Proposition.** If $\Gamma$ is Zariski dense and $0<\alpha\le1$, then for each fixed $K\ge1$ and $\epsilon>0$ we have
$$
\#\{x\in H:D(x)=D,\ \|x\|\le K\}\ll_{\Gamma,K,\epsilon} D^{2-\alpha/48+\epsilon}
\quad(D\ge 1).
\tag{1}
$$
The prime divisors of $D$ can be arbitrarily numerous and large. In particular an exponent above $2-\alpha/48$ along any sequence of denominators is incompatible with this range. The estimate gives no saving for finite $\Gamma$.

## 1. A counting lemma in the ambient rational group

For unit vectors $v,w\in\mathbb R^2$ and $D^{-1/6}\le\eta\le1$, we claim
$$
\#\{x\in\mathrm{SL}_2(\mathbb Q):Dx\text{ integral},\ \|x\|\le K,\
       |v^t xw|\le\eta\}\ll_{K,\epsilon} D^{2+\epsilon}\eta.
\tag{2}
$$
We give details because uniformity in composite $D$ is useful.

Permute rows and columns to put a largest entry at the bottom left. For $Dx=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$, we have $|c|\asymp_K D$ and $ad-bc=\pm D^2$. There are only finitely many permutations and signs. Work in the coordinates $(a,c,d)/D$ on this part of the determinant hypersurface. The remaining entry is recovered by division by $c$.

Call $c$ exceptional if $(c,D^2)>D^{1/6}$, writing parentheses for a positive gcd. There are $O_{K,\epsilon}(D^{5/6+\epsilon})$ such integers by summing over divisors of $D^2$. For any fixed $c$, split solutions according to $e=(a,c)$, which divides $D^2$. For each $e$ there are $O_K(D/e)$ choices for $a$, and $d$ lies in one class modulo $|c|/e$, giving $O_K(e)$ choices. The contribution of all exceptional $c$ to the whole compact region is $O_{K,\epsilon}(D^{11/6+\epsilon})$, after decreasing the auxiliary divisor-bound exponents.

For the other $c$, consider a box of side $\eta$ in the three normalized coordinates. Fix $c$ and $e$, and put $q=|c|/e$, $N=\pm D^2/e$. The two remaining intervals $I,J$ for $a/e,d$ have cardinalities $O_K(\eta D/e), O_K(\eta D)$ respectively. We count
$$
i\in I,\quad j\in J,\quad (i,q)=1,\qquad j\equiv N i^{-1}\pmod q.
$$
When $\eta D\ge q$, trivial counting gives $O_K(\eta^2D)$. Otherwise both intervals have length $O_K(q)$ and the bound is
$$
O_{K,\epsilon}\left(\frac{|I||J|}{q}
            +q^{1/2+\epsilon}(N,q)^{1/2}\right).
\tag{3}
$$
To see (3), expand both interval functions by finite Fourier inversion modulo $q$. The zero mode contributes at most $|I||J|/q$. The remaining sums are Kloosterman sums $S(m,nN;q)$. Use the [Weil bound, equation (5.1) here](https://msp.org/ant/2018/12-7/ant-v12-n7-s.pdf#page=40),
$$
|S(m,nN;q)|\le \tau(q)\sqrt{q(m,nN,q)} .
$$
Here $\tau$ counts divisors. Each normalized Fourier coefficient is $O_K(1/(1+|m|))$ for centered representatives, by the geometric series. For $m\ne0$, bound the gcd by $(m,q)$. The sum of $(m,q)^{1/2}/|m|$ over nonzero centered representatives is $O(\tau(q)\log(2q))$ by splitting over divisors. For $m=0,\ n\ne0$ use $(nN,q)\le(n,q)(N,q)$. The terms with one frequency zero also follow from the Ramanujan sum formula. This proves (3) using the divisor bound.

The error in (3) is $O_{K,\epsilon}(D^{7/12+\epsilon})$ since $(N,q)\le(c,D^2)\le D^{1/6}$. This is absorbed in $O_{K,\epsilon}(\eta^2 D^{1+\epsilon})$. Summing over $e$ and over the $O_K(\eta D)$ values of $c$ in the box gives $O_{K,\epsilon}(D^{2+\epsilon}\eta^3)$ per box for the nonexceptional part.

Finally $O_K(\eta^{-2})$ boxes suffice. In a fixed enlarged compact region of the determinant hypersurface the strip $|v^t xw|\le C_K\eta$ has volume $O_K(\eta)$ uniformly in the two vectors. Indeed left and right orthogonal changes of coordinates reduce the functional to the first entry. Its differential on the hypersurface never vanishes, since the normal matrix has rank two whereas the functional has rank one. Compactness gives the volume estimate by local coordinate charts. The coordinates with $|c|/D$ bounded away from zero have bounded derivatives and volume densities bounded above and below. All grid boxes meeting the strip are contained in an enlarged strip as above for sufficiently small $\eta$. For larger $\eta$ a bounded number suffice. Adding back the exceptional part proves (2).

## 2. How many integral translates can overlap?

Let $\Lambda_0=\mathrm{SL}_2(\mathbb Z)$ and let $F_D$ be the set of left cosets $u\Lambda_0$ represented by the matrices counted on the left of (1). Each such coset has bounded multiplicity in this set of representatives, since $u^{-1}u'$ is integral of norm at most $2K^2$ when the cosets agree.

All integral left translates of $F_D$ lie in a universe of size $O_\epsilon(D^{2+\epsilon})$. A coset is determined by the lattice of columns of $Du$, of index $D^2$ in $\mathbb Z^2$, since the determinant fixes the orientation. Hermite normal form counts at most $\sum_{d\mid D^2}d$ such lattices.

If $w\in\Gamma$ and $L=\|w\|\le D^{1/12}$, we have
$$
|F_D\cap w F_D|\ll_{K,\epsilon,\Gamma}D^{2+\epsilon}L^{\alpha-2+\epsilon}.
\tag{4}
$$
Indeed, in each overlap take representatives $u,v$ of height at most $K$ with $wu=vz$, $z\in\Lambda_0$. Then $z=v^{-1}wu$ belongs to $\Gamma$ and $\|z\|\asymp_K L$. There are $O_{\Gamma,K,\epsilon}(L^{\alpha+\epsilon})$ choices for $z$. For fixed $w,z$, the condition $\|wuz^{-1}\|\le K$ forces $|v_1^tu v_2|\ll_K L^{-2}$, using a longest row of $w$ and a longest column of $z^{-1}$, each normalized to unit length. Apply (2). If the strip width is larger than one, $L$ is bounded and the ambient coset bound suffices. This proves (4).

## 3. Summation at the critical exponent

Put $T=D^{1/24}/2$ and $M=|B(T)|$, with $D$ sufficiently large. For $h,k\in B(T)$, $\|h^{-1}k\|\le 2T^2\le D^{1/12}$. For fixed $h$, the number of choices of $k$ with $\|h^{-1}k\|\in[L,2L)$ is $O_{\Gamma,\epsilon}(L^{\alpha+\epsilon})$. Thus the sum of (4) over one dyadic level for this $h$ is at most
$$
O_{\Gamma,K,\epsilon}(D^{2+\epsilon}L^{2\alpha-2+2\epsilon}).
$$
Because $\alpha\le1$, summing the levels and decreasing the starting $\epsilon$ gives
$$
\sum_{h,k\in B(T)}|h F_D\cap k F_D|
\ll_{\Gamma,K,\epsilon} M D^{2+\epsilon}.
$$
Cauchy–Schwarz on the ambient coset universe now gives $|F_D|\ll_{\Gamma,K,\epsilon}D^{2+\epsilon}M^{-1/2}$.

For completeness, $M=T^{\alpha+o(1)}$ holds on all scales. Choose a finite set $\mathcal W\subset\Gamma$ spanning the real matrix algebra by Zariski density. For $x$ in an integral shell $R\le\|x\|<2R$ and $y\in B(t)$ choose $w\in\mathcal W$ so that $z=xwy$ satisfies $\|z\|\gg\|x\|\|y\|$, by expressing the four matrix units in this span. Then $\|x^{-1}z\|\ll\|z\|/R$. For two possible first factors $x,x'$ the integral matrix $x^{-1}x'$ is bounded. Indeed choose a column $v$ of $z$ with an entry of absolute value $\|z\|$ and let $a,b$ be any columns of $x,x'$. Both $\det(a,v)$ and $\det(b,v)$ are $O(\|z\|/R)$ by the bounds for $x^{-1}z$ and $(x')^{-1}z$. The identity $\det(a,b)v=\det(v,b)a+\det(a,v)b$ gives $\det(a,b)=O(1)$. This bounds the multiplicity of $z$ by a fixed constant, as $x,w,z$ determine $y$. If $b_R$ counts the shell, we have $b_R|B(t)|\le C|B(CRt)|$ for a fixed $C$. Iterate with arbitrarily large fixed dyadic $R$ for which $b_R\ge R^{\alpha-\epsilon}$. Monotonicity between consecutive powers of $CR$ gives the asserted all-scale exponent. This proves (1).

The argument bounds the number of elements at a specified denominator. It supplies no lower bound at those denominators from the representation hypothesis. Establishing such a lower bound, or excluding the small-exponent and finite-intersection cases otherwise, remains necessary for this route.
