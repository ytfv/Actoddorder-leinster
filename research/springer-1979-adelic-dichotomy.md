# Dense or discrete in the finite adeles

**Research note, 30 December 2026.** This is informal mathematics, not checked in Lean. It sharpens the two cases of Section 5 of the [main note](springer-1979-quotient.md). It does not close the remaining step of Kourovka 19.79, and no solution is claimed.

Throughout, $H\le S=\mathrm{SL}_2(\mathbb Q)$ is a subgroup that is dense in $S_p=\mathrm{SL}_2(\mathbb Q_p)$ for every prime $p$. For the degree-two image of a group with the representation hypothesis, this is Section 4 of the main note, after the rational descent of Section 1. Write $\mathbb A_f$ for the finite adeles, $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$ and $G_f=\mathrm{SL}_2(\mathbb A_f)$, the restricted product of the $S_p$ with respect to the $\mathrm{SL}_2(\mathbb Z_p)$. Embed $H$ diagonally. A *lattice* is a finitely generated subgroup $L\subset\mathbb Q^2$ spanning $\mathbb Q^2$.

## 1. The dichotomy

**Theorem 1.** Either $H$ is dense in $G_f$, or $H$ is discrete in $G_f$.

*Proof.* Let $C$ be the closure of $H$ in $G_f$. For a prime $p$ let $N_p\le S_p$ consist of those $x$ for which the element of $G_f$ equal to $x$ at $p$ and to $1$ elsewhere lies in $C$. Then $N_p$ is closed and normalized by the projection of $C$, which contains the dense projection of $H$. So $N_p$ is normal in $S_p$. Since $\mathrm{PSL}_2(\mathbb Q_p)$ is simple, either $N_p\subseteq\{\pm1\}$ or $N_p=S_p$.

If $N_p=S_p$ for every $p$, then $C$ contains every element of finite support. These are dense in the restricted product, so $C=G_f$.

Suppose $N_p\subseteq\{\pm1\}$ for some $p$. Put $W=C\cap\mathrm{SL}_2(\widehat{\mathbb Z})$, a compact open subgroup of $C$, and $V=\pi_p(W)$, a compact subgroup of $S_p$. By Cartan's theorem $V$ is a $p$-adic Lie group; let $\mathfrak v\subseteq\mathfrak{sl}_2(\mathbb Q_p)$ be its Lie algebra. For $h\in H$ the compact open subgroups $W$ and $hWh^{-1}$ of $C$ are commensurable. Hence so are $V$ and $\pi_p(h)V\pi_p(h)^{-1}$, and $\operatorname{Ad}(\pi_p(h))\mathfrak v=\mathfrak v$. The stabilizer of $\mathfrak v$ is closed and contains a dense subgroup, so $\mathfrak v$ is invariant under all of $S_p$ and is an ideal. Thus $\mathfrak v=0$ or $\mathfrak v=\mathfrak{sl}_2$.

*The case $\mathfrak v=\mathfrak{sl}_2$ is impossible.* Here $V$ is open. Choose an open pro-$p$ subgroup $P\le V$. It is not solvable, because its Lie algebra is $\mathfrak{sl}_2$. A pro-$p$ Sylow subgroup $Q$ of $W\cap\pi_p^{-1}(P)$ maps onto $P$, since continuous surjections of profinite groups carry Sylow subgroups onto Sylow subgroups. Let $\pi'$ be the projection to the remaining places. Its kernel on $C$ is $N_p\subseteq\{\pm1\}$. For a prime $\ell\ne p$, the projection of $\pi'(Q)$ to $\mathrm{SL}_2(\mathbb Z_\ell)$ is a pro-$p$ group. It meets the pro-$\ell$ kernel of reduction modulo $\ell$ trivially, so it is a finite $p$-subgroup of $\mathrm{SL}_2(\mathbb Q_\ell)$. Embed $\mathbb Q_\ell$ in $\mathbb C$. By the classification of finite subgroups of $\mathrm{SL}_2(\mathbb C)$, this $p$-group is cyclic, or generalized quaternion when $p=2$. Either way it is metabelian. Hence $\pi'(Q)$, a subgroup of a product of such groups, is metabelian. So $Q$ is solvable, and so is $P=\pi_p(Q)$, a contradiction.

*The case $\mathfrak v=0$.* Then $V$ is discrete and compact, hence finite. Since $H$ is dense in $C$ and $W$ is open, $H\cap W$ is dense in $W$. The map $\pi_p$ is injective on $H\le\mathrm{SL}_2(\mathbb Q)$, so $H\cap W$ is finite and therefore equals $W$. Thus $C$ has a finite open subgroup, $C$ is discrete, and $C=H$. $\square$

The proof uses only density at each prime, not the representation hypothesis or the real place.

## 2. The discrete case

**Corollary 2.** Suppose $H$ is discrete in $G_f$.

