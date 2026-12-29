# Degree 20: six-index support frontier

**Status:** exact finite necessary-condition computation; no size-six support has yet been excluded by this note. This is not a degree-20 proof.

## Reproducible result

For a centered degree-20 hypothetical counterexample, the support indices are (S\subseteq\{2,\ldots,19\}), with every indexed coefficient nonzero. There are
\[
\binom{18}{6}=18564
\]
supports of size six.

The checker `degree20-six-support-frontier.js` applies the same conservative Lucas/binomial support pruning at primes
\[
2,3,5,11,13,17,19
\]
as the established size-five search. It then imposes the first-order (19)-adic compatibility equation obtained after normalizing the derivative-order-one witness to (1), reducing the coefficient recurrence modulo (19). The exact counts are:

| Stage | Supports |
|---|---:|
| All size-six supports | 18,564 |
| Pass all seven prime filters | 348 |
| Also pass the (p=19) first-order equation | 14 |

The fourteen remaining supports are:

\[
\begin{aligned}
&(2,3,4,10,12,19),\
&(2,4,10,12,18,19),\
&(2,4,10,17,18,19),\
&(3,4,5,10,13,19),\
&(3,4,9,10,12,19),\
&(3,4,10,12,15,19),\
&(3,4,10,13,18,19),\
&(3,6,10,16,17,19),\
&(3,7,9,10,16,19),\
&(4,10,16,17,18,19),\
&(6,10,15,16,17,19),\
&(7,8,10,16,17,19),\
&(9,10,15,16,17,19),\
&(10,12,13,16,17,19).
\end{aligned}
\]

## First and second Taylor data

For each candidate (S\), let (U_m=w_m-1) for (m\in S\setminus\{19\}), where (w_m\) is the normalized witness for the corresponding derivative. Define (c_0=1) and recursively
\[
c_m=-\sum_{j<m}\binom mj c_j(1+U_m)^{m-j}
\]
for (m\in S\setminus\{19\}). The normalized equation (G=f(1)/19) is
\[
G=-1+\sum_{m\in S,\ m<19}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}\,c_m.
\]
The checker expands (G) through total degree two in the five variables (U_m), over the integers, and reports its constant, gradient, and upper-triangular quadratic coefficients modulo (19). Every surviving candidate has constant term zero, as required by the previous filter.

The output's `gradient` and `quadraticUpper` arrays are ordered by increasing support index; `quadraticUpper` lists ((i,j)) with (i\le j) in row-major order. These are local necessary equations only. They do not by themselves exclude a candidate: one must combine them with the derivative-witness equations, valuation/Newton-polygon constraints, and root-distinctness information.

## Next mathematical task

Attack these fourteen cases individually. First derive the full Taylor constraints from (f^{[k]}(1)=0) for every derivative witness (w_m), not just the parent equation (f(1)=0). Then determine whether the resulting initial forms force incompatible residue patterns or a Newton polygon whose root count contradicts the support. Any finite-field gcd or valuation exclusion must be checked with exact arithmetic and all degeneracies (zero coefficients, coincident witnesses, and non-squarefree reductions) handled conservatively.

The size-five result is a useful template, but it cannot simply be extrapolated: five independent witness deviations now enter the local system. A timeout or an empty search over selected residue assignments is not a proof.
