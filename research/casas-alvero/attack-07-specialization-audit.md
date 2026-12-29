# Audit 07 — the characteristic-zero bridge for the four-support certificate

**Status:** the fixed-prime sieve in the original four-support attack is still not a characteristic-zero proof. A corrected projective specialization lemma is now available, and it gives an unconditional exact exclusion for the single support \(S=(2,3,4,5)\); the other 3,059 support quadruples remain unresolved by this attack.

## 1. The required specialization argument

Suppose a hypothetical characteristic-zero counterexample has support
\(S=\{a,b,c,d\}\) and three distinct nonzero witnesses
\(\theta_a,\theta_b,\theta_c,\theta_d\) for its four active derivative
orders (with one repeated witness in the three-witness scenario).

For a rational prime \(p\), choose a prime valuation on a number field
containing the algebraic witness data. Choose a witness of minimum
valuation among the distinct active witnesses and scale it to 1. All
other witness ratios are then \(p\)-integral. The triangular Hasse
recurrence makes the normalized coefficients \(p\)-integral as well.

Inductively, the coefficient at support index \(m\) has the form
\[
a_m=\binom{20}{m}b_m
\]
with \(b_m\) integral at the chosen valuation. This follows from
\[
\binom{20-i}{m-i}\binom{20}{i}
=\binom{20}{m}\binom{m}{i}.
\]
Consequently, if \(p\mid\binom{20}{m}\), that coefficient vanishes in
the reduction.

**The coefficient statement is a congruence, not an exact equality.**
Let \(r\) be the *least active index* whose assigned witness has minimum
valuation. After scaling that witness to 1, every earlier witness has
strictly positive valuation. The recurrence then gives
\[
\nu(a_{m_i})>0\quad(i<r),\qquad
a_{m_r}\equiv-\binom{20}{m_r}\pmod{\mathfrak p}.
\]
The exact characteristic-zero coefficient generally contains the earlier
terms and need not equal \(-\binom{20}{m_r}\). Choosing \(p>20\) makes
\(\binom{20}{m_r}\) a unit, since every prime divisor of this binomial
coefficient is at most 20. Thus the reduced polynomial is nontrivial.
All normalized witnesses and all coefficients are integral by the
triangular recurrence.

## 2. The current gap in the finite-field script

The current [sparse_four_support.js](sparse_four_support.js) hard-codes
Lucas-pruning conditions including \(19\in S\), then tests a normalized
finite-field system in a fixed witness chart. The reduction argument
above does not justify those conditions for every possible minimal-
valuation witness.

In particular, if the normalized witness index is not 19, reduction
modulo 19 may kill every nonleading coefficient. The reduced polynomial
is then \(X^{20}\), which is a trivial Casas–Alvero polynomial and gives
no contradiction. A fixed affine chart can also miss a reduction whose
normalized witness lies in a different chart.

This does **not** invalidate the finite-field computations themselves.
It means the implication from a hypothetical characteristic-zero
solution to one of the checked finite-field systems has not yet been
proved in full generality.

## 3. Chart-complete verification for one support

For \(S=(2,3,4,5)\), use the good prime \(p=23\). The six partitions
of the four active conditions into three witness blocks are checked in all
three normalized charts, and the all-distinct pattern is checked in all
four charts. Every one of the resulting 22 exact F5B Gröbner bases over
\(\mathbb F_{23}\) is \(\{1\}\). The test is
[test_four_support_projective_chart.py](test_four_support_projective_chart.py).

The chart-complete bridge in Section 1 therefore excludes every witness
pattern for this one support in characteristic zero. It does not repair
the original fixed-chart \(p=2,5,17,19\) pruning sieve for the other
supports.

## 4. What is needed before claiming the four-support theorem

1. Enumerate the possible normalized witness index \(r\in S\).
2. For each prime \(p\), use the Lucas reduction only when
   \(p\nmid\binom{20}{r}\).
3. Enumerate every possible reduced support
   \(T\subseteq S\cap\{m:p\nmid\binom{20}{m}\}\) containing \(r\).
4. Check the reduced CA system for every possible witness chart, including
   cases where some other witness reduces to 0 or where witnesses collide.
5. Alternatively, replace the finite-field argument by exact
   characteristic-zero elimination for all four-support patterns.

Until this complete chart audit is done, Attack 07 is an exploratory
finite-field certificate, **not** a proof that four-support degree-20
counterexamples are impossible. Do not use it to claim that every degree-20 counterexample
has at least five nonleading terms.
