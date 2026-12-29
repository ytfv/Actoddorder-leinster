# Interior-witness concentration: a Vandermonde lemma

**Status:** Unconditional lemma for the one-interior-root stratum of a hypothetical characteristic-zero CA polynomial. This is not a proof of the unrestricted conjecture. The proof is elementary and exact; no Lean formalization is claimed in this note.

## Setup and geometric reduction

Let a nontrivial monic characteristic-zero Casas–Alvero polynomial have degree n, distinct roots a_1,...,a_r with positive integer multiplicities m_i, and let
\[
\delta=n-\max_i m_i.
\]
For 1≤k≤δ, the normalized Hasse derivative f^{[n-k]} has degree k. Every common-root witness for it lies in the relative interior of the convex hull of the original root set.

Indeed, the Gauss–Lucas convex-hull statement applies to every iterated derivative. A point on a supporting line of the original convex hull can be a root of a derivative only if it is an original root: for a point z on that supporting line but distinct from every original root, all numbers 1/(z-a_j), with roots repeated according to multiplicity, lie in one open half-plane, so their sum cannot vanish. At an original boundary root a_i, the multiplicity in f^{[n-k]} is max(m_i-(n-k),0). Since m_i≤n-δ≤n-k, this is zero. Thus no boundary root is a witness.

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
where the x_j are distinct and nonzero. The Taylor identity
\[
f(X+Z)=\sum_{\ell=0}^n f^{[\ell]}(X)Z^\ell
\]
shows that, after removing the factor Z^{m_a}, the coefficients of
\[
G(Z)=\prod_{j=1}^{r-1}(1-Z/x_j)^{m_j}
\]
in degrees 1,...,δ vanish. Equivalently, for the nonzero distinct numbers y_j=1/x_j, the elementary symmetric coefficients e_1,...,e_δ of the multiset containing y_j with multiplicity m_j are zero.

Put s=r−1 and let p_ℓ=Σ_j m_j y_j^ℓ. Newton's identities imply p_ℓ=0 for every 1≤ℓ≤min(δ,s), because e_1,...,e_ℓ all vanish. If δ≥s, then
\[
\sum_{j=1}^s m_j y_j^\ell=0\qquad(1\le\ell\le s).
\]
The coefficient matrix is (y_j^ℓ)_{1≤ℓ,j≤s}. Its determinant is
\[
\left(\prod_{j=1}^s y_j\right)\prod_{1≤i<j≤s}(y_j-y_i),
\]
which is nonzero because the y_j are distinct and nonzero. Therefore every m_j=0, contradicting positivity of the root multiplicities. So δ<s=r−1, i.e. δ≤r−2. ∎

The conclusion is linear in the number of distinct roots and improves the generic tensor estimate in this stratum. In particular, if δ≥r−1, a hypothetical counterexample must have at least two distinct interior root labels.

## Why counting scattered zero coefficients is not enough

The preceding proof crucially uses consecutive vanishing e_1=...=e_s=0. It cannot be extended by simply counting how many coefficients g_{k,i} vanish for a given interior root i.

For an exact obstruction, take q≥2 distinct q-th roots of unity y_0,...,y_{q−1}, each with multiplicity M≥1. Then
\[
\prod_{j=0}^{q-1}(1-y_j Z)^M=(1-Z^q)^M
=\sum_{h=0}^M(-1)^h\binom Mh Z^{qh}.
\]
Among the first 2q coefficients, all indices except q and 2q vanish, so there are 2q−2 zero coefficients—at least q=s, the number of distinct y_j—without forcing all multiplicities to vanish. This is an exact generating-function example, not a CA counterexample. It shows that a pigeonhole argument based only on the number of scattered witness indices is invalid.

## Consequence and next obstacle

The all-degree CA condition assigns each k∈{1,...,δ} to at least one interior root label. If there is exactly one such label, the theorem above applies. With two or more interior labels, the witness indices can be interleaved among them; the Newton/Vandermonde argument does not apply to a scattered subset of coefficient indices. A genuinely stronger step must use the joint equations across those labels, not merely the number of zeros in each individual generating function.

No new global contradiction, counterexample, or Lean theorem is claimed.
