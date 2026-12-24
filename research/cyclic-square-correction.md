# Cyclic-square correction route

## Exact reduction

For a prime r, the cyclic group C_(r^2) has exactly three subgroups,
of orders 1, r, and r^2. Its normal-subgroup order sum is therefore

    D(C_(r^2)) = 1 + r + r^2.

The proposed core B has

    |B| = r^2 + r + 1,
    D(B) = 2 r^2.

The correction is automatically coprime to the core:
\[
\gcd(r^2,r^2+r+1)=1,
\]
because any common divisor divides r^2 and r^2+r+1, hence divides
r+1, and \(\gcd(r,r+1)=1\).

Therefore every subgroup of B×C_(r^2) splits as a product of its
coordinate projections by the coprime-order splitting theorem in
Leinster/CoprimeProduct.lean. In particular, normal subgroups split,
and the normal-subgroup order sum is multiplicative across the two
factors. Consequently,

\[
D(B\times C_{r^2})
 =D(B)D(C_{r^2})
 =2r^2(1+r+r^2)
 =2|B|r^2
 =2|B\times C_{r^2}|.
\]

If B is nonabelian and both factors have odd order, this gives an
odd-order nonabelian Leinster group.

The coprimality statement is now formalised as
\`cyclicSquare_core_correction_coprime\` in
\`Leinster/CyclicSquareTarget.lean\`, and the group-cardinality version
is \`cyclicSquare_group_orders_coprime\`. The coordinate-splitting
theorem is already available in \`Leinster/CoprimeProduct.lean\`.
The multiplicativity is now connected formally by
`cyclicSquare_product_is_leinster`, and the specialized prime-square
correction is assembled in
`cyclicSquare_product_with_cyclic_correction_isLeinster`.

## Actual bottleneck

The unresolved problem is now sharply stated:

> Find infinitely many primes r and nonabelian odd-order groups B_r
> with |B_r| = r^2+r+1 and D(B_r)=2r^2.

There is no remaining Goursat obstruction in the product with C_(r^2).
The difficulty is constructing the cores B_r with the exact order and
normal-subgroup sum, and proving that they form an infinite family.

## A small structural obstruction

A core B with exactly three normal subgroups 1, K, B cannot meet the
target for r≥5. The required middle order is
\[
|K|=r^2-r-2=(r-2)(r+1),
\]
but it would have to divide |B|=r²+r+1, and the difference between
these two numbers is 2r+3, strictly between 0 and |K|. This obstruction
is formalised in \`cyclicSquare_three_normal_subgroup_obstruction\`.

Thus any successful core needs a richer normal-subgroup lattice.

There is a stronger numerical restriction for r≥7. The sum of the
nontrivial proper normal subgroup orders would have to be
`r^2-r-2`, and the Lean lemma
`cyclicSquare_properNormalSum_gt_twoThirds` proves
[
3(r^2-r-2)>2(r^2+r+1).
]
In an odd-order group every proper subgroup has index at least three,
so each proper normal subgroup has order at most one-third of the group
order. Consequently, two nontrivial proper normal subgroups cannot
supply the required sum: any such core must have at least three
nontrivial proper normal subgroups (at least five normal subgroups in
total, counting 1 and the whole group).

## Relation to the known cyclic-extension method

De Medts–Maróti's cyclic-extension method reduces many constructions to
the exact rational abundancy preimage problem \(\delta(n)=q\). They note
that even special rational targets can encode difficult open problems
related to odd perfect numbers. The cyclic-square route avoids that
particular cyclic preimage equation only if the groups B_r can be
constructed directly; it does not by itself solve the structural or
infinitude problem.

## Lean status

- \`Leinster/CyclicSquareTarget.lean\`: formalises the target order,
  normal-sum identity, correction ratio, and automatic coprimality.
- \`Leinster/CoprimeProduct.lean\`: proves every subgroup splits when
  the factor orders are coprime.
- \`Leinster/Infinitude.lean\`: formalises that a strictly increasing
  family of qualifying group orders implies the infinitude statement.
- Missing: a construction of infinitely many cores B_r with the exact
  order and normal-subgroup sum, and a proof that the family is unbounded.

No infinitude theorem is claimed by this route at present.

## Bounded search for semidirect square cores

There is also a bounded search directly on the core equation. For each
prime r<1,000,000, factor Q=r^2+r+1 and search direct products of
pairwise-coprime components that are either cyclic p-groups or
semidirect products V⋊A with V abelian, A an abelian q-group, and
A acting through A/L≅C_q by a scalar automorphism with scalar−1
invertible. Hall's formula gives the exact subgroup-order sums for
the abelian factors. The search found no core with |B|=Q and D(B)=2r^2
in this class.

The calculation is reproducible with
`python3 research/search_square_core_semidirect.py` (requires SymPy).
It does not cover nonabelian kernels, nonabelian complements, or
arbitrary solvable groups, and is not a nonexistence proof.

## Exhaustive bounded search over all ZM cores

The previous search over direct products of selected semidirect factors is
subsumed by a more direct enumeration of ZM groups. For each prime
r<1,000,000, the new search enumerates every coprime factorization
r^2+r+1=m*n and every possible local action-order profile on the
prime-power factors of the cyclic kernel m. It evaluates the exact
De Medts--Maróti divisor formula, including mixed local conductors.
No ZM group in this range satisfies the core equation.

Reproduce with `python3 research/search_zm_square_cores.py`
(requires SymPy). Thus any core in this range must lie outside the
ZM class; in particular, when r^2+r+1 is squarefree, every group of
that order is a ZM group, so no core exists for those r in the searched
range. This is still a bounded computation, not a general theorem.

## Necessary cyclic abelianization of any core

There is a useful restriction that does not assume a ZM structure.
If B has order Q=r^2+r+1 and D(B)=2r^2, then the sum of the
orders of all proper normal subgroups (including 1) is

    D(B)-|B| = r^2-r-1 < Q.

Fix a prime p dividing Q. If B had p-rank at least two in its
abelianization B/[B,B], then there would be at least p+1 distinct
surjective homomorphisms B→C_p up to multiplication by a nonzero
scalar, hence at least p+1 distinct normal subgroups of index p.
Their orders alone would sum to

    (p+1)Q/p > Q,

contradicting the preceding proper-normal-subgroup mass. Therefore
every Sylow subgroup of the abelianization is cyclic, so the
abelianization itself must be cyclic.

Thus a square-core candidate must be nonabelian with cyclic
abelianization. This is a general necessary condition, independent of
the bounded ZM searches.

## The core must be nonnilpotent

The target core has
`delta(B)=2r^2/(r^2+r+1)<2`. Proposition 3.1 of Plesca--Tarnauceanu,
*Almost and quasi-Leinster groups* (2025), states that a finite
nilpotent group with abundancy at most 2 must be cyclic. Hence a
nonabelian square-core B cannot be nilpotent. This is consistent with
the cyclic-abelianization restriction above: any successful core must
be a nonnilpotent group with cyclic abelianization.

## Why the known 38,886,939 example does not scale by a fixed core

The concrete core has order 46,683 and normal-subgroup sum 75,803;
its cyclic correction is C_833, with
`sigma(833)=1026`. Any further cyclic correction C_n that made the
same core into a Leinster group would have to satisfy

    sigma(n)/n = 1026/833.

Here gcd(1026,833)=1, so the reduced denominator forces 833|n.
Since the abundancy index is multiplicative over prime powers and
strictly increases when any exponent is increased or a new prime is
introduced, the only solution is n=833 itself. Thus this fixed-core
scaling route cannot produce an infinite family.
