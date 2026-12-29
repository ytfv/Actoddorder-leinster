# Springer's quotient question and dense commensurators

**Kourovka Notebook 19.79. Research note, 29 December 2026.** Sections 1–6 give a conditional affirmative answer. Section 7 gives an exact criterion in Lean. The [finite trace criterion](springer-1979-finite-pair.md) reduces the same question to two equations on a single pair in $G$. A [separate growth argument](springer-1979-growth.md) addresses a further class of possible counterexamples. No unconditional proof or counterexample is claimed.

Write $S=\mathrm{SL}_2(\mathbb Q)$ and $S_v=\mathrm{SL}_2(\mathbb Q_v)$, with $\mathbb Q_\infty=\mathbb R$. A subgroup $D$ **commensurates** $\Gamma$ if for every $d\in D$ the group $\Gamma\cap d\Gamma d^{-1}$ has finite index in both groups. A lattice is a discrete subgroup of finite covolume.

**Reduction.** Suppose that a group $G$ has exactly one isomorphism class of irreducible complex representations in each positive finite dimension. If $G$ has no quotient isomorphic to $S$, then at some place $v$ there is a subgroup $\Gamma\le S$ with all the following properties.

* In $S_v$ it is discrete, Zariski dense, infinitely generated and of infinite covolume.
* Its commensurator in $S_v$ contains a rational subgroup $H$ dense in $S_v$ and in $\mathrm{SL}_2(\mathbb R)$, with no nontrivial finite quotient.
* If $v=\infty$ one can take $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z)$. Otherwise one can take $\Gamma=H\cap\mathrm{SL}_2(\mathbb Z[1/m])$ for an integer $m$ divisible by the prime $v$.

Thus the rank-one cases of the Greenberg–Shalom hypothesis for these rational subgroups would suffice for an affirmative answer. The reduction does not require the hypothesis to hold in products, or in higher rank. It also does not use the recent preprint on two-parabolic groups.

## 1. The rational image

Let $\rho$ be the irreducible two-dimensional representation. The only one-dimensional representation is trivial. Since a nonzero abelian group has a nontrivial character into $\mathbb C^\times$ (extend a character of a nonzero cyclic subgroup by divisibility), $G$ is perfect. In particular $\det\rho=1$. Applying any field automorphism of $\mathbb C$ to the matrices preserves irreducibility. Uniqueness fixes every trace under every such automorphism, so all the traces belong to $\mathbb Q$.

The image is infinite. Otherwise each trace is a rational algebraic integer of absolute value at most two. The possible element orders are $1,2,3,4,6$, by diagonalizing a finite-order determinant-one matrix. Cauchy's theorem and Burnside's two-prime theorem would make the image solvable, contrary to perfectness and irreducibility. An infinite proper algebraic subgroup of $\mathrm{SL}_2(\mathbb C)$ is solvable, as is seen by taking the normalizer of its positive-dimensional connected component (a torus, a unipotent group or a Borel). Hence the image is Zariski dense.

Every $\operatorname{Sym}^j\rho$ is irreducible by density and has dimension $j+1$. For $j>0$ its image is infinite. Uniqueness in all dimensions now excludes every nontrivial finite quotient of $G$, since such a quotient has a nontrivial irreducible complex representation.

Here is the descent to $\mathbb Q$. Choose four image matrices $X_i$ forming a complex basis of $M_2(\mathbb C)$, possible by density. Their trace Gram matrix $(\operatorname{tr}(X_iX_j))$ is rational and invertible. Pairing any image matrix with this basis shows that its coordinates are rational. Consequently the rational span is a four-dimensional central simple algebra $A$ over $\mathbb Q$, since after scalar extension it is $M_2(\mathbb C)$. The image lies in its reduced norm-one group.

If $A$ ramified at a finite prime $p$, the local norm-one group would be compact. Indeed the reduced norm form of a division algebra is anisotropic, so on the compact unit sphere its absolute value has a positive minimum. This bounds the norm-one set. A compact $p$-adic matrix group preserves a lattice and is residually finite by reduction modulo powers of $p$. This contradicts the absence of finite quotients. Quaternion reciprocity gives an even number of ramified places, leaving none. The classification of rational quaternion algebras therefore gives $A\simeq M_2(\mathbb Q)$. After an invertible complex change of basis we may take

