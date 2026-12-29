# Witness-load capacity away from a chosen maximum root

**Status:** Unconditional all-degree necessary condition. It uses only the sparse-root multiplicity lemma and the exact CA witness identities. It is stronger than the boundary-maximum Pascal-minor variant in boundary_max_witness_load_bound.md. This is not a proof of the unrestricted conjecture.

## Theorem

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\). Let \(\alpha\) be a root of maximum multiplicity \(M\), and put
\[
\delta=n-M.
\]
For each \(k\in\{1,\ldots,\delta\}\), choose a common-root witness \(w_k\) for \(f\) and \(f^{(n-k)}\). For any distinct root label \(b\ne\alpha\), let \(v=\operatorname{mult}_b(f)\) and
\[
K_b=\{k\in\{1,\ldots,\delta\}:w_k=b\}.
\]
Then
\[
\boxed{v+|K_b|\leq\delta.} \tag{1}
\]

In particular, every root label other than the chosen \(\alpha\) can witness at most \(\delta-v\) of the \(\delta\) high derivatives \(f^{(M)},\ldots,f^{(n-1)}\). No boundary, reality, or distinct-root-count hypothesis is needed.

## Proof

Translate \(b\) to zero and write the Taylor expansion
\[
g(X)=f(b+X)=\sum_{q=0}^{n}c_qX^q,
\qquad c_q=\frac{f^{(q)}(b)}{q!}.
\]
Because \(b\) is a root of multiplicity \(v\), we have \(c_q=0\) for \(0\leq q<v\). For each \(k\in K_b\), the witness condition gives
\[
f^{(n-k)}(b)=0.
\]
Since \(n-k\geq n-\delta=M\geq v\), these are \(|K_b|\) additional, distinct Taylor coefficients outside the initial multiplicity block. Thus at least \(v+|K_b|\) of the \(n+1\) coefficients \(c_0,\ldots,c_n\) vanish.

If \(v+|K_b|\geq\delta+1\), the polynomial \(g\) has at most
\[
n+1-(\delta+1)=M
\]
nonzero monomial terms. But \(\alpha-b\ne0\) is a root of \(g\) of multiplicity \(M\).

The sparse-root multiplicity lemma says that a nonzero polynomial with \(t\) nonzero monomial terms has multiplicity at most \(t-1\) at every nonzero root. For completeness, if
\(g(X)=\sum_{i=1}^t a_iX^{e_i}\) with distinct exponents and \(g\) had a nonzero root \(\xi\) of multiplicity at least \(t\), then the Euler derivatives
\[
(X\,d/dX)^j g(\xi)=\sum_{i=1}^t e_i^j a_i\xi^{e_i}=0,
\qquad 0\leq j<t,
\]
would give a homogeneous Vandermonde system in the nonzero quantities \(a_i\xi^{e_i}\). Its determinant \(\prod_{i<j}(e_j-e_i)\) is nonzero in characteristic zero, a contradiction.

Applying this lemma with \(t\leq M\) contradicts the multiplicity-\(M\) root \(\alpha-b\). Therefore \(v+|K_b|\leq\delta\). \(\square\)

## Global allocation consequence

Let \(r\) be the number of distinct roots, and let \(K_\alpha\) denote the high derivative indices whose chosen witness is the maximum root \(\alpha\). The sets \(K_\alpha\) and \(K_b\) for \(b\ne\alpha\) partition \(\{1,\ldots,\delta\}\). Summing (1) over all non-maximum roots gives
\[
\delta-|K_\alpha|
\leq \sum_{b\ne\alpha}(\delta-m_b)
=(r-1)\delta-\delta=(r-2)\delta.
\]
Hence
\[
\boxed{|K_\alpha|\geq(3-r)\delta.} \tag{2}
\]
For \(r=2\), this would require \(|K_\alpha|\geq\delta\). But \(f^{(M)}(\alpha)\ne0\), because the coefficient of \((X-\alpha)^M\) in \(f\) is nonzero; thus \(k=\delta\notin K_\alpha\), and \(|K_\alpha|\leq\delta-1\). This recovers the impossibility of a two-root nontrivial CA polynomial. For \(r\geq3\), (2) is vacuous; the per-root capacities (1) remain the useful information.

A slightly sharper reading of (1) is available without summing: for each non-maximum root \(b\), the CA assignment has to distribute its high-order derivative witnesses so that the number assigned to \(b\), plus the multiplicity of \(b\), never exceeds the *entire* deficiency \(\delta\). This constrains every individual bin of the witness allocation, even when the number of distinct roots grows.

## Relation to the geometric and Pascal constraints

- If a maximum-multiplicity root lies on the convex-hull boundary, all high-order witnesses are interior. Then every non-maximum root has \(K_\alpha=\varnothing\), and (1) applies to every interior witness label. This gives the theorem in boundary_max_witness_load_bound.md without its Pascal determinant.
- If the maximum root is interior, the high derivative assignments may include \(\alpha\); (1) still controls every other root. The pairwise Pascal inequality for two interior labels supplies additional constraints involving \(K_\alpha\) and \(K_b\).
- The capacity inequalities do not yet exclude three or more distinct roots. Summing them gives only (2), which is useful only in the already elementary two-root case.

## Exact remaining obstacle

The inequalities (1) control each non-maximum root separately, but they do not control how the \(\delta\) derivative orders are distributed among an unbounded number of distinct roots. To finish this route, one needs a genuinely multipoint constraint coupling three or more root labels and their assigned derivative orders, or a global argument that forces a particular root to exceed its capacity. The known two-node Pascal argument cannot simply be generalized by adding root-value rows; multipoint_pascal_extension_counterexample.md gives an exact obstruction. No unrestricted proof or counterexample is claimed.
