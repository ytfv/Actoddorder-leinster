# Supplementary check — four active derivative orders

**Status:** an exact 90-scenario characteristic-zero exclusion for one support prefix, plus a chart-complete finite-field exclusion of all seven witness patterns for \(S=(2,3,4,5)\). The full 3,060-support scan remains open.

## 1. Setup

For a support
\[
S=(m_1,m_2,m_3,m_4),\qquad 2\le m_1<m_2<m_3<m_4\le19,
\]
write
\[
f(X)=X^{20}+\sum_{j=1}^4a_{m_j}X^{20-m_j}.
\]
The four active Hasse-derivative conditions have four assigned nonzero witnesses. The coefficient recursion is
\[
a_{m_k}=-\sum_{i<k}
\binom{20-m_i}{m_k-m_i}a_{m_i}\theta_k^{m_k-m_i},
\qquad a_0=1.
\]
For any witness root \(\theta\), its root equation can be cleared to
\[
F_\theta=\theta^{m_4}+
\sum_{j=1}^4a_{m_j}\theta^{m_4-m_j}=0.
\]
Each \(F_\theta\) is an integer polynomial homogeneous of degree \(m_4\) in the witness roots.

## 2. Exact resultant exclusion: the prefix \(S=(2,3,4,m_4)\)

For each \(m_4=5,\ldots,19\), all six partitions of the four active conditions into three distinct witness blocks were tested. For equations \(F_1,F_2,F_3\), compute
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2),\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3).
\]
A common solution requires a common root of these two univariate polynomials. In all 90 cases, their gcd in \(\mathbb Q[x]\) is a nonzero constant.

- Supports checked: 15.
- Three-witness partitions per support: 6.
- Total exact resultant cases: 90.
- Resultant degrees across the cases: 18 through 361.
- Unresolved cases in this slice: 0.

The exact checker is [support_scenario_degree20_four_term.py](support_scenario_degree20_four_term.py). The regression is [test_support_scenario_degree20_four_term.py](test_support_scenario_degree20_four_term.py). This is a direct characteristic-zero exclusion for the tested three-witness slice; it does not check the all-distinct pattern for every support in the prefix.

## 3. Chart-complete finite-field exclusion for \(S=(2,3,4,5)\)

The corrected valuation specialization lemma is recorded in [Audit 07](attack-07-specialization-audit.md). It requires all projective charts and a prime \(p>20\).

For \(p=23\) and \(S=(2,3,4,5)\), exact F5B Gröbner computations give the unit ideal in:
- all three projective charts for each of the six partitions into three witness blocks (18 charts);
- all four projective charts for the all-distinct four-witness assignment (4 charts).

Thus all seven witness patterns for this one support are excluded in characteristic zero. The reproducible regression is [test_four_support_projective_chart.py](test_four_support_projective_chart.py). This is not a full support-size-four theorem.

## 4. Next target

The support-size-four family has \(\binom{18}{4}=3,060\) supports. Extend the chart-complete computation to every support and every witness pattern. A non-unit chart over a selected prime is inconclusive, not a counterexample; try another prime or use characteristic-zero elimination.
