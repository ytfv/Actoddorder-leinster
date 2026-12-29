# All-root Pascal allocation obstruction

**Status (29 December 2026).** Unconditional all-degree characteristic-zero necessary condition, proved below. It strengthens the earlier pairwise interior-root inequality by allowing either selected root to lie on the boundary of the root hull. It does **not** solve the unrestricted Casas–Alvero conjecture. No conjectural input, computational search, or unverified p-adic transfer is used in the theorem.

## Theorem

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\ge2\). Let its distinct roots be \(a_1,\ldots,a_r\), with multiplicities \(m_1,\ldots,m_r\), and set
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
For every \(k=1,\ldots,\delta\), choose one root \(w_k\) common to \(f\) and \(f^{(n-k)}\). Define
\[
K_i=\{k\in\{1,\ldots,\delta\}:w_k=a_i\},\qquad \kappa_i=|K_i|.
\]
Then the sets \(K_i\) partition \(\{1,\ldots,\delta\}\), and **for every pair of distinct root labels \(a_i,a_j\)**,
\[
\boxed{m_i+m_j+\kappa_i+\kappa_j\le n.}\tag{1}
\]
In particular, this is not restricted to pairs of interior labels. A boundary label has \(\kappa_i=0\).

The choice of one witness for each derivative order is arbitrary: (1) holds for every such choice.

## 1. High-order witnesses are interior

Let \(H\) be the convex hull of the distinct roots, taken in their affine span. If \(\alpha\in\partial H\), it cannot be a common root of \(f\) and \(f^{(j)}\) when \(j\ge M\).

