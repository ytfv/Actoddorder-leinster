# The remaining infinitude barrier

## 1. The cyclic correction is not an independent infinitude problem

The statement allows u=1. Therefore it is equivalent to the existence
of infinitely many pairwise non-isomorphic nonabelian odd-order Leinster
groups. The exact arithmetic equation is a useful way to discover
examples, but it cannot be a logically necessary step in proving the
stated theorem.

For a valid pair, the coprime direct-product normal-sum formula gives
\[
D(A\times C_u)=D(A)\sigma(u)=2|A|u.
\]
Conversely, a nonabelian odd-order Leinster group G gives the pair
(G,1). This equivalence is already recorded in
`research/infinitude-reduction.md`.

## 2. A degenerate way to create infinitely many pairs does not work

Suppose (A,u) is one valid pair and q is a prime dividing u but not |A|.
Write u=q^a v with gcd(q,v)=1. Then
\[
A'=A\times C_{q^a},\qquad u'=v
\]
is another valid pair: the coprime product formula gives
D(A')=D(A)\sigma(q^a), while
\sigma(u)=\sigma(q^a)\sigma(v).
The required identity is preserved.

However,
\[
A'\times C_{u'}\cong A\times C_u.
\]
Thus this operation creates different decompositions of the same group,
not pairwise non-isomorphic resulting groups. It cannot prove the
requested infinitude.

The same warning applies to merely moving coprime cyclic prime-power
factors between A and u. Any proposed infinite family must make the
orders |A_i|u_i unbounded (or otherwise prove pairwise non-isomorphism).

## 3. The actual remaining target

It is enough, and necessary, to construct infinitely many pairwise
non-isomorphic nonabelian odd-order groups G satisfying
\[
D(G)=2|G|.
\]
Equivalently, construct a strictly increasing sequence of odd integers
n_i and nonabelian group structures G_i of order n_i with the exact
normal-subgroup sum identity.

The current 38,886,939 candidate is a single candidate. The cyclic
index-three kernel argument in
`research/candidate-structure-simplification.md` provides a shorter
route to its normal-subgroup sum, and the center exponent bound 27 is
the key input for the Goursat splitting with C_833.

## 4. What would count as progress

A genuine infinitude proof must supply at least one of the following:

- an explicit parameterised family G_t with a proof of D(G_t)=2|G_t|
  for every admissible t and unbounded orders;
- a recursive extension operation G -> G' with a proved exact
  normal-subgroup-sum recurrence preserving the Leinster identity;
- a different structural construction whose exact normal-subgroup
  lattice can be enumerated for infinitely many parameters.

A bounded search, a sequence of increasingly large near-solutions, or
an infinite list of pair decompositions of one fixed group does not
meet the target.
