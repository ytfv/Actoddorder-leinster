# Audit 01 — the homogeneous obstruction and Hypothesis L

**Status:** logical audit of the first attack; not a proof of the conjecture.

## The exact equivalence

Fix a degree (n\geq 4), a witness word \(\mathbf j\), and an unused index (u\). In Ghosh's notation, let

\[
\bar f_i(\mathbf y)
= e_{n-i}((z_k-z_{j_i})_{k=1}^n)\big|_{z_u=0},
\qquad 2\leq i\leq n-1.
\]

These are homogeneous forms of degrees (n-i). Ghosh's Theorem 5.2 states that, for this fixed pair \((\mathbf j,u)\), the following are equivalent:

1. The forms \(\bar f_2,\ldots,\bar f_{n-1}\) have no common zero other than the origin.
2. The uniform Łojasiewicz estimate holds for \(Q_{u,\mathbf c}(\mathbf y)\), with \(\mathbf c\) near the finite grid \(\mathscr G_n\).
3. There is a uniform neighbourhood of the origin in which the only zero of \(Q_{u,\mathbf c}\) is the origin, for all \(\mathbf c\) near \(\mathscr G_n\).

The implication from (1) to (2) is the compactness argument used in the degree-four calculation. The converse is the substantive part of Theorem 5.2: from a nonzero common zero of the homogeneous forms, a fractional-linear transformation \(\varphi_t(z)=(1-t)z/(1-tz)\) produces nonzero zeros of the inhomogeneous family tending to the origin while the parameter tends to a point of \(\mathscr G_n\).

Reference: [Ghosh, *A conditional proof of the Casas–Alvero conjecture*, v3, Theorem 5.2](https://arxiv.org/abs/2501.09272), especially the proof of (iii) \(\Rightarrow\) (i).

## What this means for Attack 01

The ideal \(\mathfrak b^0_{\mathbf j,u}\) from Ghosh's Lemma 7.6 is an exact algebraic encoding of the failure of the local-uniformity estimate at a coefficient point. Computing its grid membership may still be useful, but it does not automatically replace the homogeneous common-zero problem by an easier one: Theorem 5.2 identifies the uniform estimate with the absence of the homogeneous obstruction.

The other ideal \(\mathfrak b^{\mathrm{fib}}_{\mathbf j,u}\) in Theorem 7.8 controls positive-dimensional fibres and is not, by itself, a necessary condition for Hypothesis L. Keep this separate from \(\mathfrak b^0_{\mathbf j,u}\), as the revised [Attack 01 note](attack-01-grid-obstruction.md) now does.

## Consequence for our degree-four calculation

The compactness proof in [degree-4-uniform-estimate.md](degree-4-uniform-estimate.md) is sound as a calculation, but its leading-form criterion is exactly the homogeneous obstruction for degree four. Since degree four is already a known case, this should be treated as a regression test for the framework, not as progress on the first unresolved degree.

For degree 20, merely enumerating leading forms and proving that they have no nonzero common zero would directly exclude the degree-20 Casas–Alvero obstruction. That is the original problem, not a shortcut. Any computational attack at degree 20 must identify a genuinely smaller invariant, a new structural reduction, or a certificate whose verification is substantially more tractable than the original system.

## Updated direction

The next computational tool is an exact finite-field Hasse-derivative checker. It supports reduction/descent arguments and makes the characteristic-positive obstruction explicit. It is deliberately separate from the Hypothesis L calculation: a characteristic-(p) CA polynomial is not a characteristic-zero counterexample, and its existence does not by itself contradict a (p)-adic reduction.
