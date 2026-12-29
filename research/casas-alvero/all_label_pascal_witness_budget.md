# Full witness-set unions and overlap-sensitive Pascal budgets

**Purpose.** This note is a supplement to the shared-branch result unbounded_root_count_quotient_and_load_bounds.md, which proves the all-label chosen-assignment inequality
\[
m_i+m_j+|K_i|+|K_j|\le n.
\tag{A}
\]
It records two further consequences that depend on the full sets of possible witnesses, rather than one arbitrarily chosen witness per derivative: an allocation-free pair bound and an overlap-sensitive aggregate. It also gives a growing-root-count hostile set-system showing why these consequences alone do not close the conjecture.

No full proof or counterexample is claimed.

## 1. Allocation-free full-witness union bound

Let \(f\) be a hypothetical nontrivial monic characteristic-zero CA polynomial of degree \(n\), with distinct root labels \(a_1,\ldots,a_r\), multiplicities \(m_i\), maximum multiplicity \(M\), and deficiency \(\delta=n-M\).

For each root label define its full high-derivative witness set
\[
W_i=\{k\in\{1,\ldots,\delta\}:f^{(n-k)}(a_i)=0\}.
\]
The boundary-witness lemma in pairwise_pascal_witness_obstruction.md shows that \(W_i=\varnothing\) for every boundary label: \(n-k\ge M\), and no boundary root can be common to \(f\) and a derivative of order at least its multiplicity.

For every \(k\in\{1,\ldots,\delta\}\), at least one interior label witnesses \(f^{(n-k)}\). Fix any two distinct labels \(i,j\). Choose an assignment of high-derivative witnesses as follows:
- if \(k\in W_i\cup W_j\), assign \(k\) to one of \(i,j\) that witnesses it (choose either when both do);
- otherwise assign \(k\) to any interior witness, which exists by the boundary-witness lemma.

This is a permissible complete assignment, and its chosen sets satisfy
\[
K_i\cup K_j=W_i\cup W_j,\qquad K_i\cap K_j=\varnothing.
\]
Applying (A) to this assignment proves:

**Theorem 1 (full-witness union bound).** For every pair of distinct root labels, including boundary labels,
\[
\boxed{m_i+m_j+|W_i\cup W_j|\le n.}
\tag{1}
\]

Equivalently, if \(Z_i=\{1,\ldots,\delta\}\setminus W_i\), then
\[
\boxed{|Z_i\cap Z_j|\ge \max(0,m_i+m_j-M).}
\tag{2}
\]
Thus whenever two root multiplicities sum to more than \(M\), at least \(m_i+m_j-M\) of the high derivative orders have no common-root witness at either selected label; those orders must be witnessed at other interior labels. The conclusion is independent of how a single witness is selected for each derivative.

## 2. Overlap-sensitive aggregate over all interior labels

Let \(I\) be the set of interior root labels, \(t=|I|\), and \(B=\sum_{a_i\notin I}m_i\) the total boundary multiplicity. For each high-derivative index \(k\), let
\[
d_k=|\{i\in I:k\in W_i\}|.
\]
The boundary-witness lemma gives \(d_k\ge1\).

Sum (1) over all \(\binom t2\) pairs of distinct interior labels. The multiplicity contribution is \((t-1)\sum_{i\in I}m_i=(t-1)(n-B)\). For a fixed \(k\), exactly \(\binom t2-\binom{t-d_k}{2}\) pairs contain at least one of its \(d_k\) witness labels. Therefore
\[
(t-1)(n-B)+
\sum_{k=1}^{\delta}
\left[\binom t2-\binom{t-d_k}{2}\right]
\le \binom t2 n.
\tag{3}
\]
For \(1\le d\le t\), write
\[
\Psi_t(d)=\binom t2-\binom{t-d}{2}-(t-1)
=\frac{(d-1)(2t-d-2)}2.
\]
The minimum contribution for a single-witness derivative is \(\Psi_t(1)=0\); multiple witnesses give a strictly positive excess. Since \(\sum_i m_i=n-B\) over the interior labels and \(\delta=n-M\), rearranging (3) yields:

