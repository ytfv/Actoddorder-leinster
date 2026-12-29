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
&(2,3,4,10,12,19),\\
&(2,4,10,12,18,19),\\
&(2,4,10,17,18,19),\\
&(3,4,5,10,13,19),\\
&(3,4,9,10,12,19),\\
&(3,4,10,12,15,19),\\
&(3,4,10,13,18,19),\\
&(3,6,10,16,17,19),\\
&(3,7,9,10,16,19),\\
&(4,10,16,17,18,19),\\
&(6,10,15,16,17,19),\\
&(7,8,10,16,17,19),\\
&(9,10,15,16,17,19),\\
&(10,12,13,16,17,19).
\end{aligned}
\]

## Why the all-unit witness normalization is valid

The p=19 Lucas filter forces 19 to belong to every surviving support: among indices 2 through 19, \(\binom{20}{m}\not\equiv0\pmod{19}\) only for \(m=19\). The singleton condition also forces the coefficient at index 19 to be a 19-adic unit. Thus the normalized reduction has the form
\[
\bar f(X)=X^{20}+\bar a_{19}X=X(X-\alpha)^{19},
\qquad \alpha\ne0.
\]
In particular, zero is a simple root of the reduction, and there is exactly one nonzero residue root.

For every support index \(m\), its witness \(w_m\) cannot be exactly zero: evaluating the Hasse derivative of order \(20-m\) at zero gives the nonzero coefficient \(a_m\). Hensel uniqueness at the simple reduced root zero therefore implies that \(w_m\) cannot reduce to zero. All support-index witnesses consequently reduce to the same nonzero residue \(\alpha\). The derivative-order-one witness \(w_{19}\) is nonzero as well, so scaling by it makes its residue 1 and makes every support-index witness reduce to 1. This is the same simple-root argument recorded in [the size-five filter audit](size5_filter_audit.md); it is not an assumption that the independent witnesses are equal in characteristic zero.

The first-order recurrence in the checker is the specialization at these common residues. The higher-order deviations remain independent variables in the Taylor computation below.

## First and second Taylor data

For each candidate (S), let (U_m=w_m-1) for (m\in S\setminus\{19\}), where (w_m) is the normalized witness for the corresponding derivative. Define (c_0=1) and recursively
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

## Reconciliation with the root-fibre lemma and later six-support work

The all-unit first-order filter used above is justified by the same degree-20 root-fibre argument recorded in [size5-first-order-audit.md](size5-first-order-audit.md): modulo 19 the polynomial is (X(X-1)^{19}); the root 0 is simple and is already an exact root, so it is the only root reducing to 0. Every support-index witness is nonzero because its corresponding Hasse derivative has nonzero constant term. Hence every such witness reduces to 1 after scaling the derivative-one witness to 1. The fourteen supports above are therefore the all-unit first-order survivors, not merely one optional residue pattern.

The p=13 triple reduction removes ((3,4,9,10,12,19)), since its surviving reduced support is ((3,4,19)), already excluded by the three-support certificate. The subsequent [degree-20 six-support checkpoint](degree20_six_support_checkpoint.md) reports nine further Hensel exclusions and four difficult supports:
[
(2,4,10,12,18,19),quad
(3,4,10,13,18,19),quad
(2,4,10,17,18,19),quad
(4,10,16,17,18,19).
]
Those nine lifting exclusions remain specialist-reported pending independent reproduction. The exact low-degree Taylor expansions for all four remaining supports have now been independently reconstructed and checked modulo 19 in [degree20-six-support-taylor-audit.py](degree20-six-support-taylor-audit.py). That confirms the coefficient algebra only; it does not certify the finite-field tuple counts, Newton polygons, or Hensel-lifting contradictions.