$$
H=\rho(G)\le S .
$$

This change of basis exists since every complex algebra automorphism of $M_2(\mathbb C)$ is inner.

## 2. The target is exactly surjectivity of this image

If $\varphi:G\twoheadrightarrow S$ exists, its natural complex representation is irreducible, so it has the same trace as $\rho$ on every element. Equality of these traces gives a rational linear operator $F$ taking $\varphi(g)$ to $\rho(g)$ for all $g$. Indeed a basis of four elements of $\varphi(G)$ has a nonsingular trace Gram matrix. Their corresponding $\rho$-matrices have the same Gram matrix and give a basis. Pairings with these bases determine the coordinates of every other group element.

The operator $F$ preserves products by bilinearity and preserves trace, hence determinant by $2\det X=(\operatorname{tr} X)^2-\operatorname{tr}(X^2)$. It maps $S$ onto $S$. Thus $H=S$. The converse follows from the first isomorphism theorem. In particular, a proper $H$ would itself be a counterexample, since its irreducibles pull back along $G\twoheadrightarrow H$ and its symmetric powers give existence in all dimensions.

## 3. A finite obstruction to virtually free approximations

There is an element $h\in H$ with $|t|>2$, where $t=\operatorname{tr}h$. Otherwise the pairings with the four basis matrices in Section 1 would bound every matrix entry. Then the compact closure of $H$ in $\mathrm{SL}_2(\mathbb R)$ would preserve a positive definite inner product by averaging and be conjugate into $\mathrm{SO}(2)$.

There exists a finitely generated subgroup $K\le H$ containing $h$ such that

$$
\operatorname{tr}\sigma(h)\in\{2,t\}
\qquad\text{for every }\sigma:K\to\mathrm{SL}_2(\mathbb C).
$$

First, this holds for $H$. An irreducible representation pulls back to $\rho$ up to equivalence, and a reducible one has trivial diagonal characters. For passage to $K$, take matrix variables $X_g$ for $g\in H$, impose the determinant-one and multiplication equations and adjoin one more variable $z$ subject to

$$
z(\operatorname{tr}X_h-2)(\operatorname{tr}X_h-t)=1 .
$$

These are countably many polynomial equations over $\mathbb Q$. If each finite subset had a complex solution, the generated ideal would be proper. Quotienting by a maximal ideal yields a countable characteristic-zero field, which embeds in $\mathbb C$ by choosing a transcendence basis. This would give a forbidden representation of $H$. A finite inconsistent subsystem therefore exists. Use its finitely many indices and $h$ as generators of $K$.

**This $K$ is not virtually free.** A finitely generated virtually free group is the fundamental group of a finite graph of finite groups. Any representation of such a group into $\mathrm{SL}_2(\mathbb C)$ can be deformed to a unitary representation. For clarity, work with the path groupoid, using identity transports on a spanning tree initially. Choose bases of determinant one at each vertex in which its finite group acts unitarily, by averaging inner products. Each directed edge has a determinant-one transport $A$ intertwining two unitary actions of the edge group. In the polar decomposition $A=UP$, $A^*A$ commutes with the source action, hence so does $P$. The transports $UP^s$ for $s$ decreasing from one to zero still intertwine. Use inverse transports for reversed edges. This gives representations on loops based at one vertex throughout, since it preserves the defining edge relations. At the start the original representation is recovered up to conjugacy, and at the end every loop acts unitarily.

Applied to the inclusion of $K$, the trace of $h$ would move continuously in $\{2,t\}$ from $t$ to a value in $[-2,2]$, which is impossible.

## 4. Local density

The group $H$ cannot be finitely generated. A finite generating set would place it in $\mathrm{SL}_2(\mathbb Z[1/m])$ for some $m$, where reduction at suitable primes separates any nonidentity matrix from the identity. Also $H$ is unbounded at every finite prime, since a bounded subgroup has compact closure and is residually finite there.