1. For every lattice $L$ the stabilizer $\{h\in H:hL=L\}$ is finite. In particular $H\cap\mathrm{SL}_2(\mathbb Z)$ is finite.
2. Every element of $H$ with integral trace has finite order. Every integral trace of $H$ therefore lies in $\{0,\pm1,\pm2\}$. In particular $H$ contains no nonidentity unipotent $U$, and no element $-U$.

*Proof.* The stabilizer of $L\otimes\widehat{\mathbb Z}$ in $G_f$ is compact open, which gives (1). If $t=\operatorname{tr}h\in\mathbb Z$, then $h^2=th-1$. So $L=\mathbb Z^2+h\mathbb Z^2$ is a lattice with $hL\subseteq L$ and $h^{-1}L=(t-h)L\subseteq L$, and (1) applies. $\square$

By Remark 4(a) of the [commutator note](springer-1979-commutator.md), commutation is then transitive on the noncentral elements of $H$. Every finitely generated $K\le H$ lies in $\mathrm{SL}_2(\mathbb Z[1/T])$ for a finite set of primes $T$, and its projection to $\prod_{p\in T}S_p$ is discrete. So $K$ acts with finite stabilizers on the product of the Bruhat–Tits trees at $T$.

In the terms of Section 5 of the main note, this is exactly Case B: the archimedean group $\Gamma_\varnothing=H\cap\mathrm{SL}_2(\mathbb Z)$ is finite. The new information is that discreteness holds in the whole finite adelic group, not only at one place, and that no element of infinite order has integral trace.

## 3. The dense case

**Corollary 3.** Suppose $H$ is dense in $G_f$, and put $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z)$.

1. $G_f=HK$ for every compact open subgroup $K$. In particular $S=H\cdot\mathrm{SL}_2(\mathbb Z)$. More generally $S=H\cdot\operatorname{Stab}_S(L)$ for every lattice $L$, and $H$ acts transitively on the $S$-orbit of $L$.
2. $\Gamma$ is dense in $\mathrm{SL}_2(\widehat{\mathbb Z})$. It maps onto every $\mathrm{SL}_2(\mathbb Z/N)$, and it is infinite and Zariski dense.
3. $[S:H]=[\mathrm{SL}_2(\mathbb Z):\Gamma]$. Since $S$ has no proper subgroup of finite index, either $H=S$ and $\Gamma=\mathrm{SL}_2(\mathbb Z)$, or $\Gamma$ has infinite index in $\mathrm{SL}_2(\mathbb Z)$.
4. If $H$ contains a nonidentity unipotent $u$, then after conjugating $H$ by an element of $\mathrm{GL}_2(\mathbb Q)$ we have $u\in\Gamma$.

*Proof.* (1) For $x\in G_f$ the open set $xK$ meets $H$. If $x\in S$ and $h\in H\cap x\,\mathrm{SL}_2(\widehat{\mathbb Z})$, then $h^{-1}x\in S\cap\mathrm{SL}_2(\widehat{\mathbb Z})=\mathrm{SL}_2(\mathbb Z)$. The same argument applies to the compact open stabilizer of $L\otimes\widehat{\mathbb Z}$. (2) $\Gamma=H\cap\mathrm{SL}_2(\widehat{\mathbb Z})$ is a dense subgroup intersected with an open subgroup. Zariski density follows from commensuration, as in Section 5 of the main note. (3) By (1), $k\mapsto Hk$ maps $\mathrm{SL}_2(\mathbb Z)$ onto $H\backslash S$, and its fibres are the cosets $\Gamma k$. (4) As in Corollary 2, $u$ preserves the lattice $\mathbb Z^2+u\mathbb Z^2=g\mathbb Z^2$ with $g\in\mathrm{GL}_2(\mathbb Q)$. Replace $H$ by $g^{-1}Hg$, which has all the same properties. $\square$

So in the dense case $\Gamma$ is a thin subgroup of $\mathrm{SL}_2(\mathbb Z)$ that is dense in $\mathrm{SL}_2(\widehat{\mathbb Z})$. It has full limit set and dense commensurator $H$ in $\mathrm{SL}_2(\mathbb R)$, and is infinitely generated by Section 5 of the main note. This is exactly Case A there. The new information is that Case A forces density of $H$ in all of $G_f$, without the strong approximation theorem used in the [growth note](springer-1979-growth.md). It also shows that $\Gamma$ is dense, not merely open, in $\mathrm{SL}_2(\widehat{\mathbb Z})$.

Seen from the finite places, $H$ is indistinguishable from $S$ in the dense case. $H$ acts transitively on $S/\mathrm{SL}_2(\mathbb Z)=G_f/\mathrm{SL}_2(\widehat{\mathbb Z})$ with stabilizer $\Gamma$, so the Hecke pair $(H,\Gamma)$ has the same completion $G_f/\{\pm1\}$ and the same commutative Hecke algebra as $(S,\mathrm{SL}_2(\mathbb Z))$. Only the real place distinguishes them.

