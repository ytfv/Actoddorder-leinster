# A commutator form of the finite criterion for Kourovka 19.79

**Research note, 30 December 2026.** This restates the [finite trace criterion](springer-1979-finite-pair.md) as a condition on one commutator, and says exactly what a nonidentity unipotent gives in the same terms. Sections 1–3 are checked in [Springer/Quotient.lean](../Springer/Quotient.lean). Section 4 consists of informal remarks. The existence question of 19.79 remains open, and no solution is claimed.

Let $G$ satisfy the representation hypothesis, let $\rho$ be an irreducible representation of degree two and let $\chi=\operatorname{tr}\rho$. Write $[x,y]=xyx^{-1}y^{-1}$.

## 1. Traces along an element of trace two

Fix $u\in G$ with $\chi(u)=2$ and put $s(a)=\chi(ua)-\chi(a)$, the *slope* of $a$. The skein relation $\chi(xy)+\chi(x^{-1}y)=\chi(x)\chi(y)$ gives, for all $a\in G$ and $n\ge0$,
$$
\chi(u^na)=\chi(a)+n\,s(a),\qquad \chi(u^n)=2,\qquad \chi(u^{-1}a)-\chi(a)=-s(a).
$$
Indeed $\chi(u\cdot ub)+\chi(b)=2\chi(ub)$, so consecutive differences are constant. The Fricke identity with $\chi(u)=2$ gives
$$
\chi([u,a])=4+\chi(a)^2+\chi(ua)^2-2\chi(a)\chi(ua)-2=2+s(a)^2 .
$$
Applying this to $u^{-1}$ and using $\chi(u\cdot aua^{-1})+\chi(u^{-1}\cdot aua^{-1})=\chi(u)\chi(aua^{-1})=4$ gives
$$
\chi(u\cdot aua^{-1})=2-s(a)^2 .
$$
These hold for any function satisfying the three identities of `TraceLaw`, with no representation in sight. Lean: `TraceLaw.shear_progression`, `shear_power`, `shear_inverse`, `shear_commutator`, `shear_conjugate`.

All values of $\chi$ are rational, so $\chi([u,a])-2$ is the square of a rational number (`commutator_excess_square`).

## 2. The criterion as one commutator

**Theorem.** The following are equivalent.

1. Some normal subgroup $N$ of $G$ satisfies $G/N\simeq\mathrm{SL}_2(\mathbb Q)$.
2. There are $u,a\in G$ with $\chi(u)=2$ and $\chi([u,a])=3$.
3. There are $u,a\in G$ with $\chi(u)=2$ and $\chi(u\cdot aua^{-1})=1$.
4. There are $u,a\in G$ and an integer $m\ge1$ with $\chi(u)=2$ and $\chi([u,a])=2+1/m^2$.

Lean: `quotient_iff_commutator`, `quotient_iff_order_six`, `quotient_iff_reciprocal_square`, all reducing to `quotient_iff_unit_pair`.

*Proof.* By Section 1, condition 2 says $s(a)=\pm1$. If $s(a)=-1$, replace $u$ by $u^{-1}$, which has trace two and slope $+1$. This is the unit pair. Conditions 2 and 3 are equivalent because the two traces add to four. Under condition 4 we have $s(a)^2=1/m^2$. The element $u^m$ has trace two and slope $m\,s(a)=\pm1$, so condition 2 holds for $(u^m,a)$. $\square$

In condition 3 the element $\rho(u\cdot aua^{-1})$ has determinant one and trace one, so it has order six. In the quotient one can take $u\mapsto U(1)$ and $a\mapsto J$, where $U(1)\,JU(1)J^{-1}=\begin{pmatrix}0&1\\-1&1\end{pmatrix}$.

## 3. What a nonidentity unipotent gives

For $\chi(u)=2$ the following are equivalent (`nontrivial_iff_commutator`).

* $\rho(u)\ne I$.
* $\chi([u,a])\ne2$ for some $a\in G$.

The forward direction uses the adapted basis of the finite criterion, in which $s(a)$ is the nonzero shear parameter. The converse is immediate. Hence (`unipotent_iff_commutator`) the image contains a nonidentity unipotent exactly when some commutator with a trace-two element has trace $2+s^2$ with $s\ne0$.

