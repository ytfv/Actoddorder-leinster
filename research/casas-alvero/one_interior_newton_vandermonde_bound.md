# One-interior-root Newton–Vandermonde obstruction

**Status:** unconditional characteristic-zero exclusion of the entire one-interior-label branch, in arbitrary degree. This strengthens the one-interior-root multiplicity-gap checkpoint. It is not a proof of unrestricted Casas–Alvero.

## Theorem

Let \(f\in\mathbb C[X]\) be monic, centered, nontrivial and Casas–Alvero of degree \(n\). It is impossible for exactly one distinct root label to lie in the relative interior of the convex hull of all root labels.

Equivalently, every nontrivial characteristic-zero Casas–Alvero polynomial has either no interior root labels or at least two interior root labels.

## Proof

Suppose for contradiction that exactly one distinct root label \(c\) lies in the relative interior. Write the distinct roots as \(c,a_1,\ldots,a_q\), where \(q=r-1\) and \(r\) is the number of distinct roots. Let their multiplicities be \(m,m_1,\ldots,m_q\), all positive integers. Let \(M\) be the maximum root multiplicity and put \(\delta=n-M\).

### Step 1: all high-order witnesses are forced to be c

The convex-hull witness lemma says that a boundary root of multiplicity \(m_i\le M\) cannot be a common root of \(f\) and \(f^{(n-k)}\) for \(1\le k\le\delta\), since \(n-k\ge M\ge m_i\). As \(c\) is the only interior root label, the Casas–Alvero condition forces
\[
f^{(n-k)}(c)=0\qquad(1\le k\le\delta).
\]
Equivalently, the Taylor coefficients of \(f(c+Z)\) in degrees \(M,\ldots,n-1\) all vanish.

### Step 2: Newton sums vanish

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

Put \(d_i=c-a_i\). These are \(q\) pairwise distinct nonzero complex numbers. In \(\mathbb C[[t]]\), \(G\) is a unit. From (1), \(G'(t)\) is divisible by \(t^\delta\), so \(G'(t)/G(t)\) is also divisible by \(t^\delta\). Logarithmic differentiation gives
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

### Step 3: Vandermonde contradiction

There are \(q=r-1\) boundary labels, each with positive multiplicity, and one interior label. Since \(M\) is the maximum multiplicity, deleting one root label of multiplicity \(M\) leaves at least the \(q\) other labels, each contributing at least one to the degree. Therefore
\[
\delta=n-M\ge q. \tag{3}
\]
In particular, the first \(q\) equations in (2) hold. They form a square linear system in \(m_1,\ldots,m_q\), with matrix
\[
V=(d_i^\ell)_{1\le\ell,i\le q}.
\]
Its determinant is, up to sign,
\[
\det V=\left(\prod_{i=1}^q d_i\right)
       \left(\prod_{1\le i<j\le q}(d_j-d_i)\right)\ne0,
\]
because the \(d_i\) are nonzero and pairwise distinct. Thus (2) forces every \(m_i=0\), contradicting the positive integer multiplicities. This proves the theorem.

## What is new and what remains

The key new implication is that a single fixed interior label would have to witness every derivative order \(n-1,n-2,\ldots,M\). That forces the first \(\delta\) coefficients of one root-offset product to vanish. Logarithmic differentiation converts those coefficient vanishings into the first \(\delta\) weighted power-sum identities; the first \(q\) identities are impossible for \(q\) distinct nonzero offsets with nonzero weights.

This argument does not use the prime-power divisibility restriction, finite-degree computation, or any conjectural lemma. It imports only the convex-hull witness lemma already recorded in the research checkpoint. The Vandermonde step is exact over \(\mathbb C\).

The unrestricted problem is now reduced, within this geometric dichotomy, to:
1. no root label lies in the relative interior of the convex hull; or
2. at least two distinct root labels lie in that relative interior.

The argument does not handle either remaining case. In particular, with two or more interior labels, the common witness for derivative order \(n-k\) can move among those labels, so there is no single offset product \(G(t)\) whose first \(\delta\) coefficients are all forced to vanish. Controlling that moving-witness assignment is the precise next obstacle.

No conjectural lemma or unverified computational claim is used in the proof.