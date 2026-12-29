# Audit of the degree-20 support-size-five filter

**Status: first-stage census reproduced; second-stage five-candidate reduction not certified.** This is an audit note, not a claim that the five reported supports are impossible or possible Casas–Alvero supports.

## Reproduction

Running the committed `size5_filter.js` with Node reproduces:

- total five-element supports in `{2,...,19}`: 8,568;
- survivors of the first prime-by-prime filter: 54;
- outputs of the additional second-stage routine: five supports.

The first-stage routine is a necessary-filter computation based on the p-adic coefficient-vanishing argument and the two-index finite-field compatibility test. Its mathematical applicability still depends on the valuation-normalized reduction stated in `RESEARCH.md` and the exact correctness of the pair gcd implementation; it is not a proof of degree 20.

## Obstruction in the second stage

For a centered degree-20 polynomial
[
f(X)=X^{20}+sum_{min S}a_mX^{20-m},
]
the witness recurrence at the index (m) is
[
a_m=-inom{20}{m}r_m^m
-sum_{substack{jin S\j<m}}
inom{20-j}{m-j}a_jr_m^{m-j}.
]
There is a separate common-root witness (r_m) for each (min S). The valuation-normalization argument guarantees that all roots are integral and that at least one root is a unit. It does **not** by itself show that every (r_m) is a unit, that all (r_m) have the same residue, or that they can all be normalized to (1) simultaneously.

The second-stage loop in `size5_filter.js`, for each (m<19), computes
[
b_m=-inom{20}{m}/19
-sum_{substack{jin S\j<m}}inom{20-j}{m-j}b_j
pmod {19}.
]
This is the specialization one obtains from the recurrence after imposing (a_j=19b_j) and (r_m=1) for the indices being processed. The script does not carry witness variables (r_m), nor does the current written argument prove those simultaneous conditions. Requiring (19in S) does not fill this gap: it says that the coefficient of (X) is nonzero, not that its associated derivative witness is the unit root selected by valuation normalization. The final test (sum j b_j=1pmod {19}) also needs an explicit derivation from the original witness equations.

Therefore the five outputs of the second stage are **not currently established as a necessary restriction**. They must not be used to claim that only five degree-20 supports remain.

## Required repair

1. Start from the full recurrence with independent variables (r_m), and state precisely which valuations and residues are forced by the chosen normalization.
2. Derive every division by (19) from an integral congruence at the required precision; do not divide a congruence known only modulo (19).
3. Derive the final linear condition directly from a specified polynomial or derivative witness equation.
4. If the conditions require a special witness-residue pattern, split into all possible patterns and prove that the discarded patterns are impossible or are covered elsewhere.
5. Re-run the exact enumeration only after the algebraic necessity proof is complete; independently check the resulting finite list.

Until these steps are supplied, retain the reproducible first-stage count of 54 as a computational checkpoint, mark the second-stage count of five as exploratory only, and continue attacking the full five-support witness system without assuming a common witness residue.


## Additional audit: the Taylor checker is also restricted

The script `size5_taylor.py` is not an exhaustive verification of the five supports.

After reduction modulo 19, the prime-plus-one coefficient obstruction leaves
\[
\bar f(X)=X^{20}+\bar a_{19}X.
\]
The unit-root normalization forces \(\bar a_{19}=-1\), so
\[
\bar f(X)=X^{20}-X=X(X-1)^{19},\qquad
\overline{f^{[1]}}(X)=X^{19}-1=(X-1)^{19}.
\]
Consequently the common-root witness for derivative order 1 (the index \(m=19\)) must reduce to \(1\), not \(0\). In the one-variable gcd loop, however, `S=U+(19,)` and `range(1,16)` leave the fifth mask bit unset, so that loop assigns witness (0) to (m=19). It therefore checks a pattern that cannot be the normalized reduction of a CA polynomial.

There is a second limitation: the gcd loop uses one common indeterminate for every selected nonzero witness. The reduction only says that these witnesses have residue (1); their higher-order (19)-adic lifts need not coincide. The multivariate Taylor section covers only the first three of the five supports and a small selection of witness-label patterns. Neither computation currently excludes the full five-support case.

The Python file has been relabelled accordingly: its successful output is a restricted one-parameter computation, not an exhaustive CA certificate. A valid continuation must keep (r_{19}\equiv1\pmod{19}), allow independent lifts for all unit-residue witnesses, and handle all five support candidates and all 16 patterns for the other four witnesses.