Here is the boundary form of Gauss–Lucas needed for this statement. If a nonconstant polynomial \(P\) has all its roots in \(H\), and \(\alpha\in\partial H\) is a root of \(P'\), then \(\alpha\) is a root of \(P\). To see this, translate \(\alpha\) to zero and choose a supporting real-linear coordinate. In affine dimension at least two, arrange that every root \(z\) has \(\operatorname{Re}z\le0\), with at least one strict inequality. If \(P(0)\ne0\), then
\[
\frac{P'(0)}{P(0)}=-\sum_{P(z)=0}\frac1z
\]
has strictly positive real part, counted with multiplicity, and so cannot vanish. In affine dimension one, the relative boundary consists of the two endpoints, each of which is itself among the roots, so the implication is immediate. Once \(\alpha\) is a root of multiplicity \(m\) of \(P\), it is a root of \(P'\) with multiplicity exactly \(m-1\).

Every derivative's roots remain in \(H\) by Gauss–Lucas. Iterating the preceding boundary statement down the derivative chain shows that if \(f^{(j)}(\alpha)=0\) at a boundary point, then \(\alpha\) was a root of \(f\) of multiplicity at least \(j+1\). Since every root multiplicity is at most \(M\), no boundary root can witness an order \(j\ge M\).

For the orders in the theorem, \(j=n-k\ge n-\delta=M\). Thus every selected \(w_k\) lies among the relative-interior root labels. In particular, boundary labels have \(K_i=\varnothing\).

## 2. Pascal-minor lemma

For strictly increasing nonnegative integer sequences
\[
0\le r_1<\cdots<r_s,\qquad 0\le c_1<\cdots<c_s,
\]
with \(r_i\le c_i\) for every \(i\), one has
\[
\det\left[\binom{c_j}{r_i}\right]_{i,j=1}^s>0.\tag{2}
\]

A self-contained Lindström–Gessel–Viennot proof is as follows. Use the directed lattice graph with steps \((x,y)\to(x+1,y)\) and \((x,y)\to(x+1,y-1)\), the latter allowed for \(y\ge1\). The number of directed paths from \(S_r=(0,r)\) to \(T_c=(c,0)\) is \(\binom cr\): choose the \(r\) downward steps among the \(c\) total steps. The determinant in (2) is the signed count of vertex-disjoint path families. Planarity forces every vertex-disjoint family to pair the increasingly ordered sources with the increasingly ordered sinks, so all surviving terms have positive sign. At least one such family exists: for each \(i\), take \(c_i-r_i\) horizontal steps first, followed by \(r_i\) downward steps. These paths are pairwise vertex-disjoint: their horizontal portions have distinct heights, their downward portions lie on the distinct diagonals \(x+y=c_i\), and a horizontal portion cannot reach another path's diagonal portion. Hence the signed count is strictly positive. This proves (2).

## 3. Proof of the all-root inequality

Fix any two distinct root labels \(a,b\), with multiplicities \(u,v\), and abbreviate their witness sets by \(K_a,K_b\). Put
\[
K_R=\bigcup_{c\ne a,b}K_c,\qquad s=|K_R|,\qquad d=M-u.
\]
Apply the affine change of variable taking \(a\) to \(0\) and \(b\) to \(1\), and renormalize the leading coefficient. Write
\[
f(X)=\sum_{j=u}^{n}A_jX^j,\qquad A_n=1.
\]
For each \(k\in K_a\), the equality \(f^{(n-k)}(0)=0\) forces
\[
A_{n-k}=0.\tag{3}
\]
Let
\[
Q_b=\{n-k:k\in K_b\},\qquad Q_R=\{n-k:k\in K_R\},\qquad
H=Q_b\cup Q_R\cup\{n\}.
\]
All elements of \(Q_b\cup Q_R\) lie in \(\{M,\ldots,n-1\}\). The equations (3) eliminate the high indices belonging to \(K_a\); any additional accidental zero coefficients only shrink the support. Thus every possibly nonzero coefficient of \(f\) has exponent in
\[
C=\{u,u+1,\ldots,M-1\}\cup H.\tag{4}
\]

Suppose (1) fails. Since all quantities are integers,
\[
u+v+|K_a|+|K_b|\ge n+1.
\]
Using \(|K_a|+|K_b|+s=\delta=n-M\), this gives
\[
v\ge M-u+s+1=d+s+1.\tag{5}
\]
Also \(v\le M\), so \(d+s\le M-1\). Thus the row indices
\[
R=\{0,1,\ldots,d+s\}\cup Q_b
\]
are strictly increasing when listed in order. Every \(q\in R\) is a vanishing derivative order at \(X=1\): the rows \(0,\ldots,d+s\) vanish because \(1\) is a root of multiplicity \(v\) by (5), and the rows in \(Q_b\) vanish by the witness assignments in \(K_b\).

The row list \(R\) and column list \(C\) have the same size, since
\[
|R|=d+s+1+|K_b|=d+|K_b|+s+1=|C|.
\]
Their increasing enumerations satisfy the componentwise inequalities required by (2). Indeed, the first \(d\) rows \(0,\ldots,d-1\) are bounded termwise by the columns \(u,\ldots,M-1\), because \(u\ge1\). The next \(s+1\) rows \(d,\ldots,d+s\) are bounded termwise by the first \(s+1\) elements of \(H\): its \(j\)-th element is at least \(M+j-1\), whereas the corresponding row is \(M-u+j-1\). Finally, after deleting those first \(s+1\) elements of \(H\), its remaining elements dominate the sorted list \(Q_b\): before the deletion, at most \(s+1\) elements of \(H\) can precede the \(j\)-th element of \(Q_b\).

For \(q\in R\), the equation \(f^{(q)}(1)=0\), divided by \(q!\), is
\[
\sum_{j\in C}\binom jq A_j=0.
\]
The square coefficient matrix is exactly the Pascal matrix in (2), so it is invertible. It follows that every \(A_j\) for \(j\in C\) is zero, including \(A_n\). This contradicts monicity. Therefore (1) holds.

## 4. Consequences for witness allocation

Choose a root label \(a\) of maximum multiplicity \(m_a=M\). For any other root label \(b\), (1) and \(\sum_i\kappa_i=\delta\) give
\[
\boxed{m_b\le\sum_{c\ne a,b}\kappa_c.}\tag{6}
\]
Thus the multiplicity of every nonmaximum root must be paid for by high-derivative witnesses assigned to *other* labels, excluding both it and a chosen maximum root.

Several useful special cases follow.

1. **Exactly two interior labels.** Every high-order witness is assigned to one of these two labels. The maximum-multiplicity root cannot be interior: otherwise, pairing it with the other interior label in (1) gives \(M+m_b+\delta\le M+\delta\), impossible. Hence every maximum-multiplicity root must be on the boundary. If the two interior multiplicities are \(u,v\), and their witness counts are \(k_u,k_v\), then
   \[
   u\le k_v,\qquad v\le k_u,\qquad u+v\le M.
   \]
   The first two inequalities follow by pairing each interior label with a boundary maximum root; the third follows by pairing the two interior labels.

2. **Squarefree candidates.** If \(M=1\), every interior label has maximum multiplicity. Therefore there cannot be exactly two interior labels; any hypothetical squarefree nontrivial CA polynomial must have at least three distinct interior root labels.

3. **Maximum-root witness cap.** Summing (1) over all \(b\ne a\), for \(r\ge3\), yields
   \[
   \boxed{(r-2)\kappa_a\le(r-3)\delta.}
   \]
   This limits the number of high derivatives that can be assigned to a maximum-multiplicity root.

This top-order allocation statement is complementary to centroid_two_label_obstruction.md, which proves that a complete witness assignment across all derivative orders needs at least three distinct labels. The theorem here additionally controls every pair of root multiplicities and top-order witness counts.

The theorem also gives a short proof that there are at least two interior root labels. The root of \(f^{(n-1)}\) is the centroid, and the CA condition makes it a root of \(f\); the centroid lies in the relative interior of the root hull. If it were the only interior root label, all \(\delta\) high-order witnesses would be assigned to it. If the centroid is not a maximum-multiplicity root, pair it with a maximum-multiplicity boundary root. If the centroid itself has multiplicity \\(M\\), pair it with any other boundary root. In either case the inequality reads \\(M+m+\\delta\\le n=M+\\delta\\) for some positive multiplicity \\(m\\), a contradiction.

## 5. Why this still does not settle the conjecture

The result is a uniform all-degree inequality, but pairwise inequalities alone do not contradict three-or-more-interior-label allocations. For example, consider the following *abstract geometric/multiplicity allocation*, which is not asserted to be a Casas–Alvero polynomial.

Take a triangle with vertices \(A=(-1,-1)\), \(B=(1,-1)\), \(C=(0,1)\), with multiplicities \(4,4,1\). Put three distinct simple roots at
\[
p=(0,-7/9),\qquad q=(1/10,-7/9),\qquad r=(-1/10,-7/9).
\]
These are all strictly inside the triangle, and the weighted centroid of the six labels is \(p\). The degree is \(12\), the maximum multiplicity is \(M=4\), and \(\delta=8\). The abstract assignment
\[
K_p=\{1,2,3\},\qquad K_q=\{4,5,6\},\qquad K_r=\{7,8\}
\]
satisfies every pairwise inequality (1); boundary labels receive no witnesses. Thus the new inequalities, even with a centroid root and three interior labels, do not by themselves force a contradiction. This is an allocation model only, not a polynomial counterexample: it does not satisfy the derivative-witness equations.

The live branch also records multipoint_pascal_extension_counterexample.md: the polynomial \(X^7-9X^4+8X\) shows that adding several root-value rows to a sparse Taylor support need not produce a full-rank interpolation matrix. That is a different warning from the count-level allocation model above; neither example is a Casas–Alvero counterexample.

The exact remaining obstacle is to couple the *values* of the witnesses across at least three interior labels, not merely their counts. One needs an additional simultaneous interpolation determinant, a non-pairwise algebraic identity, or a genuinely lift-level cross-prime obstruction. The construction above prevents treating the pairwise inequalities as if they already supply that missing step.

## 6. Reproducible exact audit and formalization status

The companion script all_root_pascal_allocation.py enumerates every ternary assignment of the indices \(1,\ldots,\delta\) to \(K_a,K_b,K_R\), for every \(n\le12\), every \(1\le M<n\), and every \(1\le u\le M\) for which the proposed contradiction could have a nonempty Pascal minor. It checks all row/column hypotheses and computes every determinant with fraction-free Bareiss integer elimination. The exact counts are:

| Degree \(n\) | Positive minors checked |
|---:|---:|
| 2 | 2 |
| 3 | 9 |
| 4 | 28 |
| 5 | 76 |
| 6 | 194 |
| 7 | 481 |
| 8 | 1,176 |
| 9 | 2,856 |
| 10 | 6,914 |
| 11 | 16,713 |
| 12 | 40,372 |
| **Total** | **68,821** |

This is a finite reproducibility check, not a substitute for the all-size Lindström–Gessel–Viennot proof. No new Lean theorem is claimed in this checkpoint; the determinant lemma and allocation proof remain to be formalized. No sorry, added axiom, or unverified CI result is used or claimed.
