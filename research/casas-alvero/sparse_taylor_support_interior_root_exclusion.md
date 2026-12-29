# Sparse Taylor support excludes one interior root label

**Status:** unconditional arbitrary-degree characteristic-zero theorem, conditional only on the convex-hull witness lemma already stated in this research folder. It rules out the entire case of exactly one distinct interior root label. It also gives a multiplicity inequality when a maximum-multiplicity root lies on the hull boundary.

## Sparse-root multiplicity lemma

Let
\[
P(Z)=\sum_{\ell=1}^{s}c_\ell Z^{e_\ell}\in\mathbb C[Z],
\qquad c_\ell\ne0,\quad 0\le e_1<\cdots<e_s.
\]
Every nonzero root \(\alpha\) of \(P\) has multiplicity at most \(s-1\).

**Proof.** If \(\alpha\ne0\) had multiplicity at least \(s\), then \(P^{(q)}(\alpha)=0\) for \(q=0,\ldots,s-1\). The resulting linear system in \(c_\ell\) has matrix
\[
((e_\ell)_q\alpha^{e_\ell-q})_{0\le q<s,\,1\le\ell\le s},
\]
where \((x)_q=x(x-1)\cdots(x-q+1)\). Factoring \(\alpha^{-q}\) from row \(q\) and \(\alpha^{e_\ell}\) from column \(\ell\) leaves the evaluation matrix \(((e_\ell)_q)\). Its determinant is the Vandermonde determinant \(\prod_{i<j}(e_j-e_i)\), since the falling factorials are monic polynomials of degrees \(q\). It is nonzero. Thus all \(c_\ell\) would be zero, a contradiction. \(\square\)

## The one-interior-label exclusion

Let \(f\in\mathbb C[X]\) be monic, nontrivial and Casas–Alvero of degree \(n\). Let \(M\) be its maximum root multiplicity and \(\delta=n-M\). Suppose exactly one distinct root label \(c\) lies in the relative interior of the convex hull of the root set.

For each \(k=1,\ldots,\delta\), the derivative order \(n-k\) is at least \(M\). A boundary root of multiplicity at most \(M\) cannot be a common root of \(f\) and this derivative. The CA property therefore forces
\[
f^{(n-k)}(c)=0\qquad(1\le k\le\delta).
\]
Let \(m\) be the multiplicity of \(c\). The Taylor expansion at \(c\) is consequently
\[
f(c+Z)=Z^n+\sum_{j=m}^{M-1}u_jZ^j,\qquad u_m\ne0.
\tag{1}
\]
In particular \(m<M\): if \(m=M\), all derivatives of orders \(1,\ldots,n-1\) vanish at \(c\), making \(f=(X-c)^n\).

Now choose a root \(a\) of multiplicity \(M\). Since \(m<M\), \(a\ne c\), so \(\alpha=a-c\ne0\) is a root of multiplicity \(M\) of the sparse polynomial \(P(Z)=f(c+Z)\).

The nonzero monomial support of (1) is contained in
\[
\{m,m+1,\ldots,M-1,n\},
\]
which has \(M-m+1\) elements. The sparse-root multiplicity lemma says that the multiplicity of \(\alpha\) is at most
\[
(M-m+1)-1=M-m<M.
\]
This contradicts its multiplicity \(M\). Therefore:

\[
\boxed{\text{A nontrivial complex CA polynomial cannot have exactly one interior root label.}}
\]

No assumption about the centroid being a root is needed. The key point is the gap in the Taylor support at the unique interior witness.

## A multi-interior extension when a maximum root is on the boundary

Suppose there are \(t\) interior root labels \(c_1,\ldots,c_t\), and at least one maximum-multiplicity root \(a\) lies on the convex-hull boundary. For each \(k=1,\ldots,\delta\), choose one interior CA witness for derivative order \(n-k\); boundary labels cannot witness it. Let \(K_i\) be the set of indices assigned to \(c_i\). Then the \(K_i\) partition \(\{1,\ldots,\delta\}\).

Write \(m_i\) for the multiplicity of \(c_i\). At \(c_i\), the Taylor coefficients of degrees \(0,\ldots,m_i-1\) vanish, and the coefficients of degrees \(n-k\), \(k\in K_i\), vanish by the assigned witness equations. These are disjoint degree sets because \(m_i\le M\) and \(n-k\ge M\). Thus the Taylor polynomial at \(c_i\) has at most
\[
n-m_i+1-|K_i|
\]
nonzero monomials. The boundary maximum root \(a\ne c_i\) remains a nonzero root in this translated coordinate, with multiplicity \(M\). Applying the sparse-root lemma gives
\[
M\le n-m_i-|K_i|,
\qquad\text{hence}\qquad
|K_i|\le\delta-m_i.
\]
Summing over \(i\) yields the necessary inequality
\[
\boxed{\sum_{i=1}^{t}m_i\le (t-1)\delta.}
\tag{2}
\]
For \(t=1\), (2) is impossible because \(m_1\ge1\), recovering the exclusion above.

If every maximum-multiplicity root is itself an interior label, the argument for (2) does not apply to that label: the translated polynomial has no *other* root of multiplicity \(M\) available for the sparse-root contradiction. This is a genuine limitation, not a case silently covered by (2).

## Remaining unrestricted gap

The result excludes \(t=1\) and constrains the total multiplicity of interior roots when a maximum-multiplicity root is on the boundary. It does not exclude \(t\ge2\), especially the case where all maximum-multiplicity roots are interior. A global proof still needs a way to combine the sparse Taylor supports at several interior labels, with their derivative-witness assignments, or to force a maximum root onto the boundary.

The sparse-root lemma is proved above over \(\mathbb C\) and needs no computational certificate. This note has not yet been Lean-formalized. No full Casas–Alvero proof or counterexample is claimed.
