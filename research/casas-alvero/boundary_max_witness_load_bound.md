# Boundary-maximum per-node witness-load bound

**Status:** Unconditional all-degree necessary condition, using the branch's convex-hull boundary-witness lemma and its Pascal-minor lemma. An exact rational regression checks the determinant construction through deficiency 8. This is not a full Casas–Alvero proof.

## Theorem

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\). Let \(M\) be its maximum root multiplicity, assume a root \(a\) of multiplicity \(M\) lies on the boundary of the convex hull of the distinct roots, and put
\[
\delta=n-M.
\]
For each \(k\in\{1,\ldots,\delta\}\), choose one CA witness \(w_k\) for \(f^{(n-k)}\), and let \(K_b\) be the set of indices \(k\) for which the chosen witness is a particular interior root label \(b\), of multiplicity \(v\). Then
\[
\boxed{v+|K_b|\leq\delta.} \tag{1}
\]

Equivalently, an interior root of multiplicity \(v\) can witness at most \(\delta-v\) of the \(\delta\) high derivatives \(f^{(M)},\ldots,f^{(n-1)}\).

## Proof

The boundary-witness lemma says that no boundary root can witness a derivative of order at least \(M\). Therefore every \(w_k\), \(1\leq k\leq\delta\), is an interior root label.

Fix one such label \(b\), with multiplicity \(v\), and let \(s=|K_b|\). If \(s=0\), (1) is immediate from \(v\leq\delta\), since the distinct roots \(a,b\) have multiplicities summing to at most \(n\). Suppose \(s>0\).

Translate and scale so \(a=0\) and \(b=1\), and write
\[
f(X)=\sum_{j=M}^{n}A_jX^j,\qquad A_n=1.
\]
The lower exponents are absent because the multiplicity at zero is \(M\). Since \(b=1\) has multiplicity \(v\),
\[
f^{(q)}(1)=0\qquad(0\leq q<v).
\]
For each \(k\in K_b\), the witness condition also gives
\[
f^{(n-k)}(1)=0.
\]
Let
\[
Q_b=\{n-k:k\in K_b\}\subseteq\{M,M+1,\ldots,n-1\}.
\]
The two row sets \(\{0,\ldots,v-1\}\) and \(Q_b\) are disjoint.

Assume for contradiction that \(v+s\geq\delta+1\). List
\(Q_b=\{q_1<\cdots<q_s\}\), and retain the first
\(t=\delta+1-v\) rows \(q_1,\ldots,q_t\), together with rows
\(0,\ldots,v-1\). This gives exactly \(\delta+1\) distinct derivative rows.

Use columns \(M,M+1,\ldots,n\), also \(\delta+1\) in number. We check the componentwise Pascal condition. The first \(v\) rows are \(r_i=i-1\), and their corresponding columns are \(c_i=M+i-1\), so \(r_i\leq c_i\). For a retained high row \(q_j\), the fact that \(Q_b\) has \(s\) distinct elements in \([M,n-1]\) gives
\[
q_j\leq n-s+j-1.
\]
Since \(s\geq\delta+1-v\) and \(n=M+\delta\),
\[
q_j\leq M+v+j-2 < M+v+j-1,
\]
which is the corresponding column after the first \(v\) columns. Thus the sorted row sequence \(r_1<\cdots<r_{\delta+1}\) and column sequence \(c_1<\cdots<c_{\delta+1}\) satisfy \(r_i\leq c_i\) for every \(i\).

Divide each equation \(f^{(r_i)}(1)=0\) by \(r_i!\). In the monomial basis \(X^M,\ldots,X^n\), its coefficient in column \(j\) is \(\binom{j}{r_i}\). By the Pascal-minor lemma (the positive path-count proof in pairwise_pascal_witness_obstruction.md), the square matrix
\[
\left[\binom{c_j}{r_i}\right]_{i,j=1}^{\delta+1}
\]
has strictly positive determinant. Therefore the only coefficient vector annihilated by all these rows is zero. This contradicts \(A_n=1\). Hence \(v+s\leq\delta\), proving (1). \(\square\)

## Consequences and limitations

- The result strengthens the pairwise interior-label inequality when a maximum-multiplicity root lies on the boundary: it constrains each interior label separately, not just a pair.
- The centroid is an interior root and is the unique witness of \(f^{(n-1)}\), so its set \(K_c\) contains \(1\). In particular its multiplicity satisfies \(m_c\leq\delta-1\).
- The witness skeleton has at least three labels; if the maximum root is on the boundary, at least two distinct interior labels occur among the selected high witnesses. The inequalities \(m_b+|K_b|\leq\delta\) apply to each such label.
- Summing (1) over \(t\) interior labels gives only \(I+\delta\leq t\delta\), where \(I\) is their total multiplicity. Since \(I\leq\delta\) when the boundary maximum is removed, this sum does not contradict \(t\geq3\). No general control of the full witness allocation is obtained.
- The two-interior-label boundary-maximum reduction remains unresolved in two_interior_labels_boundary_max_reduction.md; this lemma is compatible with that open branch and does not close it.

## Exact regression

boundary_max_witness_load_audit.py enumerates every \(\delta\leq8\), every feasible interior multiplicity \(1\leq v\leq\delta\), and every subset \(K_b\subseteq\{1,\ldots,\delta\}\) with \(v+|K_b|\geq\delta+1\). It constructs the square Pascal minor used above and computes its determinant over \(\mathbb Q\) by exact Gaussian elimination. The observed result is:

- **1,793** square minors checked;
- every determinant is a positive integer (minimum observed determinant: \(2\));
- no exceptional row pattern occurs.

The regression is a check on the indexing and determinant construction only; the all-degree proof is the Pascal-minor lemma above, not extrapolation from these finite cases.

## Exact remaining obstacle

When the maximum-multiplicity root is on the boundary, every high-order witness lies in the interior, but the current inequalities still permit three or more interior labels with a growing witness allocation. A full proof needs a genuinely multipoint constraint coupling the derivative rows assigned to three or more labels, or a different global obstruction. The naive extension using root-value rows alone is false, as shown by multipoint_pascal_extension_counterexample.md. No unrestricted proof or counterexample is claimed.
