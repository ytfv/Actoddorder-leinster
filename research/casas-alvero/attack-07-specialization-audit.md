# Audit 07 — the characteristic-zero bridge for the four-support certificate

**Status:** unresolved logical gap. The finite-field calculations in
[Attack 07](attack-07-four-support-exclusion.md) are reproducible, but they
do not yet establish the claimed characteristic-zero exclusion.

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

**But the normalized witness index matters.** If the witness scaled to 1
has support index \(r\), then
\[
a_r=-\binom{20}{r}.
\]
The reduction is guaranteed to remain nontrivial only when
\(p\nmid\binom{20}{r}\). The index \(r\) can be any active support index;
it is not automatically the largest support index or 19.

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

## 3. A useful auxiliary verification

For the four residual triples tested modulo 13,
\[
(3,4,19),\ (3,16,19),\ (4,17,19),\ (16,17,19),
\]
an independent exact Gröbner calculation over \(\mathbb F_{13}\) gives
the unit ideal in each of the three possible normalized-witness charts.
This checks the final triple systems more thoroughly than the single
chart used in the JavaScript certificate.

It does not repair the earlier \(p=2,5,17,19\) pruning bridge.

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

Until one of these is done, Attack 07 is an exploratory finite-field
certificate, **not** a proof that four-support degree-20 counterexamples
are impossible. Do not use it to claim that every degree-20 counterexample
has at least five nonleading terms.
