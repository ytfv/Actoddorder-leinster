# One-interior-root Newton–Vandermonde obstruction

**Status:** unconditional characteristic-zero theorem for the one-interior-label branch, in arbitrary degree. This is a new strengthening of the one-interior-root multiplicity-gap checkpoint. It is not a proof of unrestricted Casas–Alvero.

## Theorem

Let \(f\in\mathbb C[X]\) be monic, centered, nontrivial and Casas–Alvero of degree \(n\). Suppose exactly one distinct root label \(c\) lies in the relative interior of the convex hull of all root labels. Let \(r\) be the number of distinct roots, \(M\) the maximum root multiplicity, and \(\delta=n-M\). Then
\[
\boxed{\delta\le r-2.}
\]
In particular, combining this with the already established prime-power divisibility restriction \(n\mid\operatorname{lcm}(1,\ldots,\delta)\), one obtains
\[
\boxed{n\mid\operatorname{lcm}(1,\ldots,r-2).}
\]
The first inequality is the new step; the second uses the existing valuation-normalized modular argument.

## Proof of the new inequality

Write the distinct roots as \(c,a_1,\ldots,a_q\), where \(q=r-1\), and let their multiplicities be \(m,m_1,\ldots,m_q\), respectively. All \(m_i\) are positive integers and \(a_i\ne c\).

The convex-hull witness lemma says that a boundary root of multiplicity \(m_i\le M\) cannot be a common root of \(f\) and \(f^{(n-k)}\) for \(1\le k\le\delta\), since \(n-k\ge M\ge m_i\). As \(c\) is the only interior root label, the Casas–Alvero condition forces
\[
f^{(n-k)}(c)=0\qquad(1\le k\le\delta).
\]
Equivalently, the Taylor coefficients of \(f(c+Z)\) in degrees \(M,\ldots,n-1\) all vanish.

Define
\[
G(t)=\prod_{i=1}^q(1+(c-a_i)t)^{m_i}
    =\sum_{k\ge0}g_k t^k.
\]
The exact identity
\[
f(c+Z)=Z^nG(1/Z)
\]
shows that \(g_0=1\) and
\[
g_1=g_2=\cdots=g_\delta=0. \tag{1}
\]

Put \(d_i=c-a_i\). These are \(q\) pairwise distinct nonzero complex numbers. In the formal power-series ring \(\mathbb C[[t]]\), \(G\) is a unit. From (1), \(G'(t)\) is divisible by \(t^\delta\), so \(G'(t)/G(t)\) is also divisible by \(t^\delta\). On the other hand, logarithmic differentiation gives
\[
\frac{G'(t)}{G(t)}
 =\sum_{i=1}^q\frac{m_i d_i}{1+d_it}
 =\sum_{\ell\ge0}(-1)^\ell
   \left(\sum_{i=1}^q m_i d_i^{\ell+1}\right)t^\ell.
\]
Consequently
\[
\sum_{i=1}^q m_i d_i^\ell=0
\qquad(1\le\ell\le\delta). \tag{2}
\]

If \(\delta\ge q\), the first \(q\) equations in (2) form a square linear system in \(m_1,\ldots,m_q\), with matrix
\[
V=(d_i^\ell)_{1\le\ell,i\le q}.
\]
Its determinant is, up to sign,
\[
\det V=\left(\prod_{i=1}^q d_i\right)
       \left(\prod_{1\le i<j\le q}(d_j-d_i)\right)\ne0,
\]
because the \(d_i\) are nonzero and pairwise distinct. Thus (2) would force every \(m_i=0\), contradicting positivity of the root multiplicities. Hence \(\delta<q=r-1\), i.e. \(\delta\le r-2\). QED.

## Consequences

The earlier prime-power argument proves that every prime power dividing \(n\) is at most \(\delta\), hence \(n\mid\operatorname{lcm}(1,\ldots,\delta)\). Since \(\delta\le r-2\), divisibility gives the displayed degree restriction.

For \(r=2,3,4\), this is already impossible for a nontrivial polynomial:
- \(r=2\): \(\delta\le0\), contrary to nontriviality.
- \(r=3\): \(n\mid1\), impossible for \(n\ge2\).
- \(r=4\): \(n\mid2\), while \(n\ge r=4\).

Thus a nontrivial characteristic-zero CA polynomial with exactly one interior root label must have at least five distinct roots. This conclusion is unconditional and all-degree.

The following exact integer enumeration records the degree candidates left by the divisibility restriction alone. For each row, the final column is the set of \(n\ge r\) dividing \(\operatorname{lcm}(1,\ldots,r-2)\).

| \(r\) | \(\operatorname{lcm}(1,\ldots,r-2)\) | possible \(n\) |
|---:|---:|---|
| 2 | 1 | none |
| 3 | 1 | none |
| 4 | 2 | none |
| 5 | 6 | 6 |
| 6 | 12 | 6, 12 |
| 7 | 60 | 10, 12, 15, 20, 30, 60 |
| 8 | 60 | 10, 12, 15, 20, 30, 60 |
| 9 | 420 | 10, 12, 14, 15, 20, 21, 28, 30, 35, 42, 60, 70, 84, 105, 140, 210, 420 |
| 10 | 840 | 10, 12, 14, 15, 20, 21, 24, 28, 30, 35, 40, 42, 56, 60, 70, 84, 105, 120, 140, 168, 210, 280, 420, 840 |

The enumeration is exact integer divisibility, not a search over polynomials and not evidence that any listed degree is realizable.

## What this does and does not close

This removes the one-interior-label branch in distinct-root counts at most four and gives a linear deficiency bound \(\delta\le r-2\) for every larger one-interior-label configuration. It does not handle two or more interior root labels: in that case the common witness for derivative order \(n-k\) may move among those labels, and no single \(G(t)\) is known to have its first \(\delta\) coefficients zero.

The remaining general obstruction is therefore precise: control the changing witness labels when the number of interior labels is at least two, or derive a second independent condition on the \(q\) boundary offsets that contradicts the remaining prime-power degree possibilities. The Newton–Vandermonde argument must not be applied to a varying witness sequence as if one fixed interior root witnessed every derivative.

No conjectural lemma or unverified computational claim is used in the proof. The convex-hull witness lemma and prime-power restriction are the only imported results; both are already recorded in the research checkpoint.