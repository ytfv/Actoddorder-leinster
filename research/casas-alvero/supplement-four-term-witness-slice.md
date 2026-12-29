# Supplementary check — four active derivative orders

**Status:** an exact 90-scenario exclusion for one support prefix, plus a modular projective method that excludes the all-distinct scenario for one support. The full 3,060-support scan remains open.

## 1. Setup

For a support
\[
S=(m_1,m_2,m_3,m_4),\qquad 2\le m_1<m_2<m_3<m_4\le19,
\]
write
\[
f(X)=X^{20}+\sum_{j=1}^4 a_{m_j}X^{20-m_j}.
\]
The four active Hasse-derivative conditions have four chosen nonzero witnesses \(\theta_1,\ldots,\theta_4\). The coefficient recursion is
\[
a_{m_k}=-\sum_{i<k}
\binom{20-m_i}{m_k-m_i}a_{m_i}\theta_k^{m_k-m_i},
\qquad a_0=1.
\]
For any witness root \(\theta\), clear denominators in the root equation by setting
\[
F_\theta=\theta^{m_4}+
\sum_{j=1}^4a_{m_j}\theta^{m_4-m_j}.
\]
Each \(F_\theta\) is an integer polynomial homogeneous of degree \(m_4\) in the four witness roots.

The set partitions of four active conditions into exactly three distinct witness roots number six. Canonical representatives are
\[
0012,\;0102,\;0112,\;0120,\;0121,\;0122.
\]
After scaling the first block to 1, each gives three root equations in \(x,y\).

## 2. Exact resultant exclusion: the prefix \(S=(2,3,4,m_4)\)

For each \(m_4=5,\ldots,19\), all six three-witness partitions were tested. For equations \(F_1,F_2,F_3\), compute
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2),\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3).
\]
A common solution requires a common root of these two univariate polynomials. In every one of the 90 cases, their gcd in \(\mathbb Q[x]\) is a nonzero constant.

<badge color="success">90 / 90 excluded</badge>

- Supports checked: 15.
- Three-witness partitions per support: 6.
- Total exact resultant cases: 90.
- Resultant degrees across the cases: 18 through 361.
- Unresolved cases in this slice: 0.

The exact checker is support_scenario_degree20_four_term.py. The regression test is test_support_scenario_degree20_four_term.py.

## 3. Chart-complete finite-field exclusion for \(S=(2,3,4,5)\)

The projective specialization lemma in [Audit 07](attack-07-specialization-audit.md)
explains why all affine charts must be checked and why a prime \(p>20\)
preserves a nonzero coefficient at the first minimum-valuation witness index.

For \(p=23\) and \(S=(2,3,4,5)\), exact F5B Gröbner computations give the
unit ideal in:
- all three projective charts for each of the six partitions into three
  witness blocks (18 charts);
- all four projective charts for the all-distinct four-witness pattern
  (4 charts).

Thus all seven witness patterns for this one support are excluded in
characteristic zero. The reproducible regression is
[test_four_support_projective_chart.py](test_four_support_projective_chart.py).
This is a supplementary cross-check, not a full support-size-four theorem.

## 4. A projective modular criterion for four distinct witnesses

The all-distinct case gives four homogeneous equations
\[
F_1(\theta_1,\theta_2,\theta_3,\theta_4)=\cdots=
F_4(\theta_1,\theta_2,\theta_3,\theta_4)=0
\]
in projective three-space. A modular unit-ideal calculation can rule out a characteristic-zero solution, provided **all four affine charts** are checked.

**Lemma (integral-chart reduction).** Let \(F_1,\ldots,F_r\in\mathbb Z[T_1,\ldots,T_r]\) be homogeneous polynomials of the same degree. Fix a prime \(p\). If, for every \(k\), the ideal obtained by setting \(T_k=1\) is the unit ideal over \(\mathbb F_p\), then the homogeneous system has no nonzero solution over \(\mathbb C\).

*Proof.* If a complex projective solution existed, the system, being defined over \(\mathbb Q\), would have a solution over \(\overline{\mathbb Q}\). Put its coordinates in a number field \(K\). Choose a prime ideal \(\mathfrak p\) of the ring of integers of \(K\) above \(p\), and choose \(k\) for which \(v_{\mathfrak p}(T_k)\) is minimal among the coordinates. Then every ratio \(T_i/T_k\) is \(\mathfrak p\)-integral. Homogeneity lets us normalize \(T_k=1\); reducing the equations gives a common zero of the \(k\)-th chart over the residue field, hence over \(\overline{\mathbb F}_p\). This contradicts the unit-ideal hypothesis. \(\square\)

The minimal-valuation choice is essential: one chart alone is not enough, because the other witness-root ratios need not be integral in that chart.

## 5. First all-distinct test

For \(S=(2,3,4,5)\), the four normalized chart ideals were computed over \(\mathbb F_{1009}\) using exact F5B Gröbner bases. Each chart basis is \(\{1\}\). By the lemma, the all-distinct four-witness system has no characteristic-zero projective solution for this support.

Consequently, all seven witness patterns (six three-root partitions and the all-distinct pattern) are excluded for \(S=(2,3,4,5)\).

## 6. Next tasks

1. Extend the six three-witness resultant tests from the prefix \((2,3,4)\) to all 3,060 four-element supports.
2. Apply the four-chart modular test to the all-distinct system for additional supports, choosing suitable primes when a chart is not a unit ideal.
3. Keep every modular exclusion tied to the integral-chart lemma; a modular computation in one chart, or a finite-field solution, is not a characteristic-zero conclusion.
