# Two-interior-label Hermite reduction: exact endpoint polynomials and modular frontier

**Status.** The reduction below is exact in every degree. It isolates the remaining two-interior-label / boundary-maximum case as a pair of univariate polynomial equations in one boundary-root parameter. An exact finite-field audit eliminates every witness assignment with **2 <= M, delta <= 12** (45,034 cases). The universal coprimality statement is **not proved**; this is a precise algebraic target, not an unrestricted Casas–Alvero proof.

## 1. Geometric input and the two-point witness system

Let a nontrivial monic characteristic-zero Casas–Alvero polynomial have degree
\(n=M+\delta\), maximum root multiplicity \(M\), and exactly two distinct roots in the relative interior of its root convex hull. Its centroid is one of these labels; translate it to \(0\), and scale the other interior label to \(1\).

The boundary-witness lemma says that a boundary root of multiplicity at most \(M\) cannot witness a derivative of order at least \(M\). The pairwise Pascal inequality in 'pairwise_pascal_witness_obstruction.md' gives that the two interior multiplicities sum to at most \(M\). Thus a maximum-multiplicity root \(A\) is on the boundary and is distinct from \(0,1\). It has multiplicity exactly \(M\).

Put \(h\) equal to a monic scalar multiple of \(f^{(M)}\). Derivatives preserve the centroid, so \(h\) has degree \(\delta\) and centroid zero. For each \(s=0,\ldots,\delta-1\), the Casas–Alvero witness for \(f^{(M+s)}\) must be one of \(0,1\). Consequently
\[
 h^{(s)}(0)=0\quad\hbox{or}\quad h^{(s)}(1)=0.
\tag{1}
\]
The witness for \(s=\delta-1\) is necessarily \(0\), since that derivative is linear and its root is the centroid.

Write the normalized Taylor expansion
\[
 h(X)=\sum_{m=0}^{\delta}\binom{\delta}{m}b_mX^{\delta-m},
 \qquad b_0=1,\quad b_1=0.
\]
For \(m=1,\ldots,\delta\), choose \(r_m\in\{0,1\}\) with
\(h^{[\delta-m]}(r_m)=0\), and let
\(T=\{m:r_m=1\}\). Then \(1\notin T\). The exact triangular Hasse recurrence is
\[
 b_m=-\sum_{j<m}\binom mj b_j r_m^{m-j}.
\tag{2}
\]
Thus \(b_m=0\) for \(m\notin T\), while for \(m\in T\), writing \(z_m=b_m\),
\[
 z_m=-\sum_{j\in\{0\}\cup T,\ j<m}\binom mj z_j,
 \qquad z_0=1.
\tag{3}
\]
This specifies \(h\) exactly from \((\delta,T)\). The two mutually exclusive endpoint branches are: \(\delta\notin T\), so \(h(0)=0\); or \(\delta\in T\), so \(h(1)=0\).

## 2. The unique M-fold antiderivative

Since \(f\) has a root of multiplicity \(M\) at \(A\), and \(f^{(M)}\) is a nonzero scalar multiple of \(h\), rescale \(f\) so that \(f^{(M)}=h\). There is then exactly one polynomial with this M-th derivative and an M-fold zero at \(A\):
\[
 F_A(X)=\sum_{j=0}^{\delta}
       \frac{h^{(j)}(A)}{(M+j)!}(X-A)^{M+j}.
\tag{4}
\]
Indeed, differentiating (4) M times gives the Taylor expansion of \(h\) at \(A\), and every derivative of order less than M vanishes at A. Hence the original polynomial must be a nonzero scalar multiple of \(F_A\).

The other two root labels impose
\[
 F_A(0)=F_A(1)=0,
 \qquad A\ne0,1.
\tag{5}
\]
Let \(h(X)=\sum_{k=0}^{\delta}h_kX^k\) and \(n=M+\delta\). Clearing denominators in (4) gives two integer polynomials in \(A\):
\[
 U_{M,\delta,T}(A)=n!\,\frac{F_A(0)}{A^M}
 =\sum_{k=0}^{\delta}h_kA^k
   \sum_{j=0}^{k}(-1)^{M+j}
     \frac{n!}{(M+j)!}\frac{k!}{(k-j)!},
\tag{6}
\]
\[
 V_{M,\delta,T}(A)=n!F_A(1)
 =\sum_{j=0}^{\delta}\sum_{k=j}^{\delta}
   \frac{n!}{(M+j)!}h_k\frac{k!}{(k-j)!}
   A^{k-j}(1-A)^{M+j}.
\tag{7}
\]
The division by \(A^M\) in (6) is exact. Therefore a necessary condition for the two-interior/boundary-maximum configuration is a common root \(A\ne0,1\) of \(U\) and \(V\). In particular, \(U,V\) must have a nonconstant common factor in \(\mathbb Q[A]\). Proving the stronger coprimality statement below rules out every such common root; a common factor supported only at the forbidden parameter \(A=1\) would not itself describe the geometric configuration.

