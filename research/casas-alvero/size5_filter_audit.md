# Audit of the degree-20 support-size-five filter

**Current status: exact first-order residue filter independently reproduced; 28 supports remain. This is a necessary-condition census, not a degree-20 proof.**

## First-stage finite-field sieve

There are \(\binom{18}{5}=8568\) five-element supports in \(\{2,\ldots,19\}\). The prime-by-prime necessary filter in \`size5_filter.js\`, using \(p=2,3,5,11,13,17,19\), leaves 54. Its finite-field polynomial gcd calculations are exact.

This stage still rests on the valuation-normalized reduction argument in \`RESEARCH.md\). The code does not itself prove that bridge from a hypothetical characteristic-zero CA polynomial to the residue-field configuration.

## Corrected \(p=19\) residue-pattern step

For a nontrivial centered degree-20 CA polynomial write
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}.
\]
The prime-plus-one coefficient obstruction gives \(19\mid a_m\) for \(2\le m\le18\). The normalized reduction has a unit root, so \(a_{19}\) must be a unit. Scaling that unit root to \(1\) gives
\[
\bar f(X)=X^{20}-X=X(X-1)^{19}.
\]
The derivative-order-one witness \(r_{19}\) is the unique nonzero common root, so \(r_{19}\equiv1\pmod {19}\). Every other witness \(r_m\) reduces to either \(0\) or \(1\).

Write \(a_m=19b_m\) for \(m<19\). If \(r_m\equiv0\pmod {19}\), the recurrence implies \(b_m\equiv0\pmod {19}\). If \(r_m\equiv1\pmod {19}\), it gives
\[
b_m\equiv-\binom{20}{m}/19
-\sum_{\substack{j\in S\\j<m}}\binom{20-j}{m-j}b_j
\pmod {19}.
\]
Thus all \(2^4=16\) residue patterns for the four indices in \(S\setminus\{19\}\) must be considered; it is not legitimate to assume that all four witnesses reduce to \(1\).

The two equations \(f(r_{19})=f'(r_{19})=0\), with \(r_{19}\equiv1\pmod {19}\), imply
\[
f'(1)-f(1)\equiv0\pmod {19^2}.
\]
Indeed \(f(1)\), \(f'(1)\), and \(f''(1)\) are divisible by \(19\), so replacing \(r_{19}\) by \(1\) in \(f'(X)-f(X)/X\) changes it by a multiple of \(19^2\). Since
\[
f'(1)-f(1)=19+\sum_{m\in S\setminus\{19\}}(19-m)a_m,
\]
division by \(19\) yields the necessary condition
\[
\sum_{m\in S\setminus\{19\}}m\,b_m\equiv1\pmod {19}.
\]

The corrected JavaScript implementation enumerates all 16 patterns and leaves 28 supports. The separate standard-library Python implementation \`size5_residue_filter.py\` independently reproduces the full first-stage sieve, all residue patterns, and the exact 28-element output list:
- 8,568 total supports;
- 54 first-stage survivors;
- 28 corrected \(p=19\) survivors.

The earlier five-support output came from imposing the all-unit pattern on the four other witnesses. It was not a necessary restriction and must not be cited.

## Scope of the Taylor experiment

\`size5_taylor.py\` remains exploratory. Its one-parameter gcd loop fixes the \(m=19\) witness to zero, although the correct residue is \(1\), and it forces selected nonzero witnesses to share one indeterminate. Its multivariate Taylor calculations cover only some supports and selected patterns. The file is explicitly labelled as a restricted computation and does not certify the full five-support case.

## Next mathematical task

For each of the 28 supports and each of its admissible 0/1 residue patterns, retain independent \(19\)-adic lifts for every unit-residue witness and derive higher-order compatibility equations. Do not collapse distinct witness lifts to a common variable. Any further pruning must be justified as a necessary condition before it is encoded as a finite certificate.


## Correction and reconciliation — 2026-12-29

The earlier warning above was correct that valuation normalization *alone* does
not force all derivative witnesses to be units. There is, however, an
additional degree-20 root-fibre argument in sparse_five_support.md which
supplies the missing step.

After the p=19 reduction and scaling by the unique nonzero residue root, the
reduced polynomial is
\[
\bar f(X)=X(X-1)^{19}.
\]
Write the integral polynomial as f=XQ. Its reduction satisfies
\[
\bar Q(X)=(X-1)^{19},\qquad Q(0)\in\mathcal O^\times.
\]
If a nonzero root r of f reduced to 0, then Q(r)=0 but
Q(r)\equiv Q(0)\not\equiv0\pmod{\mathfrak m}, a contradiction.
Therefore every nonzero root of f is a unit and reduces to 1. For each
supported index m, the witness r_m is nonzero: the constant term of
D^[20-m]f is the nonzero coefficient a_m. Thus every actual witness reduces
to 1. This is stronger than the valuation normalization by itself and
justifies the all-unit recurrence used in sparse_five_support.md.

The updated size5_filter.js now reports both:
- the conservative census allowing each of the four non-r19 witnesses to
  reduce to either 0 or 1 (28 support sets have at least one compatible
  pattern); and
- the Hensel/root-fibre-forced all-unit subcensus, which imposes the
  all-1 pattern and leaves exactly five supports:
  (3,4,10,18,19), (3,10,16,17,19), (4,5,10,17,19),
  (4,10,12,17,19), (8,10,16,17,19).

The 28-set result is a deliberately weaker superset, not a contradiction to
the five-support reduction. The all-unit count is valid only together with
the root-fibre argument above. The five remaining supports still require the
separate Taylor/Newton exclusions in sparse_five_support.md; the script
size5_taylor.py is not an exhaustive verifier of those exclusions, as already
noted above. Treat the five-support theorem as a proof candidate pending a
hostile audit of every Newton-polygon, root-of-unity, gcd, and valuation step,
and eventual Lean formalisation.
