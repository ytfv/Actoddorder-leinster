# Sparse Taylor support: extension to an interior maximum root

This is an addendum to `sparse_taylor_support_interior_root_exclusion.md`. It removes the limitation there when the maximum-multiplicity root is interior, except that a unique interior maximum must be compared with the second-largest root multiplicity.

Let the distinct root labels be \(a_1,\ldots,a_r\), with multiplicities \(m_1\ge m_2\ge\cdots\), where \(m_1=M\) and \(m_2\) is the second-largest multiplicity. Let \(c_1,\ldots,c_t\) be the interior labels. For each \(k=1,\ldots,\delta=n-M\), choose one interior witness for \(f^{(n-k)}\), and let \(K_i\) be the set of k assigned to \(c_i\). The \(K_i\) partition \(\{1,\ldots,\delta\}\).

The sparse-root multiplicity lemma in the preceding note gives the following rule: if a root \(c\) has multiplicity \(m\), and \(K\) of the high Taylor coefficients of degrees \(n-k\), \(k\in K\), vanish at \(c\), then any *other* root \(a\) of multiplicity \(q\) satisfies
\[
q\le n-m-|K|.
\tag{1}
\]
Indeed, after translating \(c\) to zero, at most \(n-m+1-|K|\) monomials remain; a nonzero root of an s-term polynomial has multiplicity at most s−1.

There are two cases.

1. **At least two roots have multiplicity \(M\).** For every interior label \(c_i\), choose a maximum-multiplicity root different from \(c_i\). Applying (1) with \(q=M\) gives \(|K_i|\le\delta-m_i\). Summing,
   \[
   \boxed{\sum_{i=1}^t m_i\le(t-1)\delta.}
   \tag{2}
   \]

2. **There is a unique maximum-multiplicity root \(a_1\).** If \(a_1\) is not interior, the same argument gives (2). If \(a_1=c_1\) is interior, apply (1) to \(c_1\) using the second-largest root \(a_2\), of multiplicity \(m_2\), to obtain \(|K_1|\le\delta-m_2\). For each other interior label \(c_i\), use \(a_1\) as the other root to obtain \(|K_i|\le\delta-m_i\). Summing yields
   \[
   \boxed{m_2+\sum_{i=2}^t m_i\le(t-1)\delta.}
   \tag{3}
   \]

These inequalities cover all possibilities for the maximum multiplicity. For \(t=1\), (2) or (3) is impossible because the left side is positive, giving another proof that one interior label cannot occur.

For \(t\ge2\), the inequalities are nontrivial necessary conditions but are not yet contradictions. In particular, the unresolved regime includes configurations where \(t\) grows and the right side \((t-1)\delta\) can be large. The result does not establish a uniform bound on \(t\), and it does not solve the unrestricted conjecture.
