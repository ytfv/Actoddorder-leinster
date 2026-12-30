# Integral group-ring interpolation (Dec 30)

This follows the user's valid observation at 04:07 UTC that the integer
span of the rational degree-two image is the full matrix algebra.
The argument generalizes to simultaneous interpolation in every finite
collection of distinct nontrivial symmetric powers. This is a stronger
linear-span result, **not** a proof of the required group-element
existence.

## Finite rank modulo a prime

If \(A\) is an additive subgroup of a rational vector space of finite
dimension \(D\), then \(A/pA\) is an \(\mathbb F_p\)-vector space of
dimension at most \(D\). Indeed, any \(D+1\) elements of \(A\) admit a
nonzero rational linear dependence. Clear denominators and divide out
the gcd of its integer coefficients. At least one resulting coefficient
is nonzero modulo \(p\), giving a nontrivial linear relation in \(A/pA\).
Hence the latter is finite, including when \(A\) is not finitely generated.

## A general ring theorem

Let \(K\) be a perfect group with no nontrivial finite quotient,
\(B\) a finite-dimensional semisimple algebra over \(\mathbb Q\),
and \(r:K\to B^\times\) a representation. Assume that the
\(\mathbb Q\)-linear span of \(r(K)\) is \(B\), and that in each simple
factor of \(B\), the projected representation is nontrivial. Then
\[
 {\mathbb Z}[r(K)] = B,\qquad
 \operatorname{span}_{\mathbb Z}\{r(g)-1:g\in K\}=B.
\]

Proof. Write \(R=\operatorname{span}_{\mathbb Z}r(K)\), a unital subring
of \(B\), and \(I=\operatorname{span}_{\mathbb Z}\{r(g)-1:g\in K\}\).
It is a two-sided ideal of \(R\), since
\(r(h)(r(g)-1)= (r(hg)-1)-(r(h)-1)\) and similarly on the right.
Its rational span is a two-sided ideal of \(B\).
It has nonzero projection on every simple factor by the assumption,
so it is all of \(B\). Clearing denominators in an expression for
\(1_B\) gives \(d1_B\in I\) for some positive integer \(d\).

Fix a prime \(p\). The finite-rank observation implies that \(R/pR\)
is a finite ring. The group homomorphism from \(K\) to its unit group
is trivial, so \(I\subseteq pR\).
For \(x=r(g)\), \(y=r(h)\),
\[
 xyx^{-1}y^{-1}-1 =
 \big((x-1)(y-1)-(y-1)(x-1)\big)x^{-1}y^{-1}.
\]
If every \(r(g)-1\) lies in \(p^nR\), then every commutator differs
from 1 by an element of \(p^{2n}R\). The property is closed under
products and inverses (or use the normal congruence subgroup).
Perfectness therefore gives \(I\subseteq p^{2n}R\).
Starting at \(n=1\) yields \(I\subseteq p^mR\) for every \(m\).

Write \(d=p^e d'\), \(p\nmid d'\). Since \(d1_B\in p^{e+1}R\),
cancellation in the rational algebra gives \(d'1_B\in pR\).
Bézout with \(p\) gives \(1_B\in pR\), hence \(R=pR\).
Every prime has this property; \(R\) is divisible and therefore a
rational linear subspace of \(B\). Since its rational span is \(B\),
we obtain \(R=B\). Now \(I\) is an ideal of \(B\) with nonzero
projection on every simple factor, so \(I=B\). \(\square\)

Only the finite-quotient hypothesis and perfectness were used in the
integrality upgrade once the rational span and nontrivial factors
were known.

## Application to the Springer representation

After rational descent, let \(H\leq\mathrm{SL}_2(\mathbb Q)\) be
the image in the degree-two irreducible representation. For any
\(N\ge2\), put
\[
 B_N=\prod_{d=2}^N M_d(\mathbb Q),\qquad
 r_N(h)=\big(\operatorname{Sym}^{d-1}(h)\big)_{d=2}^N .
\]
Each factor is nontrivial and irreducible over \(\mathbb C\). Burnside's
theorem implies that the complex group algebra surjects onto each
matrix factor. The distinct dimensions give distinct maximal
two-sided kernels. The Chinese remainder theorem for pairwise
comaximal two-sided ideals gives surjectivity onto the product
(use induction, since products of two-sided ideals lie in their
intersection). Equivalently, this is simultaneous density on
pairwise nonisomorphic simple modules. Consequently the rational
linear span of \(r_N(H)\) is \(B_N\) by scalar extension.

Apply the ring theorem. For every finite tuple of rational matrices
\((A_2,\ldots,A_N)\) there is an element
\(x=\sum_g n_g g\in\mathbb Z[G]\) with
\[
 \sum_g n_g=0,\qquad
 \operatorname{Sym}^{d-1}\rho(x)=A_d\quad(2\le d\le N),
\]
where the actions are extended linearly from group elements.
Indeed \(I=B_N\) produces \(x\) as an integer combination of \(g-1\).
By adding a suitable multiple of the identity, augmentation can be
prescribed arbitrarily. More precisely the combined map
\[
 \mathbb Z[G]\longrightarrow
 \mathbb Z\times\prod_{d=2}^N M_d(\mathbb Q)
\]
given by augmentation and these representations is surjective.

This is simultaneous **integral interpolation** of the irreducibles.
It recovers the user's group-ring witnesses and gives arbitrary exact
finite-dimensional matrix coefficients, with independent prescribed
augmentation. It does not provide group elements realizing the
tuple, not even in a single factor. A group element must be group-like;
linear combinations generally are not. The required missing step
remains finding actual \(u,a\in G\) satisfying UnitPair, or establishing
an equivalent contradiction in the proper rational subgroup.
