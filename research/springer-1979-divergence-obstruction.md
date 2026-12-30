# Divergence-type obstruction for Kourovka 19.79

30 December 2026. This is a partial reduction, not a proof of the conjecture. It uses the discrete-subgroup/commensurator reduction in springer-1979-quotient.md and an independent primary-source theorem. The p-adic exclusion is unconditional once that reduction is granted; the real-growth conclusion still has the preceding Wang-input dependency.

## Setup

As in the rational-image reduction, let H be the image of the unique irreducible two-dimensional representation, viewed as a subgroup of SL2(Q), dense in SL2(R) and all SL2(Qp). For minimal T such that Γ=H∩SL2(Z[1/T]) is infinite, Γ is Zariski dense, commensurated by H, and discrete at a place v (real if T empty, p∈T otherwise).

Pass to projective images when acting faithfully on hyperbolic space or the Bruhat–Tits tree. This removes at most the finite central subgroup {±I}; discreteness, finite-index commensuration, critical exponents and divergence/convergence are unchanged.

For a discrete nonelementary group Γ acting on a proper CAT(-1)-space X, write δ for the critical exponent of the sum over γ∈Γ of exp(-s d(o,γo)). Say divergence type when this sum diverges at s=δ. This equals the divergence-group condition in Burger and Mozes, *CAT(-1)-spaces, divergence groups and their commensurators*, Theorems 6.2, 6.4. Primary PDF: https://people.math.ethz.ch/~burger/pub/1996_CAT_-1_-spaces.pdf .

## 1. Discrete p-adic case is necessarily convergence type

Assume T nonempty and Γ is discrete at p∈T. Its action on the locally finite Bruhat–Tits tree is nonelementary: Zariski density rules out preserving a finite vertex set if the group is discrete and infinite, and rules out preserving one or two boundary points. Give edges length one. A tree is a proper CAT(-1)-space.

Suppose Γ were divergence type. Burger–Mozes Corollary 0.3 states that if a discrete divergence group Γ in Is(X) is commensurated by Λ, and π:Λ→Is(Y) is an action on a proper CAT(-1)-space Y which is convex-minimal with π(Γ) nonelementary, then π extends continuously to the closure of Λ in Is(X).

Apply it with Λ the projective image of H acting on the p-adic tree, Y the real hyperbolic plane, and π the real projective inclusion. Since H is dense in PSL2(R), this real action is convex-minimal. The real action of Γ is nonelementary by Zariski density, as a group preserving one or two boundary points is algebraically proper and a group fixing a point of the real hyperbolic plane also lies in a proper torus. Thus we obtain a continuous homomorphism

    PSL2(Qp) → Is(H²)

extending the real inclusion of H. Here the projective p-adic group is closed in the tree isometry group (the action is proper, since vertex stabilizers are compact) and H is dense in it. The extension takes values in PSL2(R), a closed subgroup of Is(H²). Its image contains the dense real image of H and is nontrivial. On the other hand, any continuous homomorphism PSL2(Qp)→PSL2(R) kills some compact open subgroup: choose an identity neighborhood in the real Lie group containing no nontrivial subgroup, and choose a compact open subgroup inside its preimage. Its kernel is therefore open and nontrivial, contradicting abstract simplicity of PSL2(Qp). This proves convergence type.

This improves the prior necessary conclusion “infinite covolume, infinitely generated” to convergence of the Poincaré series at its own critical exponent, even when the exponent equals the full entropy. It does not imply the latter equality is impossible.

## 2. Real discrete divergent case forces ambient exponent, hence α=2

Assume T empty so Γ is integral, real discrete and Zariski dense. If it is divergence type, Burger–Mozes Corollary 6.5(3) says its Patterson–Sullivan density μ of dimension δ satisfies

    μ_{c x} = χ(c) c_* μ_x

for a continuous positive multiplicative character χ of the commensurator. It extends continuously to the closure. Its restriction to the dense real projective H is trivial (already H perfect; alternatively continuity and simplicity), hence the density is PSL2(R)-equivariant by continuity.

In particular μ_o is invariant under the rotations fixing o, so it is a positive multiple of normalized angular measure. Transitivity then gives the ambient visual density, with the standard Radon–Nikodym formula exp(-B_ξ(x,y)). Since the same nonzero full-support density satisfies the δ-dimensional formula, comparing x≠y and directions with nonzero Busemann increment yields δ=1. For a determinant-one real 2×2 matrix d_H²(o,γo)=2 log||γ||+O(1), where ||·|| is max-entry height. Hence the integral exponent α in springer-1979-growth.md equals 2.

Consequently, granting the prior growth argument and its Wang preprint inputs, the real discrete divergent case is excluded. No new verification of Wang's arithmeticity theorem is asserted here. The ordinary finite-covolume criterion alone would not suffice: a group of divergence type and full ambient exponent can still have infinite covolume.

## Remaining gap

The reduction now isolates convergence-type groups as possible obstructions (p-adic unconditionally, and real using existing growth/Wang inputs). A full limit set does not imply divergence type. Nothing in this argument forces recurrence/sharp counting for the discrete section, or gives a nonidentity unipotent or UnitPair witness. No complete proof or counterexample is claimed.
