# 19.79 assuming the two-parabolic theorem

**Research note, 30 December 2026.** This makes exact, in Lean, how far the arithmeticity theorem for two-parabolic groups would carry Kourovka 19.79. The theorem enters only as the named hypothesis `TwoParabolic.Hypothesis`, so nothing here is unconditional. No solution of 19.79 is claimed.

## The hypothesis

For a rational number $q$ write $L(q)=\begin{pmatrix}1&0\\q&1\end{pmatrix}$ and $U(x)=\begin{pmatrix}1&x\\0&1\end{pmatrix}$.

**Hypothesis (H).** If $0<q<4$ and $t$ is the denominator of $q$, then $U(1/t^k)\in\langle U(1),L(q)\rangle$ for every $k\ge0$.

Status of (H):

* It follows from Theorem 1.1 of Z. Wang, [*Arithmeticity of rational two-parabolic groups*](https://hexagonmath.org/2612.02352v1) (December 2026). That theorem identifies $\langle U(1),L(q)\rangle$ for $0<|q|<4$ with the subgroup of $\mathrm{SL}_2(\mathbb Z[1/t])$ fixing $e_1$ modulo the numerator. That subgroup contains $U(\mathbb Z[1/t])$. The preprint is marked as primarily AI-generated and unrefereed. It says both main theorems are formalized in Lean 4, but the Lean project is not part of the posted source and has not been checked here.
* It is a published theorem when $t=p$ is prime and the numerator is $1,2,3$ or $4$. This is Proposition 5.1 of [Nyberg-Brodda](https://arxiv.org/abs/2312.11258). His group $\langle L(1),U(r/p)\rangle$ is the congruence subgroup of $\mathrm{SL}_2(\mathbb Z[1/p])$ that is lower unitriangular modulo $r$. Conjugation by $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and then by $\mathrm{diag}(1,-1)$ carries it to $\langle U(1),L(r/p)\rangle\supseteq U(\mathbb Z[1/p])$. The case $q=1/n$ is elementary.

## The theorem

Let $G$ satisfy the representation hypothesis, $\rho$ be irreducible of degree two and $\chi=\operatorname{tr}\rho$. For $u$ of trace two, the *slope* of $a$ is $s=\chi(ua)-\chi(a)$, and by the [commutator note](springer-1979-commutator.md)
$$
\chi(u\cdot aua^{-1})=2-s^2 .
$$

**Theorem (`TwoParabolic.quotient_iff_elliptic`).** Assume (H). Then $G$ has a quotient isomorphic to $\mathrm{SL}_2(\mathbb Q)$ if and only if there are $u,a\in G$ with $\chi(u)=2$ and slope $s$ satisfying $0<s^2<4$. Equivalently, some element of trace two times a conjugate of itself has trace in $(-2,2)$, and the product is not of trace two.

Compare the unconditional criterion `quotient_iff_reciprocal_square`, which needs $s^2=1/m^2$ exactly. Under (H) an open condition on the real size of one slope replaces this exact arithmetic one.

## Proof

*The forward direction* takes $u\mapsto U(1)$ and $a\mapsto J$, with slope $1$.

*The integral case.* If $s$ is an integer then $s=\pm1$, which is the unit pair.

*Rescaling.* Otherwise descend to a rational form with $\rho(u)=U(c)$ and image $H=\varphi(G)$. The slope of $a$ is $c\gamma$, where $\gamma=\varphi(a)_{21}$. Write $g=\varphi(a)$ and $\alpha=g_{11}$. Conjugation by
$$
P=\begin{pmatrix}\gamma&-\alpha\\0&c\gamma\end{pmatrix}
$$
sends $U(x)$ to $U(cx)$ and $L(s^2)$ to $gU(-c)g^{-1}$, both elements of $H$. So (H) puts $U(c/t^k)$ in $H$ for every $k$, where $t$ is the denominator of $s^2$, and $t\ge4$. This is `TwoParabolic.step`.

*Every prime.* Fix a prime $p$ and $m>0$. The Lean theorem `unbounded_differences` gives $a'$ whose slope $q'$ satisfies $|mq'|_p>1$. Choose $K$ with $|q'|<t^K$. For the element $U(c/t^K)$ of trace two, the slope of $a'$ is $\sigma=q'/t^K$, and $0<\sigma^2<1$. Applying (H) again puts $U\bigl(c/(t^K\operatorname{den}(\sigma)^2)\bigr)$ in $H$. Writing $\sigma=N/D$ in lowest terms,
$$
q'=\frac{1}{t^KD^2}\cdot N\,t^{2K}D ,
$$
and the second factor is an integer. Hence $b=1/(t^KD^2)$ satisfies $|mb|_p\ge|mq'|_p>1$.

*All roots.* The rationals $x$ with $U(cx)\in H$ form an additive group. By the previous step it contains elements of arbitrarily large $p$-adic norm for every $p$. The Lean lemma `Local.full_additive` then makes it all of $\mathbb Q$. So $U(c)$ has every root in $H$, and `quotient_iff_all_roots` gives the quotient. $\square$

## What remains

Under (H) the remaining step is to produce an element $u\ne1$ of trace two and an $a$ with $\chi(u\cdot aua^{-1})\in(-2,2)$.

* If $\rho(G)$ contains a nonidentity unipotent and is dense in $\mathrm{SL}_2(\mathbb R)$, such an $a$ exists. Conjugate $\rho(u)$ to $U(1)$ and pick $a$ with lower left entry $\gamma$ satisfying $0<|\gamma|<2$. Density in $\mathrm{SL}_2(\mathbb R)$ is argued in Section 4 of the [main note](springer-1979-quotient.md) but is not in Lean.
* The existence of a nonidentity unipotent is the open core of the problem. It is the unipotent-free case treated by the [bending note](springer-1979-centralizer-bending.md) and by the commensurator reduction of the main note.

So, granting (H) and real density, 19.79 is equivalent to: $\rho(G)$ contains an element $\ne I$ of trace two.