The image of $K$ is nondiscrete in each $S_p$. Otherwise it acts on the Bruhat–Tits tree with finite vertex stabilizers. A torsion-free subgroup of finite index then acts freely and is free. The action preserves vertex types, so there are no inversions. To see that such a subgroup exists, reduce a finite generating set at a prime $\ell\ge5$ avoiding the denominators. A torsion element in the kernel must have trace $2$ by the list of rational torsion traces, and is the identity.

If $H$ were discrete in $S_\infty$, a torsion-free subgroup of finite index in $K$ would be a surface group. Its quotient surface must be compact since the fundamental group of a noncompact surface is free. But a discrete overgroup of a cocompact lattice has finite index over that lattice. This would make $H$ finitely generated.

For each place the Lie algebra of the closure of $H$ is thus nonzero by the closed subgroup theorem. It is invariant under $\operatorname{Ad}H$. Zariski density over each local field follows from rationality and complex Zariski density, by scalar extension of the linear constraints on coefficients of polynomials of each fixed degree. Hence the Lie algebra is a nonzero ideal of $\mathfrak{sl}_2$, so the closure is open. Over $\mathbb R$ connectedness finishes the argument.

Over $\mathbb Q_p$ the closure contains a principal congruence subgroup $K_p(a)$, normal in $\mathrm{SL}_2(\mathbb Z_p)$. Its unbounded elements admit Cartan decompositions $k_1\operatorname{diag}(p^n,p^{-n})k_2$ for arbitrarily large $n$. Conjugating $K_p(a)$ by these elements and passing to a convergent subsequence of the left compact factors shows that the closure contains a conjugate of the whole lower unipotent group. In this basis it still contains $K_p(a)$, hence an upper unipotent with a nonzero parameter. These generate $S_p$ by elementary elimination. This proves local density.

## 5. A single discrete group with a dense commensurator

For a finite set of primes $T$ write

$$
\Gamma_T=H\cap\mathrm{SL}_2(\mathbb Z[1/p:p\in T]).
$$

Choose $T$ minimal by inclusion with $\Gamma_T$ infinite. Such a set exists by taking the denominators of $h$. Every rational determinant-one matrix commensurates the ambient localized integral group. Indeed clearing the denominators of the matrix and its inverse shows that conjugation takes a sufficiently deep principal congruence subgroup into the localized integral group, and the same holds in the other direction. Intersecting with $H$ shows that $H$ commensurates $\Gamma_T$.

The identity component of the complex Zariski closure of $\Gamma_T$ is normalized by $H$, since finite-index subgroups have the same identity component of their Zariski closures. The component has positive dimension. Simplicity of the Lie algebra and density of $H$ give Zariski density of $\Gamma_T$.

**Case A.** If $T$ is empty, $\Gamma_T$ is discrete in $S_\infty$. If it were a lattice, it would have finite index in $\mathrm{SL}_2(\mathbb Z)$. Here is a proof that this forces $H=S$.

Write $U(x)$ and $L(x)$ for the upper and lower elementary shears. For some integer $m>0$ we have $U(m\mathbb Z),L(m\mathbb Z)\subset H$. In the finite adelic group the closure $C$ of $H$ therefore contains the one-place subgroups $U(m\mathbb Z_p),L(m\mathbb Z_p)$ supported at each $p$, by the Chinese remainder theorem. The closed group $C\cap S_p$, with $S_p$ supported at $p$, is normalized by the dense projection of $H$ to $S_p$. Hence it is normal in $S_p$. Conjugating those shears by diagonal matrices gives all parameters in $\mathbb Q_p$, so $C$ contains every one-place group. Finite-support elements are dense in the restricted product. Thus $C$ is the entire finite adelic group.

It follows that every $x\in S$ lies in $H\,\mathrm{SL}_2(\mathbb Z)$, by intersecting $H$ with the open coset $x\prod_p\mathrm{SL}_2(\mathbb Z_p)$. Thus $[S:H]=[\mathrm{SL}_2(\mathbb Z):\Gamma_T]$ is finite. But $S$ has no nontrivial finite quotient because the generating shear groups are divisible abelian. The coset action forces $H=S$.

If $H$ is proper, $\Gamma_T$ therefore has infinite covolume. Its limit set is nonempty and closed. Passing to finite index leaves the limit set unchanged, so the dense commensurator preserves it. The limit set is therefore the whole circle. A finitely generated Fuchsian group of the first kind has finite area. Thus $\Gamma_T$ is infinitely generated.

