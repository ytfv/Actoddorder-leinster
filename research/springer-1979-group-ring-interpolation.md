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


## An exact sparse-interpolation bridge

There is a precise condition under which simultaneous interpolation
actually recovers a group element.

Let \(X\in\mathrm{SL}_2(\mathbb Q)\), and suppose a virtual element
\(x=\sum_{i=1}^s c_i h_i\) (distinct \(h_i\in H\), nonzero rational or
integer coefficients) has augmentation 1 and satisfies
\[
 \sum_i c_i\operatorname{Sym}^j(h_i)=\operatorname{Sym}^j(X)
 \quad (1\le j\le N).
\]
Every polynomial of total degree at most \(N\) in the four matrix entries
has the same weighted evaluation on the \(h_i\) as at \(X\).
Indeed, degree-\(k\) monomials are matrix coefficients of the \(k\)-fold
tensor power of the natural representation, whose irreducible summands
are symmetric powers of degrees at most \(k\) by the Clebsch–Gordan
decomposition. The augmentation handles degree zero.

If \(X\notin H\), for each \(i\) choose a coordinate entry on which
\(X\) differs from \(h_i\). The product of the \(s\) corresponding
linear coordinate differences vanishes at all support points but
not at \(X\). This contradicts the above interpolation if \(s\le N\).
Consequently **any** simultaneous interpolant supported on at most
\(N\) distinct image matrices proves \(X\in H\).

There is a stronger bound in the unipotent-free case.
Two distinct points of \(H\) cannot lie with \(X\) on a single affine
line: the restriction of the determinant polynomial minus one to a
line has degree at most two; having three distinct zeros forces the
entire line into \(\mathrm{SL}_2\). Then after left multiplication by
one of those points' inverses the line contains \(I\) and a distinct
point \(I+Z\) with \(\det(I+tZ)=1\) identically. This forces
\(\operatorname{tr}Z=\det Z=0\), so \(I+Z\) is a nonidentity unipotent
of \(H\), contrary to the hypothesis.

Thus, if \(X\notin H\) and \(H\) is unipotent-free, partition any finite
support into pairs and at most one singleton. For each pair choose a
linear polynomial vanishing on both points but nonzero on \(X\):
such a polynomial exists exactly because \(X\) is outside their affine
line. A coordinate difference works for the singleton. Their product
has degree \(\lceil s/2\rceil\), giving a contradiction when \(s\le 2N\).
In particular, for \(X=U(1)\) every virtual interpolant under the
unipotent-free hypothesis must use at least \(2N+1\) distinct support
points.

Unconditional sparse-interpolation target (sufficient for one
nonidentity unipotent): find \(N\ge1\) and such a simultaneous
interpolant for \(X=U(1)\) supported on at most \(2N\) distinct image
matrices. To obtain UnitPair without relying on the Wang theorem one
could instead produce sparse interpolants with support at most \(N\)
for both \(X=U(1)\) and \(X=J\) in the same rational realization.
The full ring-span result supplies interpolants but **no required
support bound** (a rational linear algebra bound grows cubically in
\(N\)). This is a genuinely additional sparsity/geometry condition,
not a solved step.
