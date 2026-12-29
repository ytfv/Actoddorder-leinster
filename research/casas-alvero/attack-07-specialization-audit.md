# Audit 07 — closing the characteristic-zero bridge for four-support descent

**Status:** the original fixed-witness-chart argument was incomplete. It is superseded by the all-roots minimum-valuation argument below, which gives a valid characteristic-zero-to-positive-characteristic descent for every support and every witness pattern. The exact finite-field elimination is recorded in [Attack 07](attack-07-four-support-exclusion.md).

## 1. The earlier gap

The original argument normalized one of the active derivative witnesses to 1. Its valuation need not be minimal among all roots of the polynomial, so this normalization does not automatically make every root integral. Without integrality of the full root set, Vieta's formulas do not justify the claimed coefficient reduction. In addition, a fixed affine witness chart can omit cases where a different witness has minimum valuation.

The old JavaScript sieve [sparse_four_support.js](sparse_four_support.js) remains an exploratory calculation; its fixed-chart Lucas-pruning argument is not used in the proof below.

## 2. Corrected descent lemma

Fix a centred monic degree-20 polynomial
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}
\]
with finite support \(S\subseteq\{2,\ldots,19\}\), and suppose each active derivative \(H_{20-m}f\) has a common root with \(f\).

A complex solution of this finite polynomial system with \(a_m\ne0\) and nonzero witnesses yields an algebraic solution: adjoin inverse variables for each nonzero coordinate, use faithful flatness of \(\mathbb Q\subset\mathbb C\) to see the defining ideal over \(\mathbb Q\) is proper, and apply Zariski's lemma to obtain a closed point with number-field residue. Pass to a finite splitting field \(K\) for \(f\).

For any rational prime \(p\), choose a place \(v\mid p\) of \(K\). Among **all nonzero roots** of \(f\), choose \(\rho\) minimizing \(v\). Normalize by
\[
g(X)=\rho^{-20}f(\rho X).
\]
All roots of \(g\), including the normalized derivative witnesses, are in the valuation ring. Vieta therefore makes every coefficient integral. The triangular Hasse recurrence then gives
\[
b_m=\binom{20}{m}c_m,\qquad c_m\text{ integral},
\]
using
\[
\binom{20-m_i}{m-m_i}\binom{20}{m_i}
=\binom{20}{m}\binom{m}{m_i}.
\]

The reduction \(\bar g\) is monic and retains both roots \(0\) and \(1\): the first comes from the centred form, and the second from \(g(1)=0\) by the choice of \(\rho\). Since these roots are distinct, the reduction is not a pure power \((X-c)^{20}\); it is a nontrivial Casas–Alvero polynomial. At inactive orders the origin is a common root; at an active order, either its coefficient has reduced to zero (so the origin is a common root), or the reduction of its integral witness is a common root. Thus its residual support is a nonempty subset of
\[
\{m\in S:p\nmid\binom{20}{m}\}.
\]

This argument does **not** require the minimum-valuation root to be an active witness. That is precisely what repairs the earlier gap. It also does not require the active witnesses to be distinct.

## 3. Why the finite-field calculation covers every witness chart

The descent lemma first reduces the characteristic-zero problem to a nontrivial finite-characteristic Casas–Alvero polynomial with some residual support \(T\). The sieve enumerates every nonempty possible \(T\), not a preselected normalized witness chart.

For a residual support of size one or two, the exact singleton and pair obstructions cover every possible nonzero witness. For each final support, the \(p=13\) reduction has three eligible indices. All proper nonempty subsets are excluded by the singleton/pair tests. In the full triple case, the witness for the smallest surviving index must be nonzero, so it may be normalized to 1. The two remaining witnesses are unrestricted variables \(x,y\); they may collide with 1 or with each other. The resultant gcd certificates exclude all affine pairs \((x,y)\), not merely distinct-root charts.

The independent Gröbner-basis checks return the unit ideal for all four final systems over \(\mathbb F_{13}\). The new exact test suite records both elimination methods.

## 4. Final audit result

The repaired descent argument and the complete support sieve are implemented in:
- [degree20_four_support_descent.py](degree20_four_support_descent.py)
- [test_degree20_four_support_descent.py](test_degree20_four_support_descent.py)

The older [support_scenario_degree20_four_term.py](support_scenario_degree20_four_term.py) and [sparse_four_support.js](sparse_four_support.js) are supplementary exploratory checks, not proof dependencies.

The four-support exclusion uses neither the unverified \(M\leq6\) preprint nor Massri's type-2 result. The separate support-size-three result still has its explicitly recorded Massri dependency.
