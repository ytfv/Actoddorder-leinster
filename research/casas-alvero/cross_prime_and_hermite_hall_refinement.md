# Cross-prime quotient degeneracy and a weighted-Hermite Hall bound

**Status (29 December 2026).** Two exact deductions and one exact obstruction for the growing-root-count route. These are necessary-condition/strategy results only; they do not prove the unrestricted Casas–Alvero conjecture.

The existing [critical-witness coefficient lift](critical_witness_coefficient_lift.md) proves, for every exact prime-power divisor \(q=p^{v_p(n)}\parallel n\),
\[
\boxed{\delta\ge 2q.}\tag{1}
\]
Thus every prime-power factor of \(n\) is at most \(\lfloor\delta/2\rfloor\). The purpose of this note is to examine what the full marked quotient and the confluent-Hermite matching add beyond (1).

## 1. Cross-prime marked intersections are vacuous for deficiency-one quotients

Suppose \(q=p^a\parallel n\), \(N=n/q\), and the characteristic-\(p\) Frobenius quotient has deficiency one. Its root multiplicities are \(N-1,1\); the quotient polynomial is, after an affine change,
\[
S_p(X)=X^{N-1}(X-1).
\]
The centroid condition for its top proper Hasse derivative forces
\[
N\equiv1\pmod p.
\tag{2}
\]

**Lemma 1.** Write \(N=1+pA\). For every \(2\le\ell\le N-1\) with \(p\nmid\ell\), the reduced Hasse derivative \(S_p^{[N-\ell]}\) is either zero or a scalar multiple of \(X^{\ell-1}(X-1)\). In particular both quotient roots \(0,1\) are always derivative roots.

*Proof.* Directly,
\[
S_p^{[N-\ell]}(X)
=\binom N\ell X^\ell-\binom{N-1}{\ell-1}X^{\ell-1}.
\tag{3}
\]
If \(\ell\not\equiv1\pmod p\), the two coefficients vanish modulo \(p\): the low base-\(p\) digit of \(N\) is \(1\), while that of \(N-1\) is \(0\). If \(\ell=1+pB\), Lucas gives
\[
\binom N\ell\equiv\binom AB
\equiv\binom{N-1}{\ell-1}\pmod p.
\]
The two coefficients are therefore equal, so (3) is either zero or a scalar multiple of \(X^{\ell-1}(X-1)\). Since \(\ell\ge2\), it vanishes at both \(0\) and \(1\). \(\square\)

Now take a different exact prime-power divisor \(q_s=s^{v_s(n)}\), \(s\ne p\). At a common index \(k=q q_s\le\delta\), the quotient order in characteristic \(p\) is \(\ell=q_s\). This \(\ell\) is at least two and is coprime to \(p\). Lemma 1 says that every original root label, whose residue is either \(0\) or \(1\), belongs to the quotient derivative root set. Thus the inclusion
\[
\mathcal W_{q q_s}\subseteq\mathcal A_{p,q_s}
\]
from the marked-witness descent is automatic: \(\mathcal A_{p,q_s}\) is the full label set. When both prime quotients have deficiency one, their cross-prime intersection condition is consequently automatic as well.

**Consequence.** The first-level cross-prime *root-set intersections* cannot close the simultaneous deficiency-one branch. The exact lift equations, not just which quotient residue classes are allowed, must be retained. This is stronger than merely observing that an intersection might be nonempty: in this branch the intersection is all labels.

## 2. A weighted-Hermite Hall deficit for a heavy cluster

Use the notation of [confluent_hermite_witness_matrix.md](confluent_hermite_witness_matrix.md). For each root \(a_i\) of multiplicity \(m_i\), let
\[
S_i=\{\ell\ge0:Q_\ell(a_i)\ne0\}.
\]
The nonzero-entry support of the confluent Hermite matrix has rows \((i,j)\), \(0\le j<m_i\), and a support edge from \((i,j)\) to column \(k\) precisely when
\[
k=j+\ell,\qquad \ell\in S_i.
\]
Its determinant is nonzero, so at least one perfect matching exists. Fix any such matching \(\sigma\), and write \(\ell_{i,j}=\sigma(i,j)-j\).

Let \(\mathcal B\) be a p-adic cluster at a depth where every cluster has total multiplicity divisible by \(q=p^a\). Let \(\mathcal A\) be the cluster containing a root of maximum multiplicity \(M=n-\delta\), and put
\[
W_{\mathcal A}=\sum_{a_i\in\mathcal A}m_i=n-e.
\]
Because there is at least one other cluster and all cluster masses are positive multiples of \(q\),
\[
e\in q\mathbb Z_{>0},\qquad e\le\delta.
\tag{4}
\]