**Case B.** If $T$ is nonempty, choose any $p\in T$. Then

$$
\Gamma_T\cap\mathrm{SL}_2(\mathbb Z_p)=\Gamma_{T\setminus\{p\}}
$$

is finite. Hence $\Gamma_T$ is discrete in $S_p$. It cannot be a lattice there. Otherwise apply Theorem C of Bader, Furman and Shaker with the dense commensurating group $H$ and its real projective action on the circle. The action of $\Gamma_T$ is non-elementary. In fact the real closure is noncompact and has no invariant finite subset by Zariski density, and an invariant probability would concentrate on at most two points by taking a sequence of unbounded matrices normalized to a rank-one limit. The group $S_p$ has no infinite discrete quotient by simplicity of its nondiscrete projective quotient. The theorem would give a continuous epimorphism $S_p\to\mathrm{PSL}_2(\mathbb R)$. This is impossible. A sufficiently small open subgroup would map trivially since real Lie groups have no small subgroups, giving an infinite discrete quotient.

Finally the minimal invariant subtree of $\Gamma_T$ is the whole Bruhat–Tits tree. It is the convex hull of the axes of the hyperbolic elements, unchanged under passage to finite index and therefore invariant under the dense commensurator. A finitely generated group with this minimal subtree would act cocompactly, since the translates of the finitely many segments joining a vertex to its generator translates form a connected invariant subtree. This contradicts infinite covolume.

This proves the reduction in both cases.

## 6. The unipotent test and the outstanding problem

Independently, Theorem 1.2 of Wang's December 2026 preprint gives a short test if one accepts that result. A real-dense rational subgroup with a nonidentity unipotent is rationally conjugate to a congruence subgroup over a localization of $\mathbb Z$. The inverted primes are precisely the unbounded ones. For $H$ these are all primes. Over $\mathbb Q$ the congruence condition is vacuous, so $H=S$. Conversely $S$ contains nonidentity unipotents. In determinant one and dimension two the condition is precisely the existence of $g$ with $\rho(g)\ne I$ and $\operatorname{tr}\rho(g)=2$.

The missing step is to force such an element, or rule out both cases of Section 5 by some other method. Dense projections do not themselves give membership in a specified conjugacy class. Neither the general commensurator hypothesis nor a solution of 19.79 is proved here.

## 7. A conjugacy criterion without rational descent as an input

Let $\rho:G\to\mathrm{GL}_2(\mathbb C)$ be any irreducible representation and let $J=\rho(G)$. Under the representation hypothesis, the following are equivalent.

1. $G$ has a quotient isomorphic to $\mathrm{SL}_2(\mathbb Q)$.
2. There is a single $X\ne I$ in $J$ such that, for every integer $n>0$, some $B_n\in J$ satisfies
   $$B_nX=X^{n^2}B_n.$$

This equivalence uses only degrees one and two. It is proved in Lean as `quotient_iff_square_powers`. The following proof does not use the results on commensurators or the two-parabolic theorem.

**Proof.** A quotient gives an irreducible two-dimensional complex representation by the standard inclusion. Uniqueness identifies this with $\rho$ up to change of basis. In the quotient use $X=U(1)$ and $B_n=\operatorname{diag}(n,1/n)$.

Conversely, all determinants are one by uniqueness in dimension one. Put $t=\operatorname{tr}X$. The relation for $n=2$ gives
$$
0=\operatorname{tr}(X^4)-t=(t-2)(t+1)(t^2+t-1).
$$
If $t=-1$, Cayley–Hamilton gives $X^2+X+I=0$. If $t^2+t-1=0$, it gives $X^4+X^3+X^2+X+I=0$. Thus either exception implies $X^{15}=I$. The relation for $n=15$ would conjugate $X$ to $I$. We conclude $t=2$.

