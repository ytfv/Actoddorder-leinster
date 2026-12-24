# Common-C3 Goursat obstruction to ZM corrections

This note corrects the earlier attempt to treat a ZM group with
3-power complement as a multiplicative correction to the odd-module
core. The ratio equation obtained by multiplying abundancy ratios is
not valid: both factors have a quotient of order 3, so their direct
product has non-product normal subgroups.

## 1. The two common quotients

Let E be either of the proposed odd-module cores:

- E = (F_q^3) ⋊ (C_7 ⋊ C_3), with
  |E| = 21 q^3 and D(E) = 1 + 29 q^3;
- E = (F_q^3) ⋊ (C_31 ⋊ C_3), with
  |E| = 93 q^3 and D(E) = 1 + 125 q^3.

In each case the quotient by the module and the normal C_7 or C_31
complement subgroup is C_3. Thus there is a surjective homomorphism

    alpha : E -> C_3.

Now let Z be any finite group with a surjective homomorphism

    beta : Z -> C_3.

For Z = ZM(m,3^t,r), t >= 1, this quotient is explicit: send the
normal kernel generator a to 0 and b to 1 in C_3. The relation
b^(-1)ab=a^r is respected, and b^(3^t)=1 maps to 0.

## 2. Two additional normal subgroups

For each unit c in (Z/3Z)^×, define

    K_c = { (g,z) in E x Z : alpha(g) = c beta(z) }.

Equivalently, K_c is the kernel of the homomorphism

    E x Z -> C_3,   (g,z) |-> alpha(g) - c beta(z).

It is therefore normal and has index 3, hence order |E||Z|/3.
The two choices c=1 and c=2 give distinct subgroups: choose g,z with
alpha(g)=beta(z)=1. Then (g,z) lies in K_1 but not K_2.

Each K_c projects onto both E and Z. Consequently neither is a product
subgroup A x B with A ◁ E and B ◁ Z: a product subgroup with both
projections full would be E x Z, but K_c is proper.

On the other hand, every pair A ◁ E and B ◁ Z gives a normal product
subgroup A x B of order |A||B|. These product subgroups are all
distinct, and their total contribution to D(E x Z) is D(E)D(Z).
The two K_c are additional, distinct normal subgroups. Therefore

    D(E x Z) >= D(E)D(Z) + 2|E||Z|/3,

or, after dividing by |E||Z|,

    delta(E x Z) >= delta(E)delta(Z) + 2/3.

## 3. The lower bound is already fatal

For every finite group Z, D(Z) includes Z itself, so delta(Z) >= 1.

For the first core,

    delta(E) = (29q^3+1)/(21q^3) > 29/21 > 4/3.

For the cube core,

    delta(E) = (125q^3+1)/(93q^3) > 125/93 > 4/3.

Thus in either case,

    delta(E x Z) > 4/3 + 2/3 = 2.

So E x Z is abundant, never Leinster, whenever Z has a quotient C_3.
This rules out every direct-product correction with a 3-quotient,
including ZM(m,3^t,r) for t >= 1, independently of its kernel
abundancy ratio.

## 4. Consequence for the search

The earlier equation

    delta(Z) = 2/delta(E)

was incorrectly obtained by assuming multiplicativity in a situation
with a shared C_3 quotient. It must not be used for E x Z.

For these cores, any direct-product correction must have no quotient
C_3. In particular the cyclic correction route must keep 3 away from
the correction order, exactly as in the original Goursat-splitting
argument. That returns us to the exact cyclic abundancy problem; it
does not solve it.

The Lean file `Leinster/GoursatC3Graphs.lean` now defines both graph
homomorphisms and proves that their kernels are normal, distinct,
surjective quotients of order three, and have cardinality exactly
|E||Z|/3. The arithmetic file `Leinster/OddModuleCommonC3NoGo.lean`
proves both proposed core ratios exceed 4/3 and the resulting strict
numerical lower bound. The final finite-sum inequality comparing the
full normal-subgroup sum with the product-normal and graph terms is
documented above but has not yet been connected as a single Lean theorem.

This is an obstruction to one correction strategy, not an infinitude
proof.