**Lemma 2 (heavy-cluster Hall deficit).** Every perfect matching \(\sigma\) has at least
\[
\boxed{\max(0,\delta-2e)}
\tag{5}
\]
rows \((i,j)\) with \(a_i\in\mathcal A\) and \(\ell_{i,j}>e\).

*Proof.* The number of rows based at labels in \(\mathcal A\) is \(W_{\mathcal A}=n-e\). If such a row has \(\ell_{i,j}\le e\), then
\[
\sigma(i,j)=j+\ell_{i,j}
\le (m_i-1)+e
\le M+e-1.
\]
All such rows must therefore be matched into the first \(M+e\) columns
\(\{0,\ldots,M+e-1\}\). Injectivity of the matching allows at most \(M+e\) rows from \(\mathcal A\) to use those columns. Hence at least
\[
(n-e)-(M+e)=\delta-2e
\]
rows from \(\mathcal A\) must have \(\ell_{i,j}>e\), if this number is positive. \(\square\)

This is independent of the number of roots and uses the actual shifted support matching, not just witness-load counts.

### Why this does not yet give the required p-adic matching loss

The cluster divisibility facts alone allow
\[
e=q\left\lfloor\frac{\delta}{q}\right\rfloor.
\tag{6}
\]
For this value, \(\delta-2e\le0\) whenever \(\delta\ge q\). Indeed, writing \(\delta=qh+r\) with \(0\le r<q\), one has \(e=qh\) and
\[
\delta-2e=r-qh<0.
\]
Thus Lemma 2 has no positive uniform lower bound from mass divisibility alone. In quotient language, (6) is the branch in which the characteristic-\(p\) quotient has the largest deficiency allowed by \(\delta/q\). Characteristic-\(p\) examples of the form
\[
F_d(X)=X^{N-d}(X^d+1),
\qquad
\binom Nd\equiv1\pmod p,\quad p\nmid d,
\]
show why one cannot simply assume that a quotient of larger deficiency is impossible.

There is a second gap. The cluster-refined Hermite inequality in [confluent_hermite_witness_matrix.md](confluent_hermite_witness_matrix.md) penalizes an edge by
\[
\eta_{i,\ell}(t)=
\max\left(0,(\ell-e_i)t-v_p\binom n\ell\right).
\]
An edge with \(\ell>e\) is not automatically penalized: its binomial valuation may absorb the positive cluster-depth term. Lemma 2 is therefore a combinatorial deficit, not yet a lower bound on the matching statistic \(\Lambda_{p,t}\) sufficient to contradict the determinant/product-formula estimate.

**Redesign forced by this audit.** A successful matching argument must either rule out the maximal quotient-deficiency branch (6), or prove that the matching edges forced by Lemma 2 land in a set of indices for which \(\eta_{i,\ell}(t)>0\) (or have positive carry cost) in aggregate. Count-only Hall inequalities and first-level cluster masses do not provide this.

## 3. A sharper effective degree consequence of the lift bound

Let
\[
n=\prod_{p\mid n}q_p,\qquad q_p=p^{v_p(n)}
\]
be the product of the pairwise coprime exact prime-power factors. By (1), every \(q_p\le\lfloor\delta/2\rfloor\). Hence every \(q_p\) divides
\[
L_\delta=\operatorname{lcm}\left(1,2,\ldots,\left\lfloor\frac{\delta}{2}\right\rfloor\right),
\]
and their product divides \(L_\delta\):
\[
\boxed{n\mid L_\delta,\qquad n\le L_\delta.}\tag{7}
\]

Combine this with the interior-root tensor estimate in [effective_deficiency_bound.md](effective_deficiency_bound.md). If \(t\) is the number of distinct roots in the relative interior of the root hull, \(d=t-1\), and \(D=d^t\), then that note gives
\[
\delta\le B_t:=D-1+t\,d^{t-1}(D-1).
\]
Thus any hypothetical counterexample satisfies the effective bound
\[
\boxed{
n\le
\operatorname{lcm}\left(1,2,\ldots,
\left\lfloor\frac{B_t}{2}\right\rfloor\right).
}
\tag{8}
\]
This improves the prime-power input to the bounded-interior-root finiteness estimate. Since \(B_t\) still grows rapidly with \(t\), (8) does not bound \(n\) when \(t\) is unbounded.

## 4. A maximal-root-count positive-characteristic hostile model

A second residue-only shortcut also fails at the extremal root-count boundary. Let \(p\) be an odd prime and work over \(\mathbb F_p\). Put \(n=p-1\) and
\[
F_p(X)=X^2(1+X^2+\cdots+X^{p-3})
      =\sum_{j=1}^{(p-1)/2}X^{2j}
      =X^2\frac{X^{p-1}-1}{X^2-1}.
\]
Its roots are \(0\) with multiplicity two and every element of \(\mathbb F_p^\times\setminus\{1,-1\}\) with multiplicity one. Hence it has \(p-2=n-1\) distinct roots, the maximum possible for a degree-(p-1) CA polynomial over (mathbb F_p): its ordinary first derivative is nonzero because (p
mid p-1), and a common root with that derivative must be repeated.

