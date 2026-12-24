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

## Pell-family caveat

The Lean recurrence proves that there are infinitely many odd parameters r
with r≡1 (mod 3) and r²+r+1=3s². It does **not** prove that infinitely
many of these r are prime; in fact the displayed sequence already has
composite terms (for example r=60817=61·997). The identity
D(C_(r²))=1+r+r² used above requires r prime. Thus the Pell recurrence
alone does not provide the cyclic correction factor for infinitely many
terms. A viable continuation must either construct a different group H_r
of order r² with D(H_r)=1+r+r² for composite r, or find a prime-producing
subfamily by a genuinely new argument. Independently, the required
nonabelian cores B_r have not yet been constructed.

There is a stronger obstruction (using the Feit–Thompson odd-order
theorem). If an odd-order group H satisfies |H|=r² and
D(H)=1+r+r², then r must be prime. Indeed, the sum of the orders of all
proper nontrivial normal subgroups is r. Choose a maximal proper normal
subgroup M. The quotient H/M is a simple group of odd order, hence cyclic
of prime order q. Since |M| is one of the terms in that sum, |M|≤r, so
q=r²/|M|≥r. But q divides r²; if r is composite, every prime divisor of
r² is at most r/2. Contradiction. Thus r is prime, and H is necessarily
cyclic of order r² (the other abelian group of order r² has a larger
normal-subgroup sum).

Consequently, replacing C_(r²) by a more exotic group of order r² does
not rescue composite Pell parameters. The prime-value gap is genuine.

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
