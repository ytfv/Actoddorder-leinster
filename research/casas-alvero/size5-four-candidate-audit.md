# Degree-20 size-five: four candidates excluded by local expansions

**Date:** 2026-12-29  
**Status:** Exact local elimination of four of the five all-active support candidates. The single remaining support is (3,4,10,18). The unrestricted degree-20 case is not solved.

## First-order cases

The 19-adic reduction and simple-root Hensel argument in size5-first-order-audit.md force every support-index witness to reduce to 1. The first-order condition leaves the five sets
\[
(3,4,10,18),\ (3,10,16,17),\ (4,5,10,17),\
(4,10,12,17),\ (8,10,16,17).
\]
For the last four, the constant coefficient H0=f''(1)/(2·19) modulo 19 is nonzero. The Newton polygon of f(1+z)/z² then gives valuation 1/17 for each nonzero root difference z in the residue disk at 1. The leading residues, after one common scaling, lie in μ17.

The exact linear part of G_U=-1+Σ W(m)b_m, with independent witness deviations in the order of U, is:

| U | Gradient modulo 19 |
|---|---|
| (3,10,16,17) | (15,9,4,0) |
| (4,5,10,17) | (8,0,13,11) |
| (4,10,12,17) | (5,11,2,16) |
| (8,10,16,17) | (2,13,2,0) |

The independent finite-field enumeration in size5_leading_residues.py checks every assignment of four entries from {0}∪μ17, retaining at least two distinct nonzero leading residues (the separate two-root gcd certificate excludes fewer). It finds:
- (4,10,12,17) and (8,10,16,17): no assignments, so they are excluded at first order.
- (3,10,16,17): only partition (1,0,1,2).
- (4,5,10,17): only partition (1,2,0,1).

Here 0 means the witness is exactly 1; equal positive labels mean the same leading root. Distinct roots in this Newton polygon have distinct leading residues.

## Second-order elimination of the two remaining patterns

For U=(3,10,16,17), the forced pattern gives deviations z,w with witnesses at indices 3 and 16 equal to 1+z, the index-10 witness equal to 1, and the index-17 witness equal to 1+w. The degree-two initial form of G_U is
\[
12z^2+14zw+12w^2.
\]
Since the two non-1 roots are distinct, w/z=ζ∈μ17 with ζ≠1. The equation would require
\[
12+14ζ+12ζ^2=0.
\]
But gcd over F19 of x^17−1 and 12+14x+12x² is x−1. No nontrivial 17th root satisfies it.

For U=(4,5,10,17), the forced pattern gives the degree-two initial form
\[
2z^2,
\]
where z is a nonzero root deviation. This cannot vanish.

The exact Taylor coefficients and polynomial gcd are independently recomputed by size5_four_candidate_exclusion.py. The calculations use only integer arithmetic and finite-field polynomial arithmetic.

## Remaining case

The only five-support candidate not covered by this argument is
\[
U=(3,4,10,18),\qquad S=U\cup\{19\}.
\]
Its H0 vanishes modulo 19, so the 1/17 Newton polygon and the preceding μ17 argument do not apply. It requires the separate higher-order valuation analysis. No exclusion of this last case is claimed here.


## Final audit addendum (29 December 2026)

The exceptional candidate U=(3,4,10,18) is now excluded by the complete valuation case split in [size5-exceptional-case.md](size5-exceptional-case.md), with exact symbolic and finite-field checks in [size5_exceptional_case.py](size5_exceptional_case.py). The four other candidates are excluded by [size5-four-candidate-audit.md](size5-four-candidate-audit.md) and its exact leading-residue checker. Thus the earlier statement that this exceptional case remained open is superseded: all five support-size-five candidates are excluded. This still does not exclude support size six or larger.