By Corollary 2, a nonidentity unipotent forces the dense case. So the unipotent route of Section 6 of the main note, and the [unit pair](springer-1979-finite-pair.md), concern only the dense case.

## 4. The critical exponent in the dense case

Let $\delta$ be the critical exponent of $\Gamma$ acting on the hyperbolic plane.

**Proposition 4.** In the dense case, if $\Gamma$ is of divergence type, then $\delta=1$.

The proof uses only the following: $\Gamma$ is discrete and non-elementary, $H$ commensurates $\Gamma$ and is dense in $\mathrm{SL}_2(\mathbb R)$, and $H$ has no nontrivial homomorphism to $(\mathbb R_{>0},\times)$. The last holds because $H$ is perfect (`Springer.perfect` in Lean).

*Proof.* For a family $\mu=(\mu_x)$ of finite measures on the circle, indexed by points of the hyperbolic plane, and $g\in\mathrm{SL}_2(\mathbb R)$, put $(g\cdot\mu)_x=g_*\mu_{g^{-1}x}$. If $\mu$ is a $\delta$-conformal density for $\Gamma$, then $g\cdot\mu$ is one for $g\Gamma g^{-1}$. Let $\mu$ be a Patterson–Sullivan density of $\Gamma$. For $h\in H$ the group $\Gamma''=\Gamma\cap h\Gamma h^{-1}$ has finite index in $\Gamma$ and in $h\Gamma h^{-1}$. So $\Gamma''$ is of divergence type with exponent $\delta$, and both $\mu$ and $h\cdot\mu$ are $\delta$-conformal densities for $\Gamma''$.

For non-elementary groups of divergence type, the $\delta$-conformal density is unique up to a scalar ([Roblin, Théorème 1.7](https://www.numdam.org/item/MSMF_2003_2_95__1_0), the Hopf–Tsuji–Sullivan theorem). Hence $h\cdot\mu=c(h)\mu$. Since this is a group action and the scalars multiply, $c:H\to\mathbb R_{>0}$ is a homomorphism, and therefore trivial.

The measure $(g\cdot\mu)_o$ at a base point $o$ is $g_*(k_g\,\mu_o)$, where the density $k_g$ comes from conformality and depends continuously on $g$. So $g\mapsto g\cdot\mu$ is weakly continuous, and $g\cdot\mu=\mu$ for all $g$ in the closure $\mathrm{SL}_2(\mathbb R)$ of $H$. Taking $g$ in the stabilizer of $o$ shows that $\mu_o$ is rotation invariant, hence a positive multiple of Lebesgue measure. Under $\mathrm{SL}_2(\mathbb R)$, Lebesgue measure transforms by the Poisson kernel to the first power, whereas $\mu$ transforms by its $\delta$-th power. Hence $\delta=1$. $\square$

This value is expected for a lattice and gives no contradiction by itself: infinite abelian covers of finite-area surfaces also have $\delta=1$. It does place a divergence-type $\Gamma$ in the range $\alpha=2\delta>1$ of the growth note, whose Part II then applies. That part depends on the unchecked arithmeticity preprint cited there.

## 5. What remains

The remaining step of 19.79 now splits into two separate questions about the degree-two image $H$.

* **Dense case.** Show that such an $H$ cannot commensurate a subgroup $\Gamma$ of infinite index in $\mathrm{SL}_2(\mathbb Z)$ that is dense in $\mathrm{SL}_2(\widehat{\mathbb Z})$. This is a special case of the Greenberg–Shalom hypothesis for $\mathrm{SL}_2(\mathbb R)$. By Proposition 4, the open subcases are convergence type, and divergence type with $\delta=1$. Every potential counterexample with a nonidentity unipotent lies here.
* **Discrete case.** Exclude a perfect, Zariski-dense $H\le\mathrm{SL}_2(\mathbb Q)$ with the representation property that is dense in $\mathrm{SL}_2(\mathbb R)$ and in every $\mathrm{SL}_2(\mathbb Q_p)$ but discrete in $\mathrm{SL}_2(\mathbb A_f)$. Such an $H$ has no unipotents, commutation is transitive on its noncentral elements, every element of infinite order has a nonintegral trace, and each finitely generated subgroup acts with finite stabilizers on a finite product of trees.

Neither question is resolved here.

## References

* T. Springer, communicated by J.-P. Serre, [Kourovka Notebook, 21st edition, Problem 19.79](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155).
* T. Roblin, [*Ergodicité et équidistribution en courbure négative*](https://www.numdam.org/item/MSMF_2003_2_95__1_0), Mém. SMF 95 (2003), Théorème 1.7.
* L. Ribes and P. Zalesskii, *Profinite Groups*, Chapter 2, for Sylow subgroups of profinite groups.
* J.-P. Serre, *Lie Algebras and Lie Groups*, Part II, for closed subgroups of $p$-adic Lie groups.
* N. Brody, D. Fisher, M. Mj and W. van Limbeek, [Greenberg–Shalom's commensurator hypothesis and applications](https://arxiv.org/abs/2308.07785).
