# Interior-witness concentration: a Vandermonde lemma

**Status:** Unconditional lemma for the one-interior-root stratum of a hypothetical characteristic-zero CA polynomial. This is not a proof of the unrestricted conjecture. The proof is elementary and exact; no Lean formalization is claimed in this note.

## Setup and geometric reduction

Let a nontrivial monic characteristic-zero Casas–Alvero polynomial have degree n, distinct roots a_1,...,a_r with positive integer multiplicities m_i, and let
\[
\delta=n-\max_i m_i.
\]
For 1≤k≤δ, the normalized Hasse derivative f^{[n-k]} has degree k. Every common-root witness for it lies in the relative interior of the convex hull of the original root set.

Indeed, apply the strict boundary case of Gauss–Lucas successively to the iterated derivatives. If z lies on the boundary of the original convex hull and is a root of a derivative, then z is also on the boundary of the convex hull of the preceding derivative's roots (that hull is contained in the original one); the equality case forces z to be a root of the preceding derivative. Iterating shows that z was an original root. Its multiplicity in f^{[n-k]} is max(m_i-(n-k),0). Since m_i≤n-δ≤n-k, this is zero. Thus no boundary root is a witness.

## The one-interior-root theorem

**Theorem.** If the original root set has exactly one distinct root a in the relative interior of its convex hull, then
\[
\boxed{\delta\le r-2.}
\]

**Proof.** By the preceding geometric reduction, every common-root witness for every derivative f^{[n-k]}, 1≤k≤δ, must be a root in the relative interior. There is only one such root, a. Hence
\[
f^{[n-k]}(a)=0\qquad(1\le k\le\delta).
\]

Translate a to zero and write
\[
f(X)=X^{m_a}\prod_{j=1}^{r-1}(X-x_j)^{m_j},
\]
where the x_j are distinct and nonzero. Define
\[
G(T)=\prod_{j=1}^{r-1}(1-x_jT)^{m_j}.
\]
The exact reverse-polynomial identity is
\[
f(X)=X^nG(1/X).
\]
Consequently, the coefficient of X^{n-k} in f, which is f^{[n-k]}(0), is exactly the coefficient g_k of T^k in G. Thus g_1=...=g_δ=0. Equivalently, the elementary symmetric coefficients e_1,...,e_δ of the multiset containing x_j with multiplicity m_j are zero.

Put s=r−1 and let p_ℓ=Σ_j m_j x_j^ℓ. Newton's identities imply p_ℓ=0 for every 1≤ℓ≤min(δ,s), because e_1,...,e_ℓ all vanish. If δ≥s, then
\[
\sum_{j=1}^s m_j x_j^\ell=0\qquad(1\le\ell\le s).
\]
The coefficient matrix is (x_j^ℓ)_{1≤ℓ,j≤s}. Its determinant is
\[
\left(\prod_{j=1}^s x_j\right)\prod_{1≤i<j≤s}(x_j-x_i),
\]
which is nonzero because the x_j are distinct and nonzero. Therefore every m_j=0, contradicting positivity of the root multiplicities. So δ<s=r−1, i.e. δ≤r−2. ∎

For every nontrivial polynomial with r distinct roots and positive multiplicities, δ=n−max_i m_i≥r−1, since the r−1 multiplicities other than a maximum one are all positive. The theorem therefore rules out the entire exactly-one-interior-root stratum: every nontrivial characteristic-zero CA polynomial must have at least two distinct root labels in the relative interior of its convex hull. This is an all-degree geometric restriction, not merely a finite-degree sieve.

## Why counting scattered zero coefficients is not enough

The preceding proof crucially uses consecutive vanishing e_1=...=e_s=0. It cannot be extended by simply counting how many coefficients g_{k,i} vanish for a given interior root i.

For an exact obstruction, take q≥2 distinct q-th roots of unity x_0,...,x_{q−1}, each with multiplicity M≥1. Then
\[
\prod_{j=0}^{q-1}(1-x_jT)^M=(1-T^q)^M
=\sum_{h=0}^M(-1)^h\binom Mh T^{qh}.
\]
Among the first 2q coefficients, only indices divisible by q can be nonzero, so at least 2q−2 coefficients vanish—at least q=s, the number of distinct x_j—without forcing all multiplicities to vanish. This is an exact generating-function example, not a CA counterexample. It shows that a pigeonhole argument based only on the number of scattered witness indices is invalid.

## Consequence and next obstacle

The all-degree CA condition assigns each k∈{1,...,δ} to at least one interior root label. If there is exactly one such label, the theorem above applies. With two or more interior labels, the witness indices can be interleaved among them; the Newton/Vandermonde argument does not apply to a scattered subset of coefficient indices. A genuinely stronger step must use the joint equations across those labels, not merely the number of zeros in each individual generating function.

No new global contradiction, counterexample, or Lean theorem is claimed.