**Theorem 2 (overlap-sensitive boundary-mass bound).**
\[
\boxed{M+B\ge \frac{4-t}{2}n+
\frac{1}{t-1}\sum_{k=1}^{\delta}\Psi_t(d_k).}
\tag{4}
\]
If \(E\) of the high derivative orders have at least two distinct interior common-root labels, then \(\Psi_t(d_k)\ge t-2\) for each of those orders, so
\[
\boxed{M+B\ge \frac{4-t}{2}n+\frac{t-2}{t-1}E.}
\tag{5}
\]
For \(t=3\), this refines \(M+B\ge n/2\) to \(M+B\ge n/2+E/2\). It does not prove that \(E\) is positive; (4) and (5) are conditional restrictions recording exactly how repeated common roots of one derivative increase the necessary boundary multiplicity.

## 3. Hostile growing-root set-system

The full-set bounds (1)–(5) still do not bound \(t\), even when combined with a root configuration having a double centroid.

For each \(t\ge4\), let \(\omega^3=1\), \(\omega\ne1\), and let \(\zeta^{t-1}=1\) be primitive. Take the three boundary labels
\[
1,\quad\omega,\quad\omega^2
\]
and the \(t\) interior labels
\[
0,\quad\epsilon,\quad\epsilon\zeta,\ldots,\epsilon\zeta^{t-2},
\]
where \(0<\epsilon<1/2\). The small regular \((t-1)\)-gon lies strictly inside the outer equilateral triangle. Give the centroid label \(0\) multiplicity \(2\) and every other label multiplicity \(1\). The degree and deficiency are
\[
n=t+4,\qquad M=2,\qquad\delta=t+2.
\]
The root centroid is \(0\), since both the outer triangle and the small regular polygon have sum zero. In particular the center is a double root, so it also witnesses the ordinary first derivative.

Now define an abstract partition of the high-derivative index set:
\[
K_0=\{1,2\},\qquad K_{\epsilon}=\{3,4\},
\]
and give each of the remaining \(t-2\) interior labels one of the indices \(5,\ldots,t+2\). Set \(W_i=K_i\) for this set-system model, and \(W_i=\varnothing\) at the three boundary labels. Then every \(d_k=1\), so the overlap excess in (4) vanishes. Moreover, the loads \(m_i+|K_i|\) are \(4\) at the center, \(3\) at \(\epsilon\), \(2\) at the other interior labels, and \(1\) at boundary labels. The largest pair sum is \(7\le t+4=n\), so all the full-witness pair inequalities (1), all selected-assignment inequalities (A), and the overlap aggregate (4) hold for arbitrarily large \(t\).

This is not a Casas–Alvero polynomial, and these abstract sets are not asserted to be its actual derivative witness sets. The model only shows that root geometry, multiplicity data, complete coverage of derivative indices, and every consequence obtainable solely by summing the pairwise witness budgets still permit unbounded \(t\). The missing input must use the actual polynomial equations linking derivative rows at three or more witness locations.

## 4. Formalisation status and exact obstacle

AllLabelWitnessBudget.lean formalizes a generic finite-sum consequence of pairwise load inequalities, with no sorry or added axioms. It does not formalize the complex-analytic boundary-witness lemma, the Pascal-minor argument, Theorem 1, or Theorem 2. GitHub Actions workflow Casas-Alvero formalization suite was triggered for the Lean file; the latest run recorded in this branch is queued, so compilation is not claimed.

The shared branch's multipoint_high_derivative_rank_counterexample.md gives an exact polynomial where selected root-value and high-derivative interpolation rows remain dependent at three interior nodes. Thus a proof cannot rely only on counting additional rows or on the pairwise budget system. The unresolved task is to exploit the complete consecutive family of higher derivatives across three or more moving interior witnesses, or to obtain an unconditional cross-prime lift obstruction. This supplement supplies necessary conditions but does not yet provide either.
