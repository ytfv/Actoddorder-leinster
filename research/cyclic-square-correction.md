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
The multiplicativity of the normal-subgroup sum should be connected
formally to that splitting theorem.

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
- Missing: a construction of B_r, its normal-subgroup sum, and a
  strictly increasing family parameter r for which these hold.

No infinitude theorem is claimed by this route at present.


## 2026-12-24 audit: the Pell sequence does not yet supply correction factors

The arithmetic Pell module proves an infinite strictly increasing sequence
of odd parameters r with r^2+r+1=3s^2. This is not enough to instantiate the
construction above. The displayed identity

    D(C_(r^2)) = 1+r+r^2

uses that r is prime: C_(r^2) has exactly the three subgroup orders
1,r,r^2 only in that case. If r is composite, choose a proper divisor
d of r with 1<d<r. Then d is also a divisor of r^2, so the divisor-order
sum sigma(r^2) contains the four distinct terms 1,d,r,r^2 and is strictly
larger than 1+r+r^2. Thus the cyclic-square correction identity is valid
exactly when r is prime.

The recurrence in Leinster/CyclicSquarePell.lean proves infinitely many
Pell parameters, but it does not prove that infinitely many first
coordinates r_n are prime. Primality of infinitely many terms of this
quadratic recurrence is not established by the Pell argument and cannot
be silently inferred from strict monotonicity, oddness, or r_n congruent
to 1 modulo 3. Therefore the previously stated infinite-candidate
sequence is only an infinite sequence of possible core *orders*; it is
not an infinite sequence of valid prime-square corrections.

This exposes a second independent obstruction in the cyclic-square route:
(1) construct B_r with the exact normal-subgroup sum, and (2) obtain
infinitely many prime r in the Pell sequence, or replace C_(r^2) by a
correction factor whose normal-subgroup sum is computable for composite
parameters and still gives the exact identity. The next search should
prioritise the replacement correction; proving prime values of this
specific recurrence is not a reasonable hidden subgoal.

No Lean theorem currently claims prime values of the Pell sequence. The
formal statements cyclicSquarePell_candidates and
cyclicSquarePell_core_orders_unbounded are correctly limited to their
proved arithmetic content.
