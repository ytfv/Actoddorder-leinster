# Two interior root labels: all-M exclusion at deficiency seven

**Status.** This advances the shared branch's exact two-interior-label exclusion from \(2\le\delta\le6\) to \(\delta=7\). The proof is an exact symbolic resultant computation over \(\mathbb Q(M)\), followed by coefficient-sign or Sturm certificates. It is not an unrestricted Casas–Alvero proof: exactly two interior labels with \(\delta\ge8\), and configurations with at least three interior labels, remain open.

## 1. Reduction to 62 witness patterns

Assume that a nontrivial characteristic-zero Casas–Alvero polynomial \(f\) has exactly two distinct root labels in the relative interior of its root convex hull. Let \(M\) be its maximum root multiplicity, and suppose
\[
\delta=n-M=7.

Since the boundary root \(A\) is distinct from the two interior labels, which each have positive multiplicity, \(n\ge M+2\), so \(\delta\ge2\) automatically.
\]

The pairwise Pascal-witness inequality from the shared branch gives \(m_a+m_b\le M\) for the two interior multiplicities. Hence \(M\ge2\), neither interior root has multiplicity \(M\), and some maximum-multiplicity root \(A\) is on the convex-hull boundary. The centroid is one of the two interior roots. By an affine change of variable, take the centroid to be \(0\), the other interior root to be \(1\), and write \(A\) for the boundary root. Thus \(A\ne0,1\).

The boundary-witness lemma forces every common-root witness for derivative orders \(M,\ldots,n-1\) to be either \(0\) or \(1\). Put \(h=f^{(M)}\), and scale \(f\) so that \(h\) is monic. The polynomial \(h\) has degree seven and centroid zero. For \(m=1,\ldots,7\), choose a witness \(r_m\in\{0,1\}\) for \(h^{(7-m)}\). Since \(h^{(6)}\) has unique root \(0\), \(r_1=0\).

Write
\[
h(X)=\sum_{m=0}^{7}\binom 7m b_mX^{7-m},
\qquad b_0=1,\quad b_1=0.
\]
The witness equation gives the exact recurrence
\[
b_m=-\sum_{j<m}\binom mj b_j r_m^{m-j}.
\tag{1}
\]
Let
\[
T=\{m\in\{2,3,4,5,6,7\}:r_m=1\}.
\]
For \(m\notin T\), \(b_m=0\); for \(m\in T\), \(b_m=z_m\), where
\[
z_0=1,\qquad
z_m=-\sum_{\substack{j\in\{0\}\cup T\\j<m}}\binom mj z_j.
\tag{2}
\]

The separate two-non-centroid-endpoint theorem in two_endpoint_witness_obstruction.md applies to \(A\) and \(1\). The boundary root \(A\) witnesses every derivative order below \(M\). If \(1\) witnessed every order from \(M\) through \(n-2\), then \(A\) and \(1\) together would witness every order \(1,\ldots,n-2\), which that theorem forbids. Thus
\[
T\ne\{2,3,4,5,6,7\}.
\tag{3}
\]

There are exactly 62 allowed sets:
- The branch \(h(0)=0\) has \(T\) any nonempty subset of \(\{2,3,4,5,6\}\): 31 patterns. The empty set would give \(h=X^7\); after \(M\) integrations and using \(f(0)=0\), \(f\) has at most \(M\) nonzero monomials, contradicting the sparse-root multiplicity bound at its nonzero root \(A\) of multiplicity \(M\).
- The branch \(h(1)=0\) has \(7\in T\), with \(T\ne\{2,3,4,5,6,7\}\): 31 patterns.

The companion script reconstructs all 62 patterns directly from (1)–(2).

## 2. Two necessary equations in the boundary root

