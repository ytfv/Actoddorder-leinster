# Two-centre Taylor-support uncertainty for a polynomial

**Status:** exact characteristic-zero lemma, with an exact finite hostile audit. It is a pairwise support restriction for every polynomial, independent of its roots or multiplicities. Its application to the Casas–Alvero zero-cover is a new necessary condition, not a proof of the unrestricted conjecture.

## 1. The two-centre theorem

Let K be a field of characteristic zero and let P in K[X] have degree d at least 1. For a in K, define its Hasse-Taylor support size
\[
s_a(P)=\#\{0\le j\le d:H_jP(a)\ne0\}.
\]
The coefficient H_d P(a) is the nonzero leading coefficient, so s_a(P) is at least 1.

**Theorem.** For any two distinct points a,b in K,
\[
s_a(P)+s_b(P)\ge d+2.\tag{1}
\]
Equivalently, if
\[
Z_a(P)=\{0\le j<d:H_jP(a)=0\},
\]
then
\[
|Z_a(P)|+|Z_b(P)|\le d.\tag{2}
\]

The assertion is sharp in every degree: for P(X)=X^u(X-1)^(d-u), the support sizes at 0 and 1 are d-u+1 and u+1, respectively, and their sum is exactly d+2.

## 2. Pascal-minor lemma

We use the following precise form of total positivity of the Pascal matrix.

**Lemma.** Let
\[
0\le k_0<\cdots<k_{m-1},\qquad
0\le j_0<\cdots<j_{m-1}.
\]
Then
\[
\det\left[\binom{j_\ell}{k_i}\right]_{0\le i,\ell<m}>0
\quad\Longleftrightarrow\quad
k_i\le j_i\ \text{for every }i,
\tag{3}
\]
and the determinant is zero otherwise.

For the zero direction, if j_i<k_i, the first i+1 columns have indices at most j_i<k_i. The last m-i rows (starting with row i) are zero in all those columns, so no permutation contributes to the determinant.

For positivity, use the planar directed lattice with vertices (x,y) in the nonnegative integer quadrant and steps
\[
(x,y)\to(x+1,y),\qquad (x,y)\to(x+1,y-1).
\]
The number of paths from source (0,k) to sink (j,0) is binom(j,k). By the Lindström–Gessel–Viennot determinant lemma, the determinant in (3) is the signed count of vertex-disjoint path families connecting the sources (0,k_i) to the sinks (j_l,0). Planarity forces a vertex-disjoint family to preserve the order of sources and sinks, so only the identity pairing contributes. Such a family exists when k_i<=j_i: connect (0,k_i) to (j_i,0) by taking j_i-k_i horizontal steps first, then k_i down-right steps. For i<l, the strict inequalities k_i<k_l and j_i<j_l make these paths vertex-disjoint. The determinant is therefore a positive integer.

The warning is that not every Pascal minor is positive. For example,
\[
\begin{pmatrix}
\binom01&\binom31\\
\binom02&\binom32
\end{pmatrix}
=
\begin{pmatrix}0&3\\0&3\end{pmatrix}
\]
is singular. The proof below only uses a suffix minor for which the coordinatewise condition in (3) has been proved.

## 3. Proof of the two-centre theorem

An affine change of variable sends a to 0 and b to 1. The number of nonzero Taylor coefficients at either centre is unchanged: scaling a Taylor coefficient by a nonzero power of b-a cannot change whether it vanishes. We may therefore write
\[
P(X)=\sum_{\ell=0}^{s-1}c_\ell X^{j_\ell},
\qquad
0\le j_0<\cdots<j_{s-1}=d,\qquad c_\ell\ne0,
\tag{4}
\]
where s=s_0(P).

Suppose, contrary to (2), that at least s of the lower Taylor coefficients at 1 vanish. Choose s such indices and list them as
\[
0\le k_0<\cdots<k_{s-1}<d.
\]
Since
\[
H_{k_i}P(1)
=\sum_{\ell=0}^{s-1}\binom{j_\ell}{k_i}c_\ell,
\]
we have the square system
\[
\sum_{\ell=0}^{s-1}\binom{j_\ell}{k_i}c_\ell=0,
\qquad i=0,\ldots,s-1.
\tag{5}
\]

Call i bad if j_i<k_i. Let t be the largest bad index, and set t=-1 if there are none. Since j_{s-1}=d>k_{s-1}, we have t<=s-2.

For every row i>t, every column ell<=t is zero:
\[
j_\ell\le j_t<k_t<k_i
\quad\Longrightarrow\quad
\binom{j_\ell}{k_i}=0.
\]
If t=-1, this statement is vacuous. By maximality of t, the suffix sequences satisfy
\[
k_i\le j_i\qquad(t<i\le s-1).
\]
Thus the suffix block
\[
\left[\binom{j_\ell}{k_i}\right]_{t<i,\ t<\ell}
\]
is square and has strictly positive determinant by (3). The last s-1-t equations in (5) therefore force
\[
c_{t+1}=\cdots=c_{s-1}=0.
\]
In particular c_{s-1}=0, contradicting (4). Hence at most s-1 lower Taylor coefficients at 1 vanish. This proves (2), and (1) follows because there are d+1 Taylor coefficients in total at either centre. QED.

