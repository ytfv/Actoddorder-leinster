# A third odd-order nonabelian Leinster construction

This dossier gives the group-theoretic proof for the mixed elementary-module
example. The exact integer identities are certified in
`Leinster/ModuleKernelArithmetic.lean`. The Lean formalisation of the
semidirect-product classification is still a separate task.

## 1. The module and its action

Let
`V = (C_7)^2 x C_13 x C_19`.
Define an automorphism alpha by
`alpha(x1,x2,y,z) = (2*x1, 2*x2, 3*y, 7*z)`,
with the coordinates taken modulo 7, 7, 13, and 19 respectively.

The Chinese-remainder compatibility is explicit:
`653 = 2 (mod 7)`,
`653 = 3 (mod 13)`,
`653 = 7 (mod 19)`.
Consequently alpha is multiplication by the single integer 653 on the
abelian group V. This is the useful structural fact: every subgroup W of V
is alpha-invariant, since additive subgroups are closed under integer
multiples. The inverse scalar is also represented by an integer modulo
the exponent 7*13*19 of V.

The scalar residues have exact order three:
`2^3 = 1 (mod 7)`,
`3^3 = 1 (mod 13)`,
`7^3 = 1 (mod 19)`,
and none is 1. Thus alpha has exact order three.

Furthermore, alpha minus the identity acts coordinatewise by the scalars
1, 1, 2, and 6. Each is a unit in its coordinate ring. Therefore
alpha - 1 is an automorphism of V; in particular it is surjective and
has trivial kernel.

Set `H = V semidirect_alpha C_3`. Then
`|V| = 7^2*13*19 = 12103` and `|H| = 36309`.

## 2. Complete normal-subgroup classification of H

Every subgroup W of V is alpha-invariant by the common-integer-scalar
observation above. Since V is abelian, W is normal in H.

Conversely, let N be normal in H. Its projection to C_3 is either trivial
or all of C_3.

- If the projection is trivial, then N is contained in V, so N is one
  of the subgroups W already described.
- If the projection is all of C_3, choose x in N whose projection is a
  generator of C_3. For every v in V, normality implies that the
  commutator [v,x] belongs to N intersect V. These commutators range
  over all of V because alpha - 1 is surjective. Hence V is contained
  in N. Since x projects onto a generator, N = H.

Thus the normal subgroups of H are exactly all subgroups of V, together
with H itself. Writing D(K) for the sum of the orders of all normal
subgroups of K, we obtain
`D(H) = D(V) + |H|`.

## 3. Computing D(V)

The primary components have pairwise coprime orders, so every subgroup
of V is the product of its primary components and the subgroup-order
sums multiply.

For (C_7)^2 there are eight one-dimensional subspaces, in addition to
the zero subgroup and the whole group. Hence
`D((C_7)^2) = 1 + 8*7 + 49 = 106`.
Also `D(C_13)=14` and `D(C_19)=20`. Therefore
`D(V) = 106*14*20 = 29680`, and
`D(H) = 29680 + 36309 = 65989`.

## 4. The cyclic correction and final group

Take `n = 103697 = 11^2*857`. The integer 857 is prime, so
`D(C_n) = sigma(n) = (1+11+11^2)*(1+857) = 114114`.

The orders `36309 = 3*7^2*13*19` and `103697 = 11^2*857`
are coprime. For finite groups of coprime orders, every subgroup of
their direct product splits as the product of its projections (by
Goursat's lemma, since a common quotient has order dividing both
coprime group orders). The normal-subgroup order sum is therefore
multiplicative.

Define `G = H x C_103697`. Then
`|G| = 36309*103697 = 3765134373`,
and
`D(G) = 65989*114114 = 7530268746 = 2*3765134373 = 2|G|`.

Thus G is a nonabelian odd-order Leinster group of order 3,765,134,373.

## 5. Formalisation status and scope

`Leinster/ModuleKernelArithmetic.lean` certifies the scalar congruences,
the common integer scalar 653, the units of alpha minus one, the subgroup
sum arithmetic, the correction factorisation, coprimality, and the final
integer identity.

The remaining Lean work is to define the additive module and its
automorphism, build the semidirect product, formalise the normal-subgroup
classification above, and then apply the existing cyclic-sum and
coprime-product lemmas. This construction supplies one more concrete
example; it does not prove infinitude.
