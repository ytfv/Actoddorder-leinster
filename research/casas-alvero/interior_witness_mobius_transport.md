# Möbius transport between root-centred Taylor coefficient systems

**Status:** Exact algebraic identity and a structural compression target. This is not yet a new contradiction for the Casas–Alvero system.

## The common binary form

Let
\[
f(X)=\prod_{i=1}^r(X-a_i)^{m_i}
\]
be monic of degree \(n\). Its homogenization is the binary form
\[
F(U,V)=U^n f(V/U)=\prod_{i=1}^r(V-a_iU)^{m_i}.
\]
For any \(a\in\mathbb C\), define
\[
G_a(z)=z^n f(a+z^{-1})
      =\prod_{i=1}^r(1+(a-a_i)z)^{m_i}
      =\sum_{k=0}^n g_{k,a}z^k.
\]
The factor indexed by \(a_i=a\) is \(1\), so \(\deg G_a=n-m_a\), but we retain zero coefficients up to index \(n\). The coefficient identity is
\[
g_{k,a}=f^{[n-k]}(a)=\frac{f^{(n-k)}(a)}{(n-k)!}
\qquad(0\le k\le n).
\tag{1}
\]
Equivalently, set
\[
\widetilde G_a(U,V)=V^nG_a(U/V).
\]
Then
\[
\widetilde G_a(U,V)=F(U,V+aU).
\tag{2}
\]

Thus all root-centred reverse-Taylor polynomials are not independent objects: they are restrictions of one binary form under a one-parameter unipotent shear.

## Exact transport formula

For any \(a,b\in\mathbb C\), put \(D=b-a\). From (2),
\[
\widetilde G_b(U,V)
=F(U,V+bU)
=F(U,V+DU+aU)
=\widetilde G_a(U,V+DU).
\]
On the affine chart \(U=1\), this is
\[
\boxed{G_b(z)=(1+Dz)^nG_a\!\left(\frac{z}{1+Dz}\right).}
\tag{3}
\]
Comparing coefficients gives the triangular transport law
\[
\boxed{
g_{k,b}=
\sum_{j=0}^{k}
\binom{n-j}{k-j}D^{\,k-j}g_{j,a}.
}
\tag{4}
\]
This is valid for every \(0\le k\le n\), with the convention that the coefficient sequence is extended by zeros beyond \(\deg G_a\).

Write \(R_n(D)\) for the \((n+1)\times(n+1)\) lower-triangular matrix
\[
(R_n(D))_{kj}=
\begin{cases}
\binom{n-j}{k-j}D^{k-j},&j\le k,\\
0,&j>k.
\end{cases}
\]
Then the full coefficient vectors satisfy \(g_b=R_n(b-a)g_a\). The binomial identity
\[
\binom{n-j}{\ell-j}\binom{n-\ell}{k-\ell}
=\binom{n-j}{k-j}\binom{k-j}{\ell-j}
\]
implies the exact group law
\[
\boxed{R_n(D)R_n(E)=R_n(D+E),\qquad R_n(D)^{-1}=R_n(-D).}
\tag{5}
\]
So the root-indexed coefficient systems form one orbit of the degree-\(n\) symmetric-power representation of the additive group.

## Consequence for marked derivative witnesses

Let \(I=\{a_1,\ldots,a_t\}\) be a selected set of root labels that covers every high-order derivative:
\[
\forall\,1\le k\le\delta=n-M,\quad
\exists a_i\in I:\ f^{(n-k)}(a_i)=0.
\]
By (1), the exact incidence condition is
\[
\boxed{\prod_{i=1}^{t}g_{k,a_i}=0\qquad(1\le k\le\delta).}
\tag{6}
\]
Fix one anchor \(a_1\). Formula (4) expresses every factor in (6) as a linear form in the same coefficient prefix \((g_{0,a_1},\ldots,g_{k,a_1})\):
\[
g_{k,a_i}=
\sum_{j=0}^k
\binom{n-j}{k-j}(a_i-a_1)^{k-j}g_{j,a_1}.
\]
Thus (6) is a finite family of \(t\) correlated triangular forms in a single coefficient sequence, not \(t\) independent sequences. The accompanying exact SymPy certificate checks (4) for a concrete five-root polynomial, checks the matrix group law (5) symbolically, and separately confirms that the unconditioned 16-dimensional observability matrix can still have full rank. None of these checks evaluates the rank on the nonlinear CA incidence locus (6).

At the centroid \(c\), (1) gives \(g_{1,c}=f^{[n-1]}(c)=0\), while (4) gives
\[
g_{1,b}=n(b-c)\ne0
\]
for every distinct root \(b\). This recovers the distinguished first witness directly from the shear action.

## Exact two-label specialization

Suppose the complete high-order witness cover is \(I=\{a,b\}\). Normalize \(a=0,b=1\). Write
\[
f(X)=\sum_{j=0}^n\binom nj \beta_jX^{n-j},
\qquad \beta_0=1.
\]
For each \(1\le k\le\delta\), choose its witness \(r_k\in\{0,1\}\). The normalized Hasse equation is
\[
\beta_k=-\sum_{j<k}\binom kj\beta_jr_k^{k-j}.
\tag{7}
\]
If \(r_k=0\), then \(\beta_k=0\). If \(r_k=1\), equation (7) is the exact Pascal recurrence
\[
\beta_k=-\sum_{j<k}\binom kj\beta_j.
\]
If, in addition, \(a=0\) has maximum multiplicity \(M\), then \(\beta_j=0\) for every \(j>\delta=n-M\). The second root condition \(f(1)=0\) therefore becomes
\[
0=\sum_{j=0}^{\delta}\binom nj\beta_j.
\]
The inclusion–exclusion identity for this recurrence identifies the right-hand side with
\[
(-1)^{|T|}\,\beta_n(T),
\]
where \(T=\{k:r_k=1\}\subseteq\{1,\ldots,\delta\}\) and \(\beta_n(T)\) is the number of permutations of \(n\) with descent set exactly \(T\). Since \(\delta\le n-1\), this descent class is nonempty. Hence a complete two-label cover cannot contain a maximum-multiplicity root.

This last conclusion is already implied by the stronger pairwise Pascal-minor theorem in pairwise_pascal_witness_obstruction.md; it is included here to show how the shear/triangular transport specializes to a binary witness word. The genuinely new target is the case \(t\ge3\), when several shear parameters act on the same binary form.

## Remaining algebraic target

A uniform strengthening of the tensor bound would follow from a useful upper bound on the observability span after imposing (6), rather than on the generic span. The common binary-form representation suggests several concrete intermediate questions:

1. For distinct shear parameters \(D_1,\ldots,D_t\), determine the maximal possible rank of the prefix evaluation map
   \[
   (g_0,\ldots,g_\delta)\longmapsto
   \left(
   \sum_{j=0}^k\binom{n-j}{k-j}D_i^{k-j}g_j
   \right)_{\substack{1\le k\le\delta\\1\le i\le t}}
   \]
   subject to at least one zero in each \(k\)-row.
2. Combine those row-wise zero constraints with the factorization
   \[
   F(U,V)=\prod_i(V-a_iU)^{m_i}
   \]
   and the multiplicity of each selected root; arbitrary coefficient vectors are not admissible.
3. Use the additive-group law (5) to show that a long zero-cover window forces either a bounded number of distinct shear parameters or an impossible multiplicity pattern.

No such uniform rank theorem has been proved here. In particular, the Möbius transport identity alone does not improve the finite-window tensor bound, does not exclude the near-squarefree profile, and is not an unrestricted CA proof.
