# Cyclic-square correction route

## Exact reduction

For a prime r, the cyclic group C_(r^2) has exactly three subgroups,
of orders 1, r, and r^2. Its normal-subgroup order sum is therefore

    D(C_(r^2)) = 1 + r + r^2.

Consequently, if a finite group B satisfies

    |B| = r^2 + r + 1,
    D(B) = 2 r^2,

and every normal subgroup of B × C_(r^2) splits as a product of
coordinate normal subgroups, then

    D(B × C_(r^2))
      = D(B) D(C_(r^2))
      = 2 r^2 (1+r+r^2)
      = 2 |B| r^2
      = 2 |B × C_(r^2)|.

Thus the product is Leinster. If B is nonabelian and both factors
have odd order, this gives an odd-order nonabelian Leinster group.

The exact arithmetic identity is formalised in
`Leinster/CyclicSquareTarget.lean`, imported by the root `Leinster.lean`.
This formalisation is conditional: it does not construct B or establish
the normal-subgroup splitting hypothesis.

## Actual bottleneck

The unresolved problem is now sharply stated:

> Find infinitely many primes r and nonabelian odd-order groups B_r
> with |B_r| = r^2+r+1 and D(B_r)=2r^2, and prove that the normal
> subgroups of B_r × C_(r^2) split.

The order condition forces r^2+r+1 to be odd for odd r, as required.
The correction factor C_(r^2) is not coprime to B_r in general, so the
ordinary coprime direct-product theorem is not available. A Goursat
argument, or a direct classification of normal subgroups in the product,
is essential.

## Relation to the known cyclic-extension method

De Medts–Maróti's cyclic-extension method reduces many constructions to
the exact rational abundancy preimage problem `δ(n)=q`. They explicitly
note that even special rational targets can encode difficult open
problems related to odd perfect numbers. The present cyclic-square route
avoids that particular cyclic preimage equation only if the groups B_r
can be constructed directly; it does not by itself solve the structural
or infinitude problem.

## Lean status

- `Leinster/CyclicSquareTarget.lean`: formalises the target order,
  normal-sum identity, and correction ratio.
- `Leinster/Infinitude.lean`: formalises that a strictly increasing
  family of qualifying group orders implies the infinitude statement.
- Missing: a construction of B_r, a proof of its normal-subgroup sum,
  the product splitting theorem for this family, and a strictly
  increasing family parameter r for which all these hold.

No infinitude theorem is claimed by this route at present.
