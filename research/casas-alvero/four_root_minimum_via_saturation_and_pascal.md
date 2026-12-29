# Four distinct roots are necessary: saturation plus pairwise Pascal loads

**Status:** An all-degree characteristic-zero corollary of two independent branch theorems. It is not a finite-degree search and uses no conjectural lemma. It excludes every three-distinct-root configuration, but it does not bound the number of roots in general.

## Statement

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\). Let its distinct roots be \(a_1,\ldots,a_r\), with multiplicities \(m_i\), and put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
For each \(k=1,\ldots,\delta\), choose one root witness for \(f^{(n-k)}\), and let \(q_i\) be the number of these selected witnesses equal to \(a_i\). Let \(c\) be the centroid root, which is the unique common root of \(f\) and \(f^{(n-1)}\).

Then
\[
\boxed{r\ge4.}
\]
More precisely, after choosing any maximum-multiplicity label \(\alpha\), every nonmaximum root label \(b\ne c\) obeys
\[
\boxed{m_b+q_b\le\delta-1.}\tag{1}
\]
This strengthens the basic sparse-Taylor capacity \(m_b+q_b\le\delta\) at every non-centroid label.

## Proof of the strict non-centroid capacity

Translate \(b\) to zero and write
\[
f(X)=\sum_{j=0}^n A_jX^j.
\]
Let \(t_b=\#\{j:A_j\ne0\}\), the number of nonzero Taylor coefficients at \(b\).

Since \(b\) has multiplicity \(m_b\), the first \(m_b\) Taylor coefficients vanish. For each selected high derivative index \(k\) assigned to \(b\), the common-root condition gives
\[
f^{(n-k)}(b)=0,
\]
so the Taylor coefficient of degree \(n-k\) also vanishes. These are distinct from the first \(m_b\) coefficients because \(n-k\ge n-\delta=M\ge m_b\). Therefore
\[
t_b\le n+1-m_b-q_b. \tag{2}
\]

The sparse-root Vandermonde lemma says that a nonzero polynomial with \(t\) nonzero monomial terms has multiplicity at most \(t-1\) at every nonzero root. Apply it at the distinct maximum-multiplicity root \(\alpha\ne b\), whose multiplicity is \(M\). We obtain
\[
t_b\ge M+1. \tag{3}
\]
If equality held in (3), the Taylor support at \(b\) would have exactly \(M+1\) terms. The branch's sparse-Taylor saturation rigidity theorem says that a root label with exactly \(M+1\) Taylor terms must be the centroid. Since \(b\ne c\), equality is impossible, so \(t_b\ge M+2\). Combining with (2) gives
\[
M+2\le n+1-m_b-q_b,
\]
which is exactly (1).

The two ingredients are recorded independently in nonmax_root_witness_load_bound.md (sparse Taylor/Vandermonde capacity) and taylor_saturation_centroid_rigidity.md (equality case).

## Exclusion of three distinct roots

Assume \(r=3\), and choose a maximum-multiplicity root \(\alpha\).

**Case 1: \(\alpha\ne c\).** Let \(b\) be the third root, distinct from both \(\alpha\) and the centroid root \(c\). The strict capacity (1) gives
\[
m_b+q_b\le\delta-1. \tag{4}
\]
The all-root pairwise Pascal inequality applied to \(\alpha,c\) gives
\[
M+m_c+q_\alpha+q_c\le n,
\]
or
\[
m_c+q_\alpha+q_c\le\delta. \tag{5}
\]
Since \(m_b+m_c=\delta\) and \(q_b+q_c+q_\alpha=\delta\), equations (5) imply
\[
m_b+q_b
=2\delta-(m_c+q_c+q_\alpha)
\ge\delta,
\]
contradicting (4).

**Case 2: \(\alpha=c\).** Let the other two labels be \(b,d\). Pairwise Pascal applied to \((\alpha,b)\) and \((\alpha,d)\) gives
\[
m_b+q_b+q_\alpha\le\delta,\qquad
m_d+q_d+q_\alpha\le\delta.
\]
Adding and using \(m_b+m_d=\delta\), \(q_b+q_d=\delta-q_\alpha\), yields
\[
2\delta+q_\alpha\le2\delta,
\]
so \(q_\alpha=0\). But \(k=1\) corresponds to the derivative \(f^{(n-1)}\), whose unique witness is the centroid \(c=\alpha\). Hence \(q_\alpha\ge1\), a contradiction.

Thus \(r=3\) is impossible. The cases \(r=1\) and \(r=2\) are respectively a pure power and the already excluded two-root case. Hence every nontrivial CA polynomial has at least four distinct roots. \(\square\)

## What the corollary does and does not do

The strict capacity (1) applies separately to every non-centroid, nonmaximum root. It is independent of the number of distinct roots and does not use any p-adic assumption. The pairwise theorem also yields, for every pair \(i\ne j\),
\[
m_i+m_j+q_i+q_j\le n.
\]
Together these give a stronger description of the witness allocation than either result alone.

They do not bound \(r\) from above. For \(r\ge4\), the sum of the strict capacities can accommodate all \(\delta\) high derivative indices. The minimum root count is improved to four, but the central unbounded-root-count problem remains: no contradiction is obtained when the witness allocation is spread over an unbounded set of non-centroid labels.

No Lean formalization is claimed for this synthesis; its two cited input theorems have the paper proofs recorded in their respective source notes. No full unrestricted proof or counterexample is claimed.
