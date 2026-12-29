# Audit 07 — the characteristic-zero bridge for four-support certificates

**Status:** the original fixed-prime sieve is not a characteristic-zero proof. A corrected projective specialization lemma now gives an exact exclusion for the single support \(S=(2,3,4,5)\). The other 3,059 four-element supports remain unresolved by this attack.

## 1. Witness patterns and the recycled-root input

Translate a hypothetical degree-20 counterexample so that \(0\) is a root, and write its centred support as
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},
\qquad S=\{m_1<m_2<m_3<m_4\}\subseteq\{2,\ldots,19\}.
\]
The four nonzero coefficients correspond to four active Hasse-derivative orders. At \(0\), all inactive orders already vanish. The characteristic-zero descent-set bound gives at least three recycled roots, and Massri excludes type \(2\) in degree \(20\); hence a degree-20 counterexample would require at least four recycled roots. In particular, the four active conditions must be assigned to either three or four distinct nonzero witnesses. The three-block assignments are the six partitions
\[
0012,\;0120,\;0102,\;0112,\;0121,\;0122,
\]
and the remaining case is the all-distinct four-block assignment.

References: [Marashdeh, *A descent-set obstruction*](https://arxiv.org/abs/2608.14726); [Massri, *The Casas-Alvero conjecture for three recycled roots in degree 20*](https://arxiv.org/abs/1806.09561).

## 2. Correct projective specialization lemma

Fix one support \(S\) and one assignment pattern with \(q=3\) or \(q=4\) distinct witnesses. Denote the witnesses by \(\theta_1,\ldots,\theta_q\), and let \(\beta(k)\) indicate which witness is assigned to active order \(m_k\). The triangular Hasse recurrence is
\[
a_{m_k}=-\sum_{i=0}^{k-1}
\binom{20-m_i}{m_k-m_i}a_{m_i}
\theta_{\beta(k)}^{m_k-m_i},
\qquad m_0=0,\quad a_{m_0}=1.
\]
For each witness \(\theta_j\), the root equation is equivalent, before reduction, to the homogeneous polynomial equation
\[
F_j:=\theta_j^{m_4}+
\sum_{k=1}^4a_{m_k}\theta_j^{m_4-m_k}=0.
\]
Each \(F_j\) has integer coefficients and is homogeneous of degree \(m_4\) in the \(q\) witness coordinates.

**Lemma.** Let \(p>20\) be prime. If, for this support and assignment pattern, every affine chart ideal obtained by setting one of \(\theta_1,\ldots,\theta_q\) equal to \(1\) is the unit ideal over \(\mathbb F_p\), then this assignment pattern has no characteristic-zero solution.

**Proof.** If a complex solution existed, include inverse variables for the nonzero support coefficients and distinct nonzero witnesses. The resulting polynomial system is defined over \(\mathbb Q\) and nonempty over \(\mathbb C\), so it has a point over \(\overline{\mathbb Q}\). Put its coordinates in a number field \(L\), choose a prime ideal \(\mathfrak p\) above \(p\), and let \(\nu\) be the corresponding valuation.

Choose the least active index \(r\) whose assigned witness has minimum valuation among the distinct witnesses. Scale every witness by the inverse of that witness, so that
\[
\theta_{\beta(r)}=1.
\]
All normalized witnesses are \(\mathfrak p\)-integral, and the witnesses assigned to every earlier index \(i<r\) have strictly positive valuation.

The recurrence now shows inductively that every normalized coefficient is integral. For \(i<r\), each term defining \(a_{m_i}\) contains a positive power of the witness assigned at index \(i\), so
\[
\nu(a_{m_i})>0\qquad(i<r).
\]
At the first minimum-valuation index \(r\), the recurrence gives
\[
a_{m_r}\equiv-\binom{20}{m_r}\pmod{\mathfrak p}.
\]
This is a **congruence**, not an exact equality in characteristic zero: earlier terms in the recurrence need only vanish after reduction. Every prime divisor of \(\binom{20}{m_r}\) is at most \(20\), so \(p>20\) makes this residue nonzero. The reduced coefficient vector is therefore nontrivial.

The normalized witnesses give a point in one of the \(q\) affine charts. The integral homogeneous equations \(F_j=0\) reduce to a common zero in that chart over the residue-field algebraic closure. This contradicts the unit-ideal hypothesis. All charts are required because the minimum-valuation witness can be any of the \(q\) distinct witnesses. \(\square\)

The recurrence also implies the exact divisibility \(a_m=\binom{20}{m}b_m\), with \(b_m\) an integer polynomial in the normalized witnesses, by
\[
\binom{20-m_i}{m_k-m_i}\binom{20}{m_i}
=\binom{20}{m_k}\binom{m_k}{m_i}.
\]
This guarantees integrality; the first-minimum-index argument above is what guarantees that at least one coefficient survives reduction.

## 3. Exact chart-complete check for \(S=(2,3,4,5)\)

For \(p=23\), all six three-witness partitions were checked in all three projective charts, and the all-distinct assignment was checked in all four charts. All \(6\cdot3+4=22\) exact F5B Gröbner bases over \(\mathbb F_{23}\) are \(\{1\}\). The reproducible regression is [test_four_support_projective_chart.py](test_four_support_projective_chart.py).

By the lemma, all seven witness patterns for this one support are excluded in characteristic zero.

## 4. Why the original fixed-prime sieve remains exploratory

The original [sparse_four_support.js](sparse_four_support.js) uses Lucas pruning at \(p=2,5,17,19\) and fixed normalized charts. Those calculations do not check every possible minimum-valuation witness chart, and some of those primes divide \(\binom{20}{m}\) for possible first-minimum indices. Thus the old eight-support to four-support sieve is not a valid characteristic-zero deduction as currently written. Its finite-field arithmetic remains reproducible, but no general four-support exclusion follows from it.

## 5. Remaining work

For each of the 3,060 supports, test all six three-witness assignments in all three charts and the all-distinct assignment in all four charts. A prime \(p>20\) for which all chart ideals are unit gives a characteristic-zero exclusion by the lemma. A non-unit chart at one prime is inconclusive: try another prime or use exact characteristic-zero elimination.

Until this full chart audit is complete, no general degree-20 four-support exclusion is claimed.
