# Centroid-plus-one-witness obstruction in every degree

**Status:** Unconditional characteristic-zero lemma, with an elementary proof. A standard-library exact-rational regression checks every endpoint assignment through degree 12. This is a restriction on complete witness assignments, not a solution of the unrestricted Casas–Alvero conjecture.

## Theorem

Let \(f\in\mathbb C[X]\) be monic of degree \(n\geq 3\). Suppose \(0\) and \(1\) are distinct roots of \(f\), and the centroid of the roots of \(f\), counted with multiplicity, is \(0\). Then it is impossible that, for every \(1\leq j\leq n-2\), at least one of \(0,1\) is a root of \(f^{(j)}\).

Equivalently, in a nontrivial complex Casas–Alvero polynomial, no complete choice of common-root witnesses for derivative orders \(1,\ldots,n-1\) can use only the centroid and one other root.

## Proof

The centroid condition is equivalent to the vanishing of the \(X^{n-1}\) coefficient. Under the hypotheses, write
\[
f(X)=X^n+\sum_{k=2}^{n-1}c_kX^{n-k}.
\]
There is no constant term because \(f(0)=0\).

For every \(j=1,\ldots,n-2\), choose \(\epsilon_j\in\{0,1\}\) such that
\[
f^{(j)}(\epsilon_j)=0.
\]
We first show that for this fixed endpoint assignment the affine linear system in \(c_2,\ldots,c_{n-1}\), given by \(f(1)=0\) and these \(n-2\) derivative equations, has at most one solution.

Indeed, the difference \(h\) of two solutions has degree at most \(n-2\), satisfies \(h(0)=h(1)=0\), and satisfies
\[
h^{(j)}(\epsilon_j)=0 \qquad(1\leq j\leq n-2).
\]
If \(h\) were nonzero, one of its real and imaginary parts would be a nonzero real polynomial with the same properties. Replace \(h\) by that real polynomial.

Rolle's theorem gives a zero of \(h'\) strictly between 0 and 1. The imposed condition at \(\epsilon_1\) gives a second, distinct zero of \(h'\) at an endpoint. Inductively, whenever \(h^{(j)}\) has an interior zero and an endpoint zero, Rolle gives an interior zero of \(h^{(j+1)}\), while the imposed condition at \(\epsilon_{j+1}\) gives an endpoint zero. In particular \(h^{(n-2)}\) has a zero. Since it is constant, it is identically zero, so \(\deg h\leq n-3\). Descending through the remaining derivative equations now gives \(h^{(n-3)}=\cdots=h'=0\), and \(h(0)=0\) gives \(h=0\).

Thus the affine system has at most one solution. Its equations have real coefficients, so if a complex solution \(f\) existed, its coefficientwise conjugate would be another solution. Uniqueness forces \(f=\overline f\): the polynomial is real.