Choose a nonzero column $v$ of $X-I$. Since $(X-I)^2=0$, we have $Xv=v$. By irreducibility some $A\in J$ has $Av$ independent of $v$. In the basis $(v,Av)$ we have $X=U(c)$ with $c\ne0$ and $A$ has first column $(0,1)^t$. All traces are rational by uniqueness and the fixed-field argument in Section 1. Here that suffices for descent. For $Y\in J$, using row and column indices $1,2$,
$$
c=\operatorname{tr}(XA)-\operatorname{tr}(A),\qquad
Y_{21}=\frac{\operatorname{tr}(XY)-\operatorname{tr}(Y)}c,\qquad
Y_{22}=(YA)_{21}.
$$
Now $Y_{11}=\operatorname{tr}(Y)-Y_{22}$ and $Y_{12}=(YA)_{11}$. In particular every matrix in this basis is rational. This argument works for any single nonidentity trace-two element, even before the rescaling relations are used.

The identity $B_nU(c)=U(n^2c)B_n$ forces $(B_n)_{21}=0$ and $(B_n)_{11}=n^2(B_n)_{22}$. Hence $B_n^{-1}U(c)B_n=U(c/n^2)$. If $x/c=m/n$ with $m\in\mathbb Z$ and $n>0$, the $(mn)$-th power gives $U(x)$. All upper shears together with $A$ generate $S$ by the elementary calculation in the Lean file. Taking the kernel gives the required normal subgroup. $\square$

It remains to derive condition 2 from the representation hypothesis. Even though two tests suffice to force trace two, the elementary proof of surjectivity uses the other tests to fill the rational root group.

## Lean scope

[Springer/Quotient.lean](../Springer/Quotient.lean) uses matrices in a chosen basis. The predicate `Irred` says that for every nonzero column and every nonzero row, at least one group element gives a nonzero matrix coefficient. This is irreducibility because a nonzero proper invariant subspace contains a nonzero column and is annihilated by a nonzero row. Conversely the span of an orbit annihilated by a nonzero row is a proper invariant subspace.

The checks include the following results.

* `det_one` and `rational_trace` derive determinant one and rationality of all the irreducible characters. The latter includes the fixed-field calculation over the complex numbers.
* `quotient_iff_surjective_of_irred` proves Section 2 for an irreducible complexification of a given rational form.
* `unipotent_of_quotient` proves necessity directly in the original degree-two representation.
* `rational_form_of_unipotent` descends that representation to rational matrices assuming a single nonidentity trace-two witness.
* `quotient_iff_square_powers` proves the equivalence in Section 7. It does not assume a rational form, a density theorem, or Wang's result.
* `quotient_iff_unit_pair` gives the finite criterion. `quotient_iff_all_roots` and `quotient_iff_small_power` give the two versions using roots and rational bounds.
* `short_powers`, `free_orbit_bound` and `shear_bound` concern the discrete step of the [growth argument](springer-1979-growth.md).

Unconditional quaternion descent, the argument on virtually free groups, the local and commensurator arguments, Wang's theorems, and the analytic counting argument are outside the Lean file. The representation hypothesis alone has not been shown to imply `SquarePowers`.

## References

* [Kourovka Notebook, 21st edition, Problem 19.79](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155), proposed by T. Springer and communicated by J.-P. Serre.
* D. Kohel, [Hecke module structure of quaternions](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/hecke.pdf), Theorem 2.4.
* A. Karrass, A. Pietrowski and D. Solitar, *Finite and infinite cyclic extensions of free groups*, 1973. See also the [graph-of-groups formulation in Section 1.1 here](https://people.math.osu.edu/lafont.1/JDSS-VirtuallyFreeV3.pdf).
* J.-P. Serre, *Trees*, for group actions on trees and graphs of groups.
* [Encyclopedia of Mathematics, Fuchsian group](https://encyclopediaofmath.org/wiki/Fuchsian_group), for the finite-area criterion.
* U. Bader, A. Furman and A. Shaker, [Superrigidity, Weyl groups, and actions on the circle](https://arxiv.org/abs/math/0605276), Theorem C.
* N. Brody, D. Fisher, M. Mj and W. van Limbeek, [Greenberg–Shalom's commensurator hypothesis and applications](https://arxiv.org/abs/2308.07785), Hypothesis 1.1.
* Z. Wang, [Arithmeticity of rational two-parabolic groups](https://hexagonmath.org/2612.02352v1), Theorem 1.2, preprint.
