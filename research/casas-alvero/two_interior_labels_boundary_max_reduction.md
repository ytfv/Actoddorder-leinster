# Two interior labels with a boundary maximum: partial descent-set reduction and its obstruction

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
The top derivative h^(δ−1) is a nonzero constant multiple of X, so its unique root is 0. Thus the witness for s=δ−1 is necessarily 0.

Normalize h to be monic and write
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

There are two genuinely different branches.

1. **If h(0)=0**, then r_δ=0, so δ∉T. Also r_1=0 from the top derivative, hence 1∉T. Therefore T⊆{2,…,δ−1}. The descent-set identity recorded in RESEARCH.md applies in this case and gives
   \[
   h(w)=w^\delta\sum_{m\in\{0\}\cup T}\binom\delta m z_m
   =(-1)^{|T|}\beta_\delta(T)w^\delta.
   \]
   If T is nonempty this is nonzero, since βδ(T) counts permutations with descent set exactly T. If T is empty, h(X)=X^δ. Integrating M times then gives
   \[
   f(X)=C X^n+\sum_{j=1}^{M-1}c_jX^j
   \]
   in centroid coordinates. The boundary root A is nonzero and has multiplicity M, but this polynomial has at most M monomials; the sparse-root multiplicity lemma bounds every nonzero root multiplicity by M−1. This is impossible. Thus the branch h(0)=0 forces T nonempty and h(w)≠0.

2. **If h(w)=0**, then r_δ=w and δ∈T. The descent-set identity does not give a contradiction: βδ(T)=0 whenever T contains δ, because a permutation of δ has no descent at position δ. This is a real obstruction to the tempting shortcut. For example, h(X)=X²−1 has centroid 0, h(1)=0, and h′(0)=0; it realizes the two-point derivative pattern for δ=2. It is not being claimed to arise from a CA polynomial f, but it proves that the descent-set argument alone cannot rule out this branch.

So the exact reduction is the dichotomy h(0)=0 (where the empty-T case is excluded) or h(w)=0 (where the current descent-set positivity argument is silent). No conclusion that h(w)≠0 is valid without first excluding the second branch.

## Exact remaining obstacle

In the h(0)=0 branch, the nonempty-T formula is compatible with f(w)=0 because the multiplicity of w in f may be less than M. In the h(w)=0 branch, the coefficient recurrence permits T containing δ and the descent-set count vanishes. The unresolved task is to combine the M-fold integration constraints, the boundary multiplicity at A, and f(0)=f(w)=0 to exclude both branches or exhibit a genuine CA configuration.

This is a focused route to exclude the two-interior-label case with a boundary maximum. It is not yet a theorem excluding that case, and no claim is made for three or more interior labels.


## Extra restriction from the two-endpoint obstruction

The boundary maximum A and the non-centroid interior root b are both different from the centroid 0. The two-endpoint witness obstruction therefore says that A and b cannot cover every derivative order 1,…,n−2. Since A witnesses all orders below M and every order at least M has an interior witness, at least one order q∈{M,…,n−2} must be witnessed by the centroid 0. In the notation above, the b-witness set T cannot be all of {2,…,δ}. Thus in the h(w)=0 branch, T contains δ but omits at least one index in {2,…,δ−1}. This is a genuine additional restriction on the exceptional branch; it still does not by itself prove the required Hermite gcd identity.

## Exact exploratory audit

The companion script two_interior_boundary_hermite_audit.py enumerates both branches above for 2≤M≤8 and 2≤δ≤8. It constructs h by the exact integer recurrence, integrates M times, imposes an M-fold root at a symbolic nonzero boundary point A, and computes the exact gcd of the resulting condition f(A)=0 with f(1)=0. It checks 1,778 branch/parameter cases and finds no common complex A in any case. This is reproducible evidence for a possible all-degree exclusion of the two-interior-label case, not a proof of that exclusion; the determinant/gcd identity for arbitrary M,δ is still missing.


## Analytic elimination when δ≤3

The preceding reductions give a complete exclusion of the two-interior-label case for deficiencies δ=2 and δ=3, in every degree n=M+δ.

- If δ=2, the branch h(0)=0 has T=∅ and is excluded by the sparse-root multiplicity lemma. The branch h(1)=0 has T={2}, so the boundary root A and the non-centroid root 1 witness every derivative order 1,…,n−2, contradicting the two-endpoint witness obstruction.
- If δ=3, the two-endpoint obstruction excludes T={2,3}. The only remaining patterns are T={2} with h(X)=X³−3X, or T={3} with h(X)=X³−1. The following exact calculation excludes both for every M≥2.

Set w=1 and let A≠0,1 be the boundary root of multiplicity M. For r≥M define the Taylor remainder
\[
R_{r,M}(X;A)=X^r-\sum_{q=0}^{M-1}\binom rq A^{r-q}(X-A)^q.
\]
It has a zero of order M at A. Since f^(M)=h, the unique polynomial f with this M-th derivative and an M-fold zero at A is:

**Case T={2}.** Here
\[
f=\frac{6}{(M+3)!}R_{M+3,M}
-\frac{3}{(M+1)!}R_{M+1,M}.
\]
Using
\[
R_{r,M}(0;A)=(-1)^M A^r\binom{r-1}{M-1}
\]
in f(0)=0 gives
\[
A^2=\frac{3(M+3)}{M+1}\le5.
\tag{7}
\]
Also
\[
R_{M+1,M}(1;A)=(1-A)^M(1+MA),
\]
\[
R_{M+3,M}(1;A)=(1-A)^M
\left(1+MA+\frac{M(M+1)}2A^2+
\frac{M(M+1)(M+2)}6A^3\right).
\]
Since A≠1, f(1)=0 simplifies, after using (7), to
\[
MA+M^2+2M-2=0.
\]
Thus A=−M−2+2/M, whose absolute value is at least 3 for M≥2. This contradicts (7), which gives |A|≤√5<3.

**Case T={3}.** Here
\[
f=\frac{6}{(M+3)!}R_{M+3,M}
-\frac{1}{M!}R_{M,M}.
\]
The condition f(0)=0 gives
\[
A^3=\frac{M+3}{M},
\]
so |A|>1. The condition f(1)=0, using A≠1 and the same formula for R_{M+3,M}(1;A), simplifies to
\[
1+MA+\frac{M(M+1)}2A^2=0.
\]
Both roots of this quadratic have squared modulus 2/[M(M+1)]<1, contradicting |A|>1.

Therefore no nontrivial CA polynomial with exactly two interior root labels can have δ=2 or δ=3. This is an all-degree statement in M, not a finite-degree search. The unresolved two-interior case begins at δ≥4; the unrestricted many-interior-label case remains open.