Write \(h(X)=\sum_{r=0}^7h_rX^r\). For \(r=0,\ldots,7\), define the Taylor remainder
\[
R_{M+r,M}(X;A)
=
X^{M+r}
-\sum_{q=0}^{M-1}
\binom{M+r}{q}A^{M+r-q}(X-A)^q.
\]
It has a zero of order \(M\) at \(A\), and its \(M\)-th derivative is \((M+r)!X^r/r!\). Therefore the unique polynomial with \(M\)-th derivative \(h\) and an \(M\)-fold root at \(A\) is
\[
f(X)=\sum_{r=0}^7h_r\frac{r!}{(M+r)!}R_{M+r,M}(X;A).
\tag{4}
\]

The remaining root conditions \(f(0)=f(1)=0\), with \(A\ne0,1\), imply
\[
U_T(A)=0,\qquad V_T(A)=0,
\tag{5}
\]
where
\[
U_T(Y)=\sum_{r=0}^7\frac{h_r}{M+r}Y^r
\]
and
\[
V_T(Y)=
\sum_{r=0}^7h_r
\sum_{j=0}^r
\frac{\binom rj}{\binom{M+j}{j}}\,
Y^{r-j}(1-Y)^j.
\]
More precisely,
\[
f(0)=\frac{(-1)^M A^M}{(M-1)!}U_T(A),
\qquad
f(1)=\frac{(1-A)^M}{M!}V_T(A).
\]
So every candidate in this branch forces \(U_T,V_T\) to have a common complex root.

For each \(T\), the exact script computes \(\operatorname{Res}_Y(U_T,V_T)\) in \(\mathbb Q(M)\). Both polynomials have degree seven after every specialization \(M\ge2\), since their leading coefficients are
\[
\frac{1}{M+7},\qquad \frac{M}{M+7}.
\]
Every resultant denominator factors as a positive constant times powers of \(M+j\), \(1\le j\le7\). Thus specialization at an integer \(M\ge2\) is legitimate, and nonvanishing of the specialized resultant rules out every complex \(A\).

## 3. The 58 fixed-sign resultants

Set \(u=M-2\), so the relevant integers have \(u\ge0\). For 58 of the 62 patterns, every coefficient of the shifted resultant numerator has one strict sign. The script checks the complete exact coefficient list in each case; there is no numerical sampling.

The 28 positive-sign patterns are
\[
\begin{gathered}
\{7\},\{3\},\{2,3\},\{2,4\},\{2,4,7\},\{3,4\},\{3,4,7\},\{5\},\\
\{2,5,7\},\{3,5\},\{4,5\},\{2,4,5\},\{3,4,5\},\{2,3,4,5\},\\
\{6,7\},\{2,6\},\{3,6,7\},\{2,3,6,7\},\{4,6\},\{4,6,7\},\\
\{2,4,6,7\},\{3,4,6,7\},\{5,6\},\{5,6,7\},\{4,5,6,7\},\\
\{2,4,5,6,7\},\{3,4,5,6\},\{3,4,5,6,7\}.
\end{gathered}
\]
The 30 negative-sign patterns are
\[
\begin{gathered}
\{2\},\{2,7\},\{3,7\},\{2,3,7\},\{4\},\{4,7\},\{2,3,4\},\\
\{2,3,4,7\},\{2,5\},\{2,3,5\},\{2,3,5,7\},\{4,5,7\},\\
\{2,4,5,7\},\{3,4,5,7\},\{2,3,4,5,7\},\{6\},\{2,6,7\},\\
\{3,6\},\{2,3,6\},\{2,4,6\},\{3,4,6\},\{2,3,4,6,7\},\\
\{2,5,6\},\{2,5,6,7\},\{3,5,6\},\{3,5,6,7\},\\
\{2,3,5,6,7\},\{4,5,6\},\{2,4,5,6\},\{2,3,4,5,6\}.
\end{gathered}
\]
A polynomial with all coefficients strictly positive or all strictly negative cannot vanish at \(u\ge0\). These 58 resultants are therefore nonzero for every integer \(M\ge2\).

## 4. Four exceptional Sturm certificates

