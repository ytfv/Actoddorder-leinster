# Audit correction: single-interior-label Taylor gap

This note supersedes the malformed geometric-test paragraph in \`single_interior_label_taylor_gap.md\`. The earlier file's displayed mathematics was also corrupted by escaping during the first write; use the formulas below as the authoritative statement. The branch advanced concurrently during attempted repair, so the original file was not force-overwritten.

Let \(f\in\mathbb C[X]\) be monic, nontrivial, centered and Casas–Alvero of degree \(n\). Let \(M\) be its largest root multiplicity, \(\delta=n-M\), and \(t\) the number of distinct root labels in the relative interior of the convex hull (relative to the affine span).

Using the existing convex-hull witness lemma, every root of \(f^{(n-k)}\), for \(1\le k\le\delta\), that is also a root label of \(f\) must be an interior label: a boundary label of multiplicity \(m_i\le M\) cannot remain a root after \(n-k\ge M\ge m_i\) differentiations.

If \(t=1\), with unique interior label \(c\), the CA condition therefore forces
\[
f^{(n-k)}(c)=0\quad(1\le k\le\delta).
\]
Since \(f(c)=0\), Taylor expansion gives the exact identity
\[
f(c+Z)=Z^n+\sum_{j=1}^{M-1}u_jZ^j.
\]
Indeed, the Taylor coefficients of degrees \(M,M+1,\ldots,n-1\) vanish, and the constant coefficient vanishes. In particular \(M=1\) is impossible in this case, since it would imply \(f(c+Z)=Z^n\), contrary to nontriviality. Thus the one-interior-label branch, if it exists, has \(M\ge2\).

The earlier proposed geometric test \(g(Z)=Z^4-Z\) is **not** a counterexample to this Taylor-gap implication: it has the desired centered root geometry (one interior label, three boundary labels), but it is not CA and does not satisfy the Taylor gap. Its only valid role is to show that the geometric configuration \(t=1\), \(M=1\) can occur for a centered polynomial absent the CA witness equations. It has no common root with \(g'(Z)=4Z^3-1\).

**Remaining obstacle:** exploit the simultaneous CA equations for derivative degrees \(1,\ldots,\delta\) to rule out or bound the low-degree tail \(\sum_{j=1}^{M-1}u_jZ^j\) when \(M\ge2\), and then obtain a bound uniform in the number \(t\) of interior labels. The one-label Taylor gap alone does not finish the theorem.