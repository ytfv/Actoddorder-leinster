# Attack 06 — exact support-scenario elimination for smallest support index 3

**Status:** exact finite exclusion of all 120 four-term support triples
\(S=\{3,m_2,m_3\}\), with \(4\leq m_2<m_3\leq19\), in the
three-distinct-nonzero-witness scenario. This is a finite computer-assisted
result, not a proof of the degree-20 case.

## 1. Why three distinct nonzero witnesses are forced

After translating a root to 0, a degree-20 polynomial with exactly four
nonzero terms has centred form
\[
f(X)=X^{20}+a_{m_1}X^{20-m_1}
+a_{m_2}X^{20-m_2}+a_{m_3}X^{20-m_3},
\qquad 2\leq m_1<m_2<m_3\leq19.
\]
For every derivative order other than
\(20-m_1,20-m_2,20-m_3\), the Hasse derivative at 0 vanishes because the
corresponding coefficient is zero. The three active orders cannot be
witnessed by 0 because their coefficients are nonzero.

If two active orders shared the same nonzero witness, then 0 together with
that witness and at most one other nonzero witness would form a recycling
set of size at most three. Marashdeh excludes recycling sets of size at most
two in characteristic zero, and Massri's degree-20 theorem excludes size
three. Hence the three active orders must have three distinct nonzero
witnesses.

This is the exact scenario tested below. It is not an assumption that the
three witnesses are arbitrary roots; it follows from the support pattern
and the known type-2 exclusion.

## 2. Triangular elimination

Fix \(S=(m_1,m_2,m_3)\), set \(m_0=0\), \(a_{m_0}=1\), and assign
the three active derivative orders to distinct nonzero roots
\((\theta_1,\theta_2,\theta_3)\). The Hasse-derivative equations give
the triangular recurrence
\[
a_{m_k}=
-\sum_{i<k}\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_k^{m_k-m_i},
\qquad k=1,2,3.
\]
The scaling symmetry lets us set \(\theta_1=1\), and write
\(\theta_2=x,\theta_3=y\). The three root conditions
\(f(1)=f(x)=f(y)=0\), after multiplying by the nonzero
\(\theta_\ell^{m_3}\), become exact polynomials
\[
F_1(x,y)=F_2(x,y)=F_3(x,y)=0
\]
in \(\mathbb Z[x,y]\).

A common solution would force
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2)=0,
\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3)=0.
\]
Thus \(\gcd_{\mathbb Q[x]}(R_{12},R_{13})=1\) is an exact
certificate that this support/scenario has no solution over \(\mathbb C\).

## 3. Complete scan for \(m_1=3\)

The script [support_scenario_degree20_m1_3.py](support_scenario_degree20_m1_3.py)
checks every pair
\[
4\leq m_2<m_3\leq19.
\]
There are exactly \(\binom{16}{2}=120\) such support triples. For every
one of them:

- both resultants are nonzero;
- their gcd over \(\mathbb Q[x]\) has degree zero.

The exact resultant-degree ranges are
\[
25\leq\deg R_{12}\leq361,
\qquad
24\leq\deg R_{13}\leq360.
\]
All calculations use exact integer/rational polynomial arithmetic; no
floating-point or numerical root search is used. The full 120-case scan is
part of the regression test suite.

The earlier [Attack 04B](attack-04-support-scenario-degree20.md) checks
the 136 triples with \(m_1=2\). Together, these two exact scans exclude
256 of the 816 possible three-index support sets, always in the
three-distinct-nonzero-witness scenario.

## 4. Exact scope

This excludes degree-20 CA polynomials with exactly four nonzero terms
whose support-index triple has smallest index 3. The three-distinct-witness
scenario is forced by the recycling-set lower bound described above.
Together with Attack 04B, this removes the support triples with smallest
index 2 or 3.

It does not cover:
- support triples with \(m_1\geq4\);
- centred polynomials with at least five nonzero terms;
- any case not represented by exactly three active derivative conditions.

The multiplicity-six bound from the December 2026 Hexagon preprint is not
used here. That preprint labels its text primarily AI-generated and says
no part has been checked and understood by a human; its global \(M\leq6\)
claim remains unverified.

## 5. Reproduction

From the repository root:

~~~sh
python research/casas-alvero/support_scenario_degree20_m1_3.py
python -m unittest discover -s research/casas-alvero -p 'test_support_scenario_degree20_m1_3.py' -v
~~~

The script fails if any resultant vanishes identically, if any gcd is
nonconstant, or if the complete 120-support count is not obtained.
