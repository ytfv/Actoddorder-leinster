# Degree 20: a p=17 centroid-fibre sieve for six roots

**Status:** exact necessary-condition refinement, conditional on the degree-20 root-multiplicity input and the characteristic-zero-to-p-adic integral-model transfer. It narrows the existing 13-profile six-root census to seven profiles. It does not exclude all six-root cases.

## Setup

Assume a hypothetical characteristic-zero Casas–Alvero polynomial of degree 20 has exactly six distinct roots, one of which is the simple centroid root. The current joint (p=2,p=5,p=19) fibre census leaves the following 13 multiplicity profiles (the tuple is sorted, with the centroid multiplicity 1 listed first):

```
(1,1,2,5,5,6)  (1,1,3,4,5,6)  (1,1,3,5,5,5)
(1,1,4,4,4,6)  (1,1,4,4,5,5)  (1,2,2,4,5,6)
(1,2,2,5,5,5)  (1,2,3,3,5,6)  (1,2,3,4,4,6)
(1,2,3,4,5,5)  (1,2,4,4,4,5)  (1,3,3,3,5,5)
(1,3,3,4,4,5)
```

The p-adic realization used in the general modular root-profile sieve specializes the root labels and their Hasse-derivative incidences to an algebraic closure of `F_17`. Normalize two distinct root labels to have distinct residues. The reduction `F` is then a nontrivial degree-20 Hasse-CA polynomial. Each root of `F` corresponds to a nonempty block of the six original root labels; its multiplicity is the sum of the multiplicities in that block. There are at most six such residue blocks.

The coefficient-vanishing lemma in `ModularSupport.lean`, applied after translating any residue root to zero, says that each residue-block weight `w` satisfies
\[
\binom{20}{w}
\not\equiv 0\pmod{17}.
\]
Since `20 = 1\cdot17+3`, Lucas's theorem gives
\[
w\in\{1,2,3,17,18,19,20\}.
\]
There are at least two residue blocks, so weight 20 is impossible. If every block had weight at most 3, six blocks could carry total weight at most 18. Hence some block has weight 17, 18, or 19.

## The large block has weight exactly 17

Write the large block as a root `alpha` of multiplicity `w > 3`. The Lucas support of a degree-`20` Hasse-CA polynomial in characteristic 17 gives
\[
F(X)=X^{17}A(X)+B(X),qquad \deg A=3,\quad \deg B\le3
\]
after the chosen normalization of coefficients. Translating `alpha` to zero, the degree-at-most-three term `alpha^{17}A+B` has a zero of order greater than three, hence is identically zero. Therefore
\[
F(X)=(X-\alpha)^{17}A_\alpha(X),qquad \deg A_\alpha=3.
\]

If `w > 17`, then `alpha` is also a root of `A_alpha`. In characteristic 17 the Hasse product rule gives
\[
F^{[17+j]}=A_\alpha^{[j]},qquad j=1,2.
\]
Every root of `F` is then a root of `A_alpha`. Since `F` is Hasse-CA, `A_alpha` would be a degree-three Hasse-CA polynomial with at least two distinct roots.

That is impossible in characteristic 17. If a cubic has three distinct roots, its first Hasse derivative is nonzero at each of them. If it has exactly two distinct roots, its multiplicities are 2 and 1, and its second Hasse derivative is nonzero at both roots (the two values are nonzero multiples of their difference, since 2 and 3 are nonzero in characteristic 17). Thus a degree-three Hasse-CA polynomial has only one distinct root. This contradicts the two distinct residue roots of `F`.

Consequently the large block cannot have weight 18 or 19. It has weight exactly 17, and the remaining blocks have total weight 3. Their only possible positive multiplicity patterns are
\[
(3),\qquad(2,1),\qquad(1,1,1).
\]

## Track the distinguished centroid root

The characteristic-zero centroid is the unique root of the Hasse derivative of order 19, and is itself a root of the polynomial. Its labelled root therefore reduces to a root of `F` which is the unique root of `F^{[19]}`: the leading coefficient of that linear derivative is
\[
\binom{20}{19}=20\equiv3\pmod {17}.
\]

Writing `F=(X-alpha)^{17} A_alpha`, we have `F^{[19]}=A_alpha^{[2]}`. The three possible factorizations place its unique root as follows.

* For small-block pattern `(3)`, write `A_alpha=(X-beta)^3`. Then `A_alpha^[2]=3(X-beta)`, so the centroid label lies in the block of weight 3. Removing its original multiplicity 1 leaves other original root labels of total multiplicity 2 in that block.
* For pattern `(2,1)`, write `A_alpha=(X-beta)^2(X-gamma)`, with `beta != gamma`. Then
  [
  A_alpha^{[2]}(X)=3X-(2\beta+\gamma).
  ]
  Its root is neither `beta` nor `gamma`, so the unique root of `F^[19]` must be `alpha`, the block of weight 17. The remaining blocks have weights 2 and 1; in particular, the block of weight 2 consists of non-centroid original labels whose multiplicities sum to 2.
* For pattern `(1,1,1)`, the three small blocks each have weight 1. The unique root of `A_alpha^[2]` must be one of the four roots of `F`. If it is `alpha`, all three small blocks are non-centroid. If it is one of the small roots, the other two small blocks are non-centroid. In either case at least two non-centroid original labels have multiplicity 1, and their sum is 2.

Thus in every case **the five non-centroid multiplicities must contain a nonempty subset summing to 2**. Because all multiplicities are positive, this is equivalent to having either a non-centroid multiplicity 2 or at least two non-centroid multiplicities 1.

## Exact profile consequence

The checker `degree20_six_root_p17_centroid_sieve.py` applies this condition to the 13 profiles in `degree20_six_root_profiles.py`. It excludes
```
(1,1,3,4,5,6)  (1,1,3,5,5,5)  (1,1,4,4,4,6)
(1,1,4,4,5,5)  (1,3,3,3,5,5)  (1,3,3,4,4,5)
```
and leaves exactly
```
(1,1,2,5,5,6)  (1,2,2,4,5,6)  (1,2,2,5,5,5)
(1,2,3,3,5,6)  (1,2,3,4,4,6)  (1,2,3,4,5,5)
(1,2,4,4,4,5)
```

This is a necessary-condition sieve, not an exclusion of the seven remaining profiles. It depends on the p-adic integral-model transfer described in `modular_root_profile_sieve.md`; that transfer is not yet formalized in Lean. The multiplicity cap at six is taken from the cited December 2026 arXiv preprint and should likewise be treated as a provisional research input pending independent verification.

## Follow-up at p=3

A second exact centroid-fibre sieve is now recorded in [degree20_six_root_p3_centroid_sieve.md](degree20_six_root_p3_centroid_sieve.md), with executable checker [degree20_six_root_p3_centroid_sieve.py](degree20_six_root_p3_centroid_sieve.py). It reduces the seven profiles above to the single necessary profile \((1,1,2,5,5,6)\). The other six force a p=3 two-block reduction \(X^{11}(X-1)^9\), which fails Hasse-CA at order 11. The surviving profile admits the p=3 block pattern \((2,18)\), so this prime does not eliminate it.
