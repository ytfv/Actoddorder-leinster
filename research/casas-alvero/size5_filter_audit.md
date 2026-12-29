# Audit of the degree-20 support-size-five filter

**Current status: the first-order \(p=19\) filter leaves five supports. The all-unit witness pattern is justified by Hensel uniqueness. This is a necessary-condition census, not a degree-20 proof.**

## First-stage finite-field sieve

There are \(\binom{18}{5}=8568\) five-element supports in \(\{2,\ldots,19\}\). The prime-by-prime necessary filter in \`size5_filter.js\`, using \(p=2,3,5,11,13,17,19\), leaves 54. The finite-field polynomial gcd calculations use exact arithmetic.

This stage still rests on the valuation-normalized reduction argument in \`RESEARCH.md\). The code does not itself prove that bridge from a hypothetical characteristic-zero CA polynomial to the residue-field configuration.

## Why all support-index witnesses reduce to 1

The detailed argument is in [size5-first-order-audit.md](size5-first-order-audit.md). In brief, the prime-plus-one obstruction and a unit-root normalization give
\[
\bar f(X)=X^{20}-X=X(X-1)^{19}
\]
over the residue field of characteristic 19. The residue root 0 is simple, and \(f(0)=0\) exactly. Hensel uniqueness therefore says that the only root of \(f\) reducing to 0 is 0 itself. But if a support-index witness \(r_m\) were 0, its Hasse-derivative equation would force the nonzero support coefficient \(a_m\) to vanish. Hence every witness indexed by \(m\in S\) reduces to 1. The all-unit specialization is not an extra assumption.

## Exact first-order condition and enumeration

With all support-index witnesses reducing to 1, the normalized binomial-basis recurrence is
\[
c_0=1,\qquad c_m=-\sum_{\substack{j<m\\j\in\{0\}\cup U}}\binom mj c_j
\pmod {19},
\]
where \(S=U\cup\{19\}\). Eliminating the coefficient at index 19 between \(f(1)=0\) and \(f'(1)=0\) gives
\[
G(U):=-1+\sum_{m\in U}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}\,c_m
\equiv0\pmod {19}.
\]

The exact census is independently reproduced by \`size5_first_order_audit.py\` and by the all-prime support sieve in \`size5_filter.js\` / \`size5_residue_filter.py\):
- 8,568 total supports;
- 54 first-stage survivors;
- five first-order survivors:
  \[
  \{3,4,10,18,19\},\quad
  \{3,10,16,17,19\},\quad
  \{4,5,10,17,19\},\quad
  \{4,10,12,17,19\},\quad
  \{8,10,16,17,19\}.
  \]

The earlier 28-support output came from over-relaxing the residue pattern and allowing some witnesses to reduce to 0. Those cases are impossible by the simple-root Hensel argument and must not be treated as actual CA scenarios.

## Scope of the Taylor experiment and next task

\`size5_taylor.py\` remains exploratory. Its one-parameter gcd loop is not an exhaustive lifting proof: it forces selected witnesses to share one indeterminate, and its Taylor calculations cover only selected patterns. The script is explicitly labelled as restricted.

The next task is to audit and strengthen the independent-lift Taylor/Hensel calculations for the five actual supports. No degree-20 solution or full Casas-Alvero proof is claimed.


## Final reconciliation — 2026-12-29

The temporary 28-support census allowed formal residue patterns in which a
nonzero derivative witness reduced to 0. Those patterns are impossible.
After the p=19 coefficient reduction, f=XQ with Q(0) a unit and the residue
polynomial has a simple root at 0. If a nonzero root r reduced to 0, then
Q(r) would reduce to Q(0) and could not vanish. Equivalently, the exact root
0 is the only root in that residue class. Every support-index witness is
nonzero because its corresponding Hasse derivative has constant term
a_m != 0. Hence all four witnesses other than r_19 reduce to the same
nonzero residue as r_19. Scaling by r_19 makes every witness residue 1,
without identifying their higher 19-adic lifts.

The current size5_filter.js and independent size5_residue_filter.py use this
all-unit recurrence and both return the same five supports. The temporary
28-support script was a conservative over-enumeration and is superseded.
The five-support Taylor/Newton argument remains separate and must be audited
case by case; the restricted size5_taylor.py output alone is not an
exhaustive certificate.