The remaining patterns are
\[
\{5,7\},\quad \{3,5,7\},\quad \{2,3,4,6\},\quad \{2,3,5,6\}.
\]
All certificates below use exact rational Sturm sequences; the saved script reconstructs the resultants and verifies the stated variation counts.

**Pattern \(T=\{5,7\}\).** For the shifted resultant numerator \(N_{57}(u)\), the Sturm variations at \(u=0,1,+\infty\) are
\[
18,\ 17,\ 17.
\]
There is exactly one positive real root, in \((0,1)\), and none in \((1,+\infty)\). The endpoint values at 0 and 1 are nonzero. Hence there is no nonnegative integer root.

**Pattern \(T=\{3,5,7\}\).** The Sturm variations at \(u=0,1,2,3,+\infty\) are
\[
17,\ 17,\ 17,\ 16,\ 16.
\]
There is exactly one positive root, in \((2,3)\), and no other positive root. The endpoint values at 0, 1, 2, and 3 are nonzero. Again there is no nonnegative integer root.

**Pattern \(T=\{2,3,4,6\}\).** The exact resultant numerator factors as a nonzero integer times
\[
(19M^2+266M+936)\,P_{246,40}(M),
\]
where \(P_{246,40}\) is the degree-40 factor reconstructed by the script. The quadratic has discriminant
\[
266^2-4\cdot19\cdot936=-380<0.
\]
For \(P_{246,40}(u+2)\), the Sturm variations at \(u=0,1,4,5,+\infty\) are
\[
14,\ 13,\ 13,\ 12,\ 12.
\]
Its only positive roots lie in \((0,1)\) and \((4,5)\); the displayed integer endpoints are not roots. Thus the full resultant numerator has no nonnegative integer zero.

**Pattern \(T=\{2,3,5,6\}\).** The exact resultant numerator factors as a nonzero integer times
\[
(4M+27)(5M+33)\,P_{2356,40}(M),
\]
where \(P_{2356,40}\) is the degree-40 factor reconstructed by the script. Both linear factors are positive for \(M\ge2\). For \(P_{2356,40}(u+2)\), the Sturm variations at \(u=0,+\infty\) are
\[
13,\ 13.
\]
It has no positive real root, and its value at \(u=0\) is nonzero. Therefore this resultant is also nonzero at every integer \(M\ge2\).

All 62 allowed resultants are now proved nonzero for every integer \(M\ge2\). Equation (5) is impossible in each witness pattern.

## 5. Consequence and exact remaining obstacle

Combining this with the shared branch's exact all-\(M\) exclusions for \(2\le\delta\le6\) gives:

> **Theorem.** A nontrivial characteristic-zero Casas–Alvero polynomial with exactly two distinct interior root labels must have
> \[
> \boxed{\delta=n-M\ge8.}
> \]

This is an all-degree exclusion in the multiplicity parameter \(M\), not a finite-degree search. The computation is exact over \(\mathbb Q(M)\); the four exceptional cases use exact Sturm sequences, not floating-point root approximations.

The unrestricted conjecture remains open. This result does not handle exactly two interior labels with \(\delta\ge8\), or three or more interior labels. It does not bound the number of distinct roots uniformly. The all-degree witness-word gcd statement for arbitrary \(\delta\) remains conjectural, and the p-adic witness-skeleton method still lacks a sufficiently strong projective-height upper bound.

## Reproduction and formalization boundary

Run:
    python3 research/casas-alvero/two_interior_boundary_delta7_resultant.py

The script derives the 62 patterns, computes the exact resultants in \(\mathbb Q(M)[Y]\), checks all 58 coefficient-sign certificates, factors the four exceptional numerators, and verifies their Sturm variation data. It accepts zero-based start/stop indices for chunked reproduction.

No Lean formalization of these resultant/Sturm computations is claimed. The shared branch's TwoInteriorWitnessWord.lean formalizes the triangular witness recurrence and the centroid coefficient normalization, but not the global polynomial gcd or the symbolic resultant elimination. No sorry or new axiom is used by this contribution.