## 4. Application to the Casas–Alvero zero-cover

Let f=X^M Q be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial, after translating a maximum-multiplicity root to 0, with
\[
\deg Q=\delta=n-M,\qquad Q(0)\ne0.
\]
Put
\[
R=H_Mf
=\sum_{j=0}^{\delta}\binom{M+j}{M}q_jX^j
\quad\text{when}\quad
Q(X)=\sum_{j=0}^{\delta}q_jX^j.
\tag{6}
\]
Then deg R=δ. Hasse composition gives
\[
H_jR=\binom{M+j}{M}H_{M+j}f.
\tag{7}
\]
Since the scalar in (7) is nonzero in characteristic zero, the CA property says that every H_j R, 0<=j<δ, vanishes at at least one root label of f.

For each distinct root label a_i of f, define
\[
Z_i=\{0\le j<\delta:H_jR(a_i)=0\}.
\tag{8}
\]
The root labels' zero sets cover all the reduced derivative indices:
\[
\bigcup_i Z_i=\{0,\ldots,\delta-1\}.
\tag{9}
\]
The new theorem gives the pairwise restriction
\[
\boxed{|Z_i|+|Z_\ell|\le\delta\qquad(i\ne\ell).}
\tag{10}
\]
This applies to every pair of distinct root labels, including the anchored maximum-multiplicity root at 0. It is independent of the multiplicities.

At the anchored root,
\[
H_jR(0)=\binom{M+j}{M}q_j,
\]
so Z_0 is exactly the set of zero coefficients among q_0,...,q_{δ-1}.

For a nonzero root a_i of Q of multiplicity m_i, the reduced Euler-beta capacity theorem in reduced_euler_beta_witness_capacity.md gives at least m_i nonzero lower jets H_jR(a_i), j<δ. Thus
\[
|Z_i|\le\delta-m_i.
\tag{11}
\]
Equations (10) and (11) combine the two-centre support uncertainty with the rootwise multiplicity budget.

If there are exactly two distinct root labels, (9) and (10) force their zero sets to be disjoint and to partition all δ derivative indices. For three or more labels, the pairwise inequalities and cover are not contradictory by themselves. For instance, with δ=3, the abstract sets
\[
Z_1=\{0\},\qquad Z_2=\{1\},\qquad Z_3=\{2\}
\]
cover all three indices and satisfy every pairwise bound |Z_i|+|Z_j|<=3. This is only a feasible set pattern, not a polynomial or a CA example.

## 5. Why this does not yet resolve the growing-root-count case

The new bound couples the whole Taylor support at two different centres, even when neither centre is a maximum-multiplicity root. It also pinpoints the exact equality structure in the two-label case.

But the problem asks for simultaneous control of three or more centres. The two-centre argument chooses a square Pascal minor after taking the last bad index. For three or more centres, simply stacking evaluation rows is not enough: multipoint_pascal_extension_counterexample.md gives a seven-term-rooted exact polynomial whose rows at three distinct interior nodes are proportional. The higher-derivative/Appell identities must enter essentially.

A concrete next target is a multi-centre analogue that retains derivative orders at the additional centres, rather than only their values. Equivalently, for the root-indexed jet matrix
\[
\mathcal A_{i,j}=H_jR(a_i),
\]
one needs an algebraic restriction on the simultaneous zero pattern that is stronger than (9), (10), and the column degree bounds |{i:H_jR(a_i)=0}|<=δ-j. The existing confluent-Hermite matrix supplies derivative-shift rows, but no proof has yet combined its determinant with the sparse Pascal suffix minors to obtain a root-count-independent deficiency upper bound.

Therefore (10)–(11) are genuine all-root necessary conditions, but they do not exclude an unbounded number of distinct roots. No unrestricted proof or characteristic-zero counterexample is claimed.

## 6. Exact reproducibility audit

Run:
    python research/casas-alvero/two_centre_taylor_support_audit.py
using SymPy 1.14.0. The checker works over Q, performs exact matrix ranks/determinants, and tests every support set S contained in {0,...,d} and containing d, together with every set T contained in {0,...,d-1} of |S| proposed vanishing Taylor coefficients.

For degrees 1 through 9, it checks
\[
1,\ 4,\ 15,\ 56,\ 210,\ 792,\ 3003,\ 11440,\ 43758
\]
patterns respectively, for a total of **59,279** exact cases. It also checks the Pascal-minor criterion through degree 7, the singular-minor hostile example above, and sharpness examples in every tested degree.

This computation is an audit of the proof and of the most obvious failure modes. The arbitrary-degree theorem is the exact suffix-minor argument in §§2–3, not an extrapolation from the finite search.

## 7. Formalization status

No Lean formalization is claimed for the Pascal-minor positivity or the two-centre theorem. The proof is an exact finite-dimensional argument over a characteristic-zero field. The existing Lean files formalize other Casas–Alvero reductions, but they do not currently certify this lemma.