So the whole remaining content of 19.79 can be described by the rational numbers
$$
\Sigma=\{\,s(a)\ :\ u,a\in G,\ \chi(u)=2\,\}.
$$
The quotient exists if and only if $\Sigma$ contains $\pm1/m$ for some $m\ge1$. A nonidentity unipotent exists if and only if $\Sigma\ne\{0\}$. Neither statement has been derived from the representation hypothesis.

Section 10 of the [main note](springer-1979-quotient.md) shows that, for one fixed $u$ with $\rho(u)\ne I$, the slopes generate $\mathbb Q$ as an abelian group. Section 11 there gives a free subgroup of $\mathrm{SL}_2(\mathbb Q)$ in which the same additive statement holds, but which has no unit pair. In that group the slopes at $U(1)$ are the lower left entries, and the nonzero ones have absolute value at least $\sqrt8$. For other trace-two elements the same section excludes a pair through an element of order four. Thus additive information about the slopes cannot by itself produce condition 4.

The [two-parabolic note](springer-1979-two-parabolic.md) makes the role of Wang's arithmeticity theorem exact. Taking one consequence of it as an explicit hypothesis, Lean proves that the quotient exists as soon as $\Sigma$ contains some $s$ with $0<s^2<4$ (`TwoParabolic.quotient_iff_elliptic`). That preprint has not been independently checked.

## 4. Remarks on possible counterexamples (informal, not in Lean)

**(a) Commutative transitivity.** Suppose $H=\rho(G)$ contains no nonidentity unipotent. If $x\in H\setminus\{\pm I\}$, then $x$ has two distinct eigenvalues. Otherwise $x$ or $-x$ would be a nonidentity unipotent, since $(-U)^2=U^2\ne I$ for a nonidentity unipotent $U$. Every element commuting with $x$ preserves both eigenlines of $x$. Hence commutation is an equivalence relation on $H\setminus\{\pm I\}$, and centralizers of noncentral elements are abelian. Two elements with a common eigenvector commute, since their commutator is unipotent. Equivalently, $\chi([g,h])=2$ forces $\rho(g)\rho(h)=\rho(h)\rho(g)$. A counterexample would therefore give a perfect, Zariski-dense subgroup of $\mathrm{SL}_2(\mathbb Q)$ without finite quotients in which commutation is transitive on noncentral elements. This is a statement in $\mathrm{SL}_2$. In $\mathrm{PSL}_2$ anticommuting elements of order four can break transitivity.

**(b) Uniform finite rigidity.** Assume the rational descent of Section 1 of the main note, so $H\le\mathrm{SL}_2(\mathbb Q)$ is countable and has the representation property itself. For every finitely generated $K\le H$ there is a finitely generated $K'$ with $K\le K'\le H$ such that every homomorphism $\sigma:K'\to\mathrm{SL}_2(\mathbb C)$ satisfies either $\operatorname{tr}\sigma=\chi$ on $K$ or $\operatorname{tr}\sigma=2$ on $K$.

This sharpens Section 3 of the main note from one element to a whole finitely generated subgroup, and the proof is the same. Let $W$ be the finite set of words of length at most three in fixed generators of $K$. The traces on $W$ determine the trace function of any $\mathrm{SL}_2(\mathbb C)$ representation of $K$. Take matrix variables $X_g$ for $g\in H$ with the determinant and multiplication equations. Add variables $w_x,w'_x$ for $x\in W$ subject to
$$
\sum_{x\in W}(\operatorname{tr}X_x-\chi(x))\,w_x=1,\qquad
\sum_{x\in W}(\operatorname{tr}X_x-2)\,w'_x=1 .
$$
A solution in a countable field of characteristic zero would give a representation of $H$ into $\mathrm{SL}_2(\mathbb C)$ whose trace on $K$ is neither $\chi$ nor $2$. Every irreducible one has character $\chi$, and every reducible one is trivial by perfectness. Hence the ideal is the unit ideal, some finite subsystem is already inconsistent, and its finitely many indices generate $K'$ together with $K$.

So a counterexample would be a directed union of finitely generated subgroups of $\mathrm{SL}_2(\mathbb Q)$, each rigid relative to the earlier ones in this sense. Each of them is residually finite, so this property must come from the way they are nested.