We may therefore apply Rolle's theorem to \(f\) itself. Its roots at 0 and 1 give an interior zero of \(f'\); the assigned derivative condition gives an endpoint zero of \(f'\). Repeating the same argument, \(f^{(n-2)}\) has both an interior zero and an endpoint zero. Rolle then gives a zero \(\xi\in(0,1)\) of \(f^{(n-1)}\).

But \(f\) is monic and its \(X^{n-1}\) coefficient is zero. Therefore
\[
f^{(n-1)}(X)=n!X,
\]
whose only zero is 0. This contradicts \(0<\xi<1\). \(\square\)

## Witness-cover consequence

For any monic degree-\(n\) polynomial, the \((n-1)\)-st derivative is a nonzero linear polynomial whose unique root is the centroid. Hence every complete witness assignment necessarily includes the centroid label.

If all derivatives of orders \(1,\ldots,n-2\) were also witnessed at the centroid, all Taylor coefficients of orders \(0,\ldots,n-1\) there would vanish, giving \(f=(X-c)^n\). Otherwise a nontrivial Casas–Alvero polynomial has at least one additional witness label. The theorem above rules out the possibility that this is the only additional label.

**Conclusion:** every complete witness assignment of a nontrivial degree-\(n\) Casas–Alvero polynomial uses at least three distinct root labels. This is independent of the number of roots, the multiplicity profile, and any degree bound.

## Exact regression

`centroid_two_label_obstruction.py` builds the endpoint system over \(\mathbb Q\), performs Gauss–Jordan elimination using `fractions.Fraction`, and extracts a rational row-combination certificate of inconsistency for each assignment. It checks all \(2^{n-2}\) assignments for each degree from 3 through the requested bound. The default bound is 12.

The finite regression is only a check on the coefficient formula and endpoint indexing. The Rolle/uniqueness proof above establishes the theorem for every \(n\geq3\).

## Conditional global arithmetic connection

The current branch's `cross_prime_marked_witness_sieve.md` records a finite-place lemma asserting that the full root diameter equals the diameter of every complete selected witness set. **Only conditional on that local lemma**, the following number-field reformulation is immediate.

Let \(K\) contain the root labels and let \(\mathcal O_K\) be its ring of integers. For a complete witness set \(W\), define the ideals
\[
I_{\rm roots}=(a_i-a_j: i<j),\qquad
I_W=(w-w': w,w'\in W,\ w\ne w').
\]
Equality of the local minimum valuations at every nonzero prime ideal gives
\[
I_{\rm roots}=I_W.
\]
Since the centroid \(c\) belongs to \(W\), this can be written
\[
I_{\rm roots}=(w-c:w\in W,\ w\ne c).
\]
In particular every centered root \(a_i-c\) belongs to this ideal, so the centered coefficient of degree \(n-j\), being an elementary symmetric sum of products of \(j\) centered roots counted with multiplicity, belongs to \(I_W^j\).

The unconditional three-label theorem means that \(I_W\) is generated by at least two centroid-to-witness differences for every complete assignment. This reformulation is a global algebraic constraint, but it is **not** yet a contradiction: the ideal is generated collectively, not necessarily by any one witness difference. For example, the integer differences 2 and 3 generate the unit ideal although neither alone does. No archimedean upper bound or further universal restriction on \(I_W\) is established here.

## Remaining obstacle

The result rules out witness covers of size one or two, but permits covers of size three or more, with no bound independent of \(n\). The unrestricted problem still allows the number of distinct roots and the minimum witness-cover size to grow. A next step would need to combine the three-label obstruction with the finite-place cluster constraints in a way that forces incompatible requirements on the *same* marked derivative orders, or yields an archimedean bound on the witness-difference ideal.

## Geometric corollary: at least two interior root labels

Let \(K\) be the convex hull of the distinct roots of a nontrivial CA polynomial, taken in its affine hull. Its root centroid \(c\) is in the relative interior of \(K\): it is a convex combination of all root labels with strictly positive weights, and a supporting affine functional attaining its extremum at the centroid would have to attain it at every root, contradicting the definition of the affine hull.

We use the boundary form of Gauss–Lucas. If \(P\) is a nonconstant complex polynomial whose roots lie in \(K\), and \(z\) is on the relative boundary of \(K\), then
\[
P'(z)=0\quad\Longrightarrow\quad P(z)=0.
\]
For a full-dimensional hull, choose a supporting line through \(z\). If \(P(z)\ne0\), the logarithmic derivative
\[
\frac{P'(z)}{P(z)}=\sum_{\alpha}\frac{m_\alpha}{z-\alpha}
\]
has, after rotating the supporting normal to the real axis, nonnegative real part term-by-term and strictly positive real part from any root off the supporting line; it therefore cannot be zero. If the affine hull is a line, a relative-boundary point is an endpoint and the same argument uses the direction of the segment. Iterating this fact through \(P=f,f',\ldots,f^{(j-1)}\) shows:
\[
z\in\partial_{\rm rel}K,\quad f^{(j)}(z)=0
\quad\Longrightarrow\quad
\operatorname{mult}_z(f)\ge j+1.
\tag{3}
\]
All roots of each derivative remain in \(K\) by Gauss–Lucas, so every iteration uses the same supporting face.

**Claim.** Every nontrivial complex CA polynomial has at least two distinct root labels in the relative interior of \(K\).

**Proof.** The centroid \(c\) is one such label. Suppose it is the only one, and let \(M\) be the maximum root multiplicity.

If a root of multiplicity \(M\) is \(c\), then \(f^{(j)}(c)=0\) for \(1\le j<M\). For \(M\le j\le n-2\), (3) rules out every boundary root as a witness, so the only possible witness is \(c\). The \((n-1)\)-st derivative also vanishes at \(c\), since its unique root is the centroid. Thus all derivatives of orders \(1,\ldots,n-1\) vanish at \(c\); together with \(f(c)=0\), Taylor's formula gives \(f=(X-c)^n\), contrary to nontriviality.

Otherwise choose a maximum-multiplicity root \(b\ne c\). It lies on the relative boundary. For every \(1\le j<M\), \(b\) is a root of \(f^{(j)}\) by its multiplicity. For every \(M\le j\le n-2\), (3) rules out all boundary labels as witnesses, leaving only \(c\). The \((n-1)\)-st derivative is witnessed at \(c\) as well. Hence the complete witness assignment for orders \(1,\ldots,n-1\) uses only \(b,c\), contradicting the centroid-plus-one-witness theorem. \(\square\)

## Interaction with the pairwise Pascal inequality

For a complete choice of witnesses for the top orders \(f^{(n-k)}\), \(1\le k\le\delta=n-M\), every witness is interior by (3). Let \(K_i\) be the set of indices assigned to interior root \(c_i\), and let its multiplicity be \(m_i\). The independently recorded pairwise Pascal-minor theorem `pairwise_pascal_witness_obstruction.md` gives, for any two distinct interior labels \(c_i,c_j\),
\[
m_i+m_j+|K_i|+|K_j|\le n.
\]
If there are exactly two interior labels, they receive all \(\delta\) top-order witnesses, and this specializes to
\[
m_i+m_j\le n-\delta=M.
\]
In particular, neither of the two interior labels can have maximum multiplicity; a maximum-multiplicity root must lie on the boundary.

This is a genuine all-degree geometric restriction. It is not a contradiction: it still permits three or more interior labels, and even with exactly two it only forces their combined multiplicity to be at most \(M\).

## Consequence for the maximum-multiplicity witness skeleton

Let \(\alpha\) be a root of maximum multiplicity \(M\), and choose one genuine CA witness \(w_k\) for each derivative order \(M\le k<n\). The top derivative has the unique witness \(w_{n-1}=c\), the centroid. Define
\[
W_\alpha=\{\alpha\}\cup\{w_M,\ldots,w_{n-1}\}.
\]
For orders \(1\le k<M\), the root \(\alpha\) itself is an automatic witness by multiplicity, so \(W_\alpha\) is a complete witness set for all derivative orders.

The centroid-plus-one-witness theorem gives
\[
\boxed{|W_\alpha|\ge3.}
\]
Moreover, every \(w_k\) with \(k\ge M\) is interior by (3). Therefore:
- if a maximum-multiplicity root \(\alpha\) is interior, the polynomial has at least **three distinct interior root labels**;
- if \(\alpha\) is on the boundary, \(W_\alpha\) contains at least **two distinct interior witness labels**, one of which is the centroid.

This sharpens the small-skeleton statement in `all_anchor_witness_diameter.md`: its \(\delta+1\) points cannot collapse to just a maximum root and the centroid. The conclusion is still combinatorial/geometric; it does not bound the heights of these marked labels.