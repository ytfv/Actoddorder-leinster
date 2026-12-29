# Audit correction: degree-20 five-support residue sieve

**Date:** 2026-12-29  
**Status:** Exact first-order correction, independently derived and reproduced. This does not exclude any of the 32 remaining support patterns and is not a degree-20 solution.

## The issue

The current size-five script enumerates supports of the form S=U∪{19}, with |U|=4, and retains U only when G(U)=0, where G(U) is computed by assuming every witness y_m for m∈U reduces to 1 modulo 19.

That is only the case in which all four lower-index witnesses have residue 1. The reduction does not force this: each witness can reduce to 0 or 1. The necessary condition must be imposed on the nonempty active subset
A={m∈U : y_m≡1 mod 19}, not automatically on all of U.

## Derivation of the corrected condition

Use the normalized binomial basis
\[
f(x)=\sum_{m=0}^{20}\binom{20}{m}b_mx^{20-m},
\quad b_0=1,\ b_1=b_{20}=0.
\]
The support is S=U∪{19}. Choose a prime-19 valuation normalization making all roots integral and at least one root a unit. Since 19 divides \binom{20}{m} for 2≤m≤18, the reduction of f is
\[
\bar f(x)=x^{20}+20\bar b_{19}x.
\]
The unit-root condition forces b_19 to be a unit. The root y_19 shared by f and f' is also a unit: after dividing f'(y_19)=0 by 20, the equation is
\[
\sum_{m=0}^{19}\binom{19}{m}b_my_{19}^{19-m}=0.
\]
If y_19 were in the maximal ideal, every term except b_19 would be in that ideal, a contradiction. Scale y_19 to 1. The derivative equation then gives b_19≡−1 (mod 19), so
\[
\bar f(x)=x^{20}-x=x(x-1)^{19}.
\]
Thus every root, and in particular every witness y_m, reduces to either 0 or 1.

The normalized Hasse-derivative recurrence is
\[
b_m=-\sum_{j<m}\binom mj b_jy_m^{m-j}.
\]
For m∈U with y_m≡0, this gives b_m≡0. For m∈U with y_m≡1, it gives
\[
b_m\equiv-\sum_{j<m}\binom mj b_j\pmod {19}.
\]
Consequently the residues b_m are exactly the recurrence c_m(A) obtained by running the all-ones recurrence only on the active subset A; indices outside A have residue zero.

Finally, f(1)=f'(1)=0 and elimination of b_19 give
\[
-1+\sum_{m\in U}W(m)b_m=0,
\qquad
W(m)=\frac{\binom{20}{m}-20\binom{19}{m}}{19}.
\]
Reducing modulo 19 yields the necessary condition
\[
G(A):=-1+\sum_{m\in A}W(m)c_m(A)\equiv0\pmod {19}.
\]
The active set A cannot be empty, since then the left side is −1. There is no justification for replacing A by all of U.

## Exact enumeration

Applying the already-used elementary support conditions at 2, 5, and 17 to S=U∪{19} leaves 58 four-element sets U. Testing G(A)=0 for every nonempty A⊆U leaves:

- **32** support sets U;
- **53** compatible active-subset scenarios (27 of size 2, 21 of size 3, and 5 of size 4).

The existing all-active filter G(U)=0 leaves only five supports. It therefore omits 27 supports that pass the corrected necessary condition. The exact reproducible enumeration is in size5_first_order_audit.py.

This identifies a coverage gap in the current size-five search, not a counterexample to any of its individual calculations. In particular, its Taylor and local-lifting checks for the five all-active supports may remain valid in those cases; they do not yet cover all 53 active-subset scenarios.

## Next proof obligation

Extend the Taylor/Hensel analysis to each of the 53 pairs (U,A), including the witnesses reducing to zero. Keep the support U distinct from the active subset A throughout. Do not claim the degree-20 five-support case excluded until every scenario is either rigorously eliminated or shown impossible by a common lemma.
