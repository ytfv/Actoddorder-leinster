# Attack 04 — degree-20 counterexamples of type 3

**Status:** precise finite-field target; no exclusion claimed.

## Why this is the next degree-20 target

For a nontrivial Casas–Alvero polynomial, a *recycling set* is a set of roots meeting every Hasse derivative. Its type is one less than the minimum size of such a set.

Massri's degree-20 theorem excludes recycling sets of size at most 3, so any hypothetical characteristic-zero degree-20 counterexample has type at least 3 (at least four recycled roots). Jandhyala's December 2026 Theorem B independently gives the multiplicity bound 6 for every root of a hypothetical degree-20 counterexample.

The next natural question is whether type 3 can also be excluded in degree 20. If it can, every hypothetical counterexample must have at least five recycled roots.

## Transfer theorem

Giraudin's Theorem 1.2 states that if there is no CA-polynomial of degree n and type at most k over the algebraic closure of a finite field of characteristic p, then there is no characteristic-zero CA-polynomial of degree np^e and type at most k, for every e >= 0.

For degree 20, take n=20 and e=0. Thus it would suffice to find one prime p for which there is no degree-20 CA-polynomial of type at most 3 over the algebraic closure of F_p.

Giraudin's Proposition 4.3 establishes that q=2^31-1 does not divide N_20, so type at most 2 is already excluded over the algebraic closure of F_q. Therefore q is a natural first prime at which to test type 3. This is a candidate computation, not a claim that type 3 is absent.

References:
- D. Niedbala Giraudin, *Recycled Roots Under Reduction and Descent in the Casas-Alvero Problem*, Theorems 1.2–1.3, Proposition 4.3, §6: https://arxiv.org/abs/2611.00040
- C. Massri, *The Casas-Alvero conjecture for three recycled roots in degree 20*, Theorem 7.10: https://arxiv.org/abs/1806.09561
- V. Jandhyala, *Root multiplicities of hypothetical Casas-Alvero counterexamples*, Theorem B: https://arxiv.org/abs/2612.04894

## Exact algebraic system

A type-3 polynomial has a recycling set of four roots. After an affine change, write the four labels as 0, 1, y, w. A canonical assignment of the 19 derivative orders to these four labels is a restricted-growth word, equivalently a set partition of the 19 orders into exactly four nonempty blocks.

For each assignment sigma, the triangular Hasse-derivative recursion of Giraudin's Lemma 2.2 constructs a monic polynomial
[
F_\sigma(x)\in\mathbb F_q[y,w][x].
]
The four selected labels are roots precisely when
[
A_\sigma=F_\sigma(1),\quad
B_\sigma=F_\sigma(y),\quad
C_\sigma=F_\sigma(w)
]
have a common zero in the algebraic closure of F_q. Thus a certificate that
[
(A_\sigma,B_\sigma,C_\sigma)=\mathbb F_q[y,w]
]
for every canonical assignment excludes type 3 over F_q.

In two variables, a candidate certificate can be obtained from resultants. For example, if
[
\gcd_y(\operatorname{Res}_w(A_\sigma,C_\sigma),
       \operatorname{Res}_w(B_\sigma,C_\sigma))=1,
]
then no common zero exists. The symmetric elimination direction can also be tried. Degenerate cases (zero resultants, degree drops, or common factors) require an exact fallback such as a Gröbner-basis certificate; they must not be silently discarded.

## The combinatorial bottleneck

The number of canonical assignments is the Stirling number
[
S(19,4)=11,259,666,950.
]
This agrees with Giraudin's reported counts in the smaller cases:
[
S(5,4)=10,\
S(7,4)=350,\
S(8,4)=1,701,\
S(9,4)=7,770.
]
A literal exhaustive computation for degree 20 is therefore not a sensible first implementation.

The research task is to derive pruning or symmetry reductions that preserve completeness. Possible sources of structure to investigate are:

1. The exact reversal and label symmetries of the triangular recursion.
2. The order-19 witness, which is the centroid and is not an independent label choice.
3. The order-one witness and affine normalisation.
4. The coefficient constraints from the four-prime degree-20 analysis of Jandhyala.
5. A decomposition of the assignment word into blocks whose polynomial contributions can be memoised or combined by dynamic programming.

Every reduction must come with a proof that it preserves all possible type-3 assignments. Do not use the characteristic-zero multiplicity bound to prune finite-field reductions unless a separate transfer argument justifies it: reduction can increase root multiplicities.

## What would count as success

A complete exact certificate at q=2^31-1 for every canonical assignment would, together with Giraudin's transfer theorem and the existing type-at-most-2 exclusion, prove that every characteristic-zero degree-20 CA counterexample has type at least 4. It would not prove the degree-20 conjecture, and it would not solve the unrestricted conjecture.

A proof of type-3 exclusion in every degree, or a different argument excluding all possible types, would be needed for a full solution.

No computational result is claimed in this note.
