# Two interior labels with a boundary maximum: reduction to a one-dimensional descent-set obstruction

**Status.** A proved reduction and a precise remaining case, not a full exclusion. It uses the marked-witness/descent-set identity in RESEARCH.md and the boundary-witness lemma in pairwise_pascal_witness_obstruction.md.

Assume, for contradiction or classification, that a nontrivial CA polynomial f of degree n has exactly two distinct interior root labels a,b, and that a maximum-multiplicity root A lies on the convex-hull boundary. Let M be the maximum multiplicity and δ=n−M. The pairwise Pascal theorem gives
\[
m_a+m_b\le M.
\tag{1}
\]
The centroid c of f is the unique root of f^(n−1). Boundary roots cannot witness this high derivative, so c is one of a,b. Relabel so c=a and translate a to 0; write b=w≠0.

## The M-th derivative

Put h=f^(M). It has degree δ and the same centroid 0 as f. For every s=0,…,δ−1, the CA condition for f^(M+s) and the boundary-witness lemma imply
\[
h^{(s)}(0)=0\quad\text{or}\quad h^{(s)}(w)=0.
\tag{2}
\]
In particular, h(0)=0 or h(w)=0.

The marked-witness recurrence from RESEARCH.md applies to h: normalize h to be monic and write
\[
h(X)=\sum_{m=0}^{\delta}\binom{\delta}{m}b_mX^{\delta-m},
\qquad b_0=1,\quad b_1=0.
\]
For each m=1,…,δ, choose r_m∈{0,w} with h^(δ−m)(r_m)=0. The exact triangular recurrence is
\[
b_m=-\sum_{j<m}\binom mj b_j r_m^{m-j}.
\tag{3}
\]
Let T={m:r_m=w}. If r_m=0 then b_m=0; if r_m=w then b_m=z_mw^m, where
\[
z_m=-\sum_{j\in\{0\}\cup T,\ j<m}\binom mj z_j,
\qquad z_0=1.
\]
The descent-set identity recorded in RESEARCH.md gives
\[
\sum_{m\in\{0\}\cup T}\binom\delta m z_m
=(-1)^{|T|}\beta_\delta(T),
\tag{4}
\]
where βδ(T) is the positive number of permutations of δ with descent set exactly T.

If h(w)=0, then evaluating the displayed Taylor expansion at w and using (4) gives
\[
0=h(w)=w^\delta(-1)^{|T|}\beta_\delta(T),
\]
impossible. Therefore h(w)≠0 and (2) forces h(0)=0. The top derivative h^(δ−1) has its unique root at the centroid 0, so the witness for m=1 is 0; h(0)=0 makes the witness for m=δ also 0. Consequently
\[
T\subseteq\{2,3,\ldots,\delta-1\}.
\tag{5}
\]
If T is empty, (3) gives h(X)=X^δ. Integrating M times shows
\[
f(X)=C X^n+\sum_{j=1}^{M-1}c_jX^j
\]
in centroid coordinates. The boundary root A is nonzero and has multiplicity M, but this polynomial has at most M monomials; the sparse-root multiplicity lemma bounds every nonzero root multiplicity by M−1. Contradiction.

Thus any hypothetical two-interior-label configuration in this case must have a **nonempty** set T⊆{2,…,δ−1}, and it necessarily satisfies
\[
h(w)=(-1)^{|T|}\beta_\delta(T)w^\delta\ne0.
\tag{6}
\]

## Exact remaining obstacle

The remaining case is not eliminated by (6). The second interior root b=w is a root of f but not of h=f^(M), and the boundary maximum root A has multiplicity M. In centroid coordinates, f is the M-fold antiderivative of h plus a polynomial of degree at most M−1. The boundary multiplicity imposes M Taylor conditions at A, while f(0)=f(w)=0 impose two more constraints. A proof now needs to show that these conditions are incompatible with the explicit nonempty-T coefficients in (3)–(6), or produce an exact exceptional configuration. The descent-set identity alone only proves h(w)≠0; that is compatible with f(w)=0 when the multiplicity of w in f is less than M.

This is a focused route to exclude the two-interior-label case with a boundary maximum. It is not yet a theorem excluding that case, and no claim is made for three or more interior labels.