A universal proof that
\[
 \gcd_{\mathbb Q[A]}(U_{M,\delta,T},V_{M,\delta,T})=1
 \quad\text{for every }M,\delta\ge2\text{ and every admissible }T
\tag{8}
\]
would exclude this entire two-interior-label branch in every degree. No proof of (8) is currently known here.

## 3. Exact finite-field audit

'two_interior_boundary_hermite_gcd_audit.py' constructs (2)–(7) using integer arithmetic and checks (8) for all
\[
 2\le M\le12,\qquad 2\le\delta\le12,
\]
including every subset of \(\{2,\ldots,\delta-1\}\) in both endpoint branches. This is exactly
\[
 (12-1)\,2\sum_{d=2}^{12}2^{d-2}=45,034
\]
parameter/assignment cases.

For each case the script finds a prime \(p\in\{101,103,107,\ldots,257\}\) for which both polynomial degrees are preserved and the gcd of their reductions in \(\mathbb F_p[A]\) is 1. This is a rigorous coprimality certificate over \(\mathbb Q\): if primitive integer polynomials had a nonconstant common factor over \(\mathbb Q\), Gauss's lemma gives a primitive common factor in \(\mathbb Z[A]\); its leading coefficient divides the leading coefficients of both polynomials, so a degree-preserving reduction would retain a nonconstant common factor. The finite-field Euclidean algorithm is implemented directly in the script and uses no floating-point arithmetic.

Reproduction:

~~~sh
python3 research/casas-alvero/two_interior_boundary_hermite_gcd_audit.py --max-parameter 12 --certificate /tmp/hermite-gcd.csv
~~~

The run checks all 45,034 cases. It found 45,034 degree-preserving finite-field gcd-one certificates and no exact-Q fallback. The prime histogram is 43,898 certificates modulo 101, 1,105 modulo 103, 30 modulo 107, and 1 modulo 109. The optional certificate CSV records the selected prime for each \((M,\delta,T)\).

## 4. Scope and exact remaining obstacle

This calculation does not bound \(M\) or \(\delta\), and therefore does not establish (8). It also does not handle configurations with three or more interior root labels. The next mathematical step is to prove a uniform resultant/coprimality theorem for the explicit structured pair (6)–(7), or find a counterexample to (8) and understand whether it satisfies the geometric convex-hull hypotheses. Until then, this is only a finite certificate frontier and a precise reduction, not a proof of the full Casas–Alvero conjecture.

## Relation to the centered witness-word formulation

This Hermite parameterization is an affine reparameterization of the centered two-interior witness-word system in \`two_interior_witness_word_obstruction.md\`, not a separate exclusion of that geometric case.

In the centered-word coordinates, the maximum-multiplicity root is \(x=0\), the centroid root is \(x=1\), and the other interior root is \(x=t\). Change coordinates by
\[
y=\frac{x-1}{t-1}.
\]
Then the centroid and second interior labels become \(y=0\) and \(y=1\), while the boundary maximum root becomes
\[
A=-\frac1{t-1},\qquad t=1-\frac1A.
\]
The high-derivative witness word is unchanged as a binary assignment: its letters \(1,t\) become \(0,1\). The polynomial obtained by the Hermite construction is therefore the same centered-word polynomial after this affine substitution and a nonzero monic rescaling. In particular, the two root conditions \(\Phi(1)=\Phi(t)=0\) are precisely \(F_A(0)=F_A(1)=0\) in the new coordinates.

Thus the two gcd conjectures encode the same forbidden common-root configuration under a fractional-linear change of parameter. The contribution here is an alternative antiderivative/resultant presentation and independent modular certificates, not a new theorem that bypasses the two-interior witness-word obstacle. The wider \(r\ge3\) interior-label case remains untouched.