For a nonzero root \(x\), write \(h_k=F_p^{[k]}(x)\). The identity
\[
(X^2-1)F_p(X)=X^{p+1}-X^2
\]
and the Hasse product rule give
\[
(x^2-1)h_1=-x,\qquad
(x^2-1)h_2+2xh_1=-1,
\]
and for \(3\le k\le p-2\),
\[
(x^2-1)h_k+2xh_{k-1}+h_{k-2}=0.
\]
Here Lucas's theorem makes \(\binom{p+1}{k}=0\pmod p\) for \(2\le k\le p-1\). Solving this second-order recurrence gives
\[
F_p^{[k]}(x)
=\frac{(-1)^k}{2}\left((x+1)^{-k}+(x-1)^{-k}\right).
\tag{9}
\]
Set \(t=(x-1)/(x+1)\). Then
\[
F_p^{[k]}(x)=0\quad\Longleftrightarrow\quad t^k=-1.
\tag{10}
\]
The Möbius map sends the nonzero roots \(x\) bijectively to
\(\mathbb F_p^\times\setminus\{1,-1\}\). At zero,
\[
F_p^{[k]}(0)=
\begin{cases}
0,& k\text{ odd},\\
1,& k\text{ even}.
\end{cases}
\tag{11}
\]

Write \(p-1=2^s u\), with \(u\) odd. Since \(\mathbb F_p^\times\) is cyclic of order \(2^su\), the equation \(t^k=-1\) has a solution exactly when \(v_2(k)<s\). For odd k, zero already witnesses the derivative. For even k with \(v_2(k)<s\), a solution t has order \(2^{v_2(k)+1}\), so \(t\ne\pm1\) and (10) gives a nonzero root witness. For \(v_2(k)\ge s\), there is no such t, and (11) shows zero does not witness. Thus the missing proper derivative orders are exactly
\[
2^s,\,2\cdot2^s,\ldots,(u-1)2^s.
\]
It follows that
\[
\boxed{F_p\text{ is Hasse--CA over }\mathbb F_p
\iff p-1\text{ is a power of }2.}
\tag{12}
\]

In particular, \(F_{257}\) is a degree-256 nonmonomial Hasse--CA polynomial over \(\mathbb F_{257}\), with 255 distinct roots. This is a sharp hostile model for any proposed characteristic-\(p\) theorem which would force monomiality merely from \(p>n\), or from having \(n-1\) distinct roots. Its repeated-root multiplicity profile is \((2,1,\ldots,1)\), so a residue argument cannot expect the contracted quotient to have only a few distinct root labels.

This is not a characteristic-zero Casas--Alvero counterexample: \(256\) is a prime power, and the characteristic-zero conjecture is already known in that degree. The example is a residue-level model only; no characteristic-zero lift satisfying the full simultaneous witness equations is asserted. Its significance is negative but exact: the quotient Hasse--CA condition and root-count profile alone cannot provide the missing upper bound on \(\delta\) or on the number of roots.

A related concurrent draft in this repository gives the divisor-quotient identity
\[
H_k\!\left(X^d\frac{X^{p-1}-1}{X^d-1}\right)(x)
=\frac{(-1)^k}{d}\sum_{\zeta^d=1}(x-\zeta)^{-k}
\]
for \(d\mid p-1\), and shows by \((p,d)=(13,4)\) that the tempting claim that every such divisor quotient is CA is false. That identity is not used in (9)–(12).

## 5. Exact location of the remaining gap

The repository now proves the following uniform necessary conditions for every exact prime-power factor \(q\parallel n\):
\[
\delta\ge2q,\qquad
n\mid\operatorname{lcm}(1,\ldots,\lfloor\delta/2\rfloor).
\]
The quotient and marked-witness results also retain the residue of every actual witness at every q-divisible derivative index. But in the deficiency-one quotient, cross-prime derivative root sets accept both residue classes, as Lemma 1 proves. The confluent-Hermite determinant yields the matching and the p-adic carry inequality, but the heavy-cluster Hall deficit has no forced positive lower bound in the maximal quotient-deficiency branch, and high-\(\ell\) edges need not receive positive cluster penalty.

The remaining task is therefore still the root-count-independent upper bound on \(\delta\), or a different contradiction from the exact simultaneous lift equations. No proof of \(Y_1=\cdots=Y_\delta=0\) being impossible is claimed here.

No Lean formalization or CI result is claimed. The arguments in §§1–3 are direct Lucas, Hall, and divisibility deductions from the cited repository theorems; they should be formalized only after their dependencies are consolidated.
