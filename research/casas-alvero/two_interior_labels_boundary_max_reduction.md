# Two interior labels with a boundary maximum: partial descent-set reduction and its obstruction

**Status.** The exactly-two-interior-label case is now excluded for deficiencies 2≤δ≤8 in every degree, by exact all-M resultant and coefficient-sign certificates. For δ≥9 the note gives a proved reduction and a precise remaining determinant problem, not a full exclusion. It uses the marked-witness/descent-set identity in RESEARCH.md and the boundary-witness lemma in pairwise_pascal_witness_obstruction.md.

Assume, for contradiction or classification, that a nontrivial CA polynomial f of degree n has exactly two distinct interior root labels a,b, and that a maximum-multiplicity root A lies on the convex-hull boundary. Let M be the maximum multiplicity and δ=n−M. The pairwise Pascal theorem gives
\[
m_a+m_b\le M.
\tag{1}
\]
Since both interior multiplicities are positive, neither can equal M. Thus a maximum-multiplicity root A necessarily lies on the convex-hull boundary; the boundary-maximum assumption is automatic in the exactly-two-interior-label case.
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


## Analytic elimination when δ=4

The same two-interior configuration is also excluded for δ=4, uniformly in M. The two-endpoint restriction and the h(0)/h(1) dichotomy leave exactly six witness sets:
\[
T=\{2\},\{3\},\{2,3\},\{4\},\{2,4\},\{3,4\}.
\]
The corresponding monic centered polynomials h=f^(M), obtained directly from recurrence (3), are respectively
\[
\begin{array}{c|l}
T&h(X)\\
\{2\}&X^4-6X^2\\
\{3\}&X^4-4X\\
\{2,3\}&X^4-6X^2+8X\\
\{4\}&X^4-1\\
\{2,4\}&X^4-6X^2+5\\
\{3,4\}&X^4-4X+3.
\end{array}
\]

For a general h(X)=\sum_{j=0}^4 c_jX^j, the unique f with f^(M)=h and an M-fold root at A is
\[
f(X)=\sum_{j=0}^4 c_j\frac{j!}{(M+j)!}R_{M+j,M}(X;A).
\]
The identities
\[
R_{M+j,M}(0;A)=(-1)^M A^{M+j}\binom{M+j-1}{M-1},
\]
\[
R_{M+j,M}(1;A)=(1-A)^M
\sum_{s=0}^j\binom{M+s-1}{s}A^s
\]
show that f(0)=f(1)=0 is equivalent, since A≠0,1, to
\[
P_M(A):=\sum_{j=0}^4\frac{c_jA^j}{M+j}=0,
\]
\[
Q_M(A):=\sum_{j=0}^4c_j\frac{j!}{(M+1)(M+2)\cdots(M+j)}
\left(\sum_{s=0}^j\binom{M+s-1}{s}A^s\right)=0.
\]
The exact symbolic certificate [two_interior_delta_four_resultant.py](two_interior_delta_four_resultant.py) computes the numerator of Res_A(P_M,Q_M) for each of the six T.

For T={2},{3},{2,3},{4},{3,4}, after substituting M=t+2, every coefficient of the resultant numerator has one strict sign, so it is nonzero for every integer t≥0. For T={2,4}, the exact Sturm variation counts of the shifted resultant numerator at t=0,1,2,+∞ are 3,3,2,2. Hence it has no root in [0,1], exactly one root in (1,2), and no root in [2,+∞); in particular it has no nonnegative integer root. Thus all six resultants are nonzero for every integer M≥2. No complex A can satisfy both f(0)=0 and f(1)=0.

Consequently the exactly-two-interior-label case is excluded for δ=2,3,4 in all degrees. This is a general deficiency restriction, not a finite-degree search. The argument still does not control δ≥5, nor does it handle three or more interior labels.


## Analytic elimination when δ=5 and δ=6

The same symbolic method extends to deficiencies five and six. The exact script [two_interior_delta_five_six_resultant.py](two_interior_delta_five_six_resultant.py) generates all witness sets permitted by the two branches and the two-endpoint obstruction, constructs P_M and Q_M above, and computes their resultants over Q(M).

- For δ=5 it checks all 14 permitted T. Thirteen shifted resultant numerators have coefficients all strictly of one sign. The sole exceptional pattern is T={3,5}; its Sturm variations at t=0,1,2,3,4,+∞ are 8,7,7,7,7,7. It has one positive root, lying in (0,1), and no other positive roots. Hence it has no nonnegative integer root t=M−2.
- For δ=6 it checks all 30 permitted T. Twenty-nine shifted resultant numerators have coefficients all strictly of one sign. The sole exceptional pattern is T={4,6}; its Sturm variations at t=0,1,2,3,4,+∞ are 12,11,11,10,10,10. Its positive roots lie one each in (0,1) and (2,3), with no others. Again it has no nonnegative integer root.

Thus the resultant is nonzero for every integer M≥2 in every permitted pattern. The exactly-two-interior-label case is now excluded for every deficiency
\[
\boxed{2\le\delta\le6.}
\]
This is still not a uniform bound on δ, and it says nothing yet about three or more interior labels. The next exact target on this route is the general resultant nonvanishing statement for arbitrary δ, or at least δ=7.


## Analytic elimination when δ=7

The exact symbolic certificate [two_interior_delta_seven_resultant.py](two_interior_delta_seven_resultant.py) completes the same argument at δ=7. It generates all 62 permitted witness sets T and computes the cleared resultant in Q[M]. For 58 patterns, the resultant numerator already has coefficients of one strict sign after M=t+2. Four patterns require an additional integer shift before the coefficients have one strict sign:
\[
\begin{array}{c|c|c}
T&K&\text{integers checked below }K\\
\{5,7\}&1&t=0\\
\{3,5,7\}&3&t=0,1,2\\
\{2,3,4,6\}&5&t=0,1,2,3,4\\
\{2,3,5,6\}&1&t=0.
\end{array}
\]
For each exceptional pattern, the exact resultant numerator is nonzero at every listed integer t; after shifting by K its coefficients are all strictly of one sign, so it is nonzero for every t≥K. Therefore no permitted pattern has a common A for any integer M≥2.

Combining the preceding sections, the exactly-two-interior-label case is now excluded in every degree whenever
\[
\boxed{2\le\delta\le7.}
\]
The remaining two-interior case has δ≥8. The much harder case of three or more interior labels is still open; no unrestricted proof is claimed.


## Analytic elimination when δ=8

The exact certificate [two_interior_delta_eight_resultant.py](two_interior_delta_eight_resultant.py) treats all 126 permitted witness sets T. For 116 patterns, the cleared resultant numerator already has coefficients of one strict sign after t=M−2. The ten exceptional patterns become coefficient-definite after the indicated additional shift K; the script checks the finitely many lower integer values exactly and verifies each is nonzero:
\[
\begin{array}{c|r}
T&K\\
\{6,8\}&4\\
\{2,6,8\}&3\\
\{3,6\}&1\\
\{2,4,6,8\}&1\\
\{2,4,5,6\}&1\\
\{4,7\}&1\\
\{2,3,5,7\}&4\\
\{3,4,5,7\}&12\\
\{2,3,4,5,7\}&1\\
\{3,5,6,7\}&1.
\end{array}
\]
Thus the exactly-two-interior-label case is excluded for δ=8 in every degree as well. The current all-degree result on this route is therefore
\[
\boxed{\text{exactly two interior root labels and }2\le\delta\le8
\quad\text{are impossible}.}
\]
For δ≥9 the symbolic resultant family has not yet been controlled. Three or more interior labels remain the central unrestricted obstruction.
