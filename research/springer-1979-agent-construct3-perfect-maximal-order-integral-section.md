# Perfect rational subgroup: maximal trace order and integral-section dichotomy

The following maximal-order theorem is unconditional, requires neither finite generation nor NIU, and does not assert equality of the subgroup with the group of units.

**Theorem.** Let P≤SL₂(Q) be nontrivial and perfect. Let S be the set of primes occurring in reduced denominators of traces tr(g), g∈P, and B=Z[1/S]. After a single conjugation in GL₂(Q),

 Z[P]=M₂(B).

Here Z[P] means the ring consisting of finite integer linear combinations of elements of P. At every p∉S the group P fixes exactly one lattice homothety class in the p-adic tree, in these coordinates the standard vertex. At p∈S it is unbounded. Moreover 2,3∈S.

## Proof

A nontrivial perfect rational matrix subgroup in dimension two is Zariski dense: a proper algebraic subgroup in SL₂(C) is finite or solvable up to a solvable finite component quotient (Borel or torus normalizer), while a finite subgroup of SL₂(Q) embeds into SL₂(R) and is cyclic. Thus the Q-span of P is M₂(Q) by Burnside's theorem (or after extension to C).

Put R=Z[P]. The determinant-one identity g+g^-1=tr(g)I shows that all traces are central scalars in R. If a reduced trace a/b has p dividing b, Bezout produces 1/b as an integer combination of the trace and 1, hence 1/p lies in R. Therefore BI⊂R.

Pick a rational matrix basis h₁,...,h₄ from P. Its trace Gram matrix G=(tr(h_i h_j)) is rational invertible by nondegeneracy of the trace pairing. Every g∈P has coordinates G^-1(tr(h_i g)) relative to that basis, and every entry of the trace vector belongs to B. One fixed integer clears the denominators of G^-1. Thus R is contained in D₀^-1 Σ B h_i for some D₀, and it is a finite B-module, since B is a Noetherian PID even if S is infinite.

The module L=R B²⊂Q² is finitely generated, torsion free, rank two and includes B²; it is an R-stable B-lattice. In a B-basis of L, obtained by a rational change of coordinates, R⊂M₂(B).

For any p∉S, reduce this inclusion modulo p. The image of P is a perfect finite group. It cannot be trivial: otherwise P lies in the first principal congruence kernel, whose reductions at all higher depths are finite p-groups. Each is solvable, so perfectness would force P trivial by the separation of the congruence filtration. Nor can the mod-p image be absolutely reducible: triangularizing over the algebraic closure would make it solvable, hence trivial by perfectness. Therefore the mod-p image spans M₂(F_p) by Burnside (extend scalars and compare dimensions). In particular the reduction of R onto M₂(F_p) is surjective.

The quotient M₂(B)/R is a finite torsion B-module: it is finitely generated and vanishes after tensoring with Q, since R spans M₂Q. For each noninverted prime p its quotient modulo p is zero by the reduction statement. Localizing at p and applying Nakayama forces the localization to vanish. Every nonzero finite torsion B-module has a nonzero localization at some such prime, contradiction. Thus R=M₂(B).

At p outside S, the local P-span is M₂(Z_p). Any P-invariant Z_p-lattice is stable under this entire order (finite linear combinations and closure), in particular under its matrix units. The diagonal idempotents decompose it into two coordinate fractional ideals; the off-diagonal matrix units force them equal. Hence the lattice is p^k Z_p², establishing unique homothety class. At p in S there is a trace of negative valuation, so its cyclic subgroup and hence P are unbounded. At p=2,3 a bounded P would be conjugate integral, but the finite congruence quotients are solvable (SL₂(F₂),SL₂(F₃) solvable, successive kernels p-groups); perfectness would force P trivial. So 2,3∈S.

## Nested perfect stages

For P₁≤P₂ both nontrivial perfect, S₁⊆S₂. Once P₁ is placed in the maximal-order coordinates just constructed, every bounded prime of P₂ is also bounded for P₁ and P₂ must preserve P₁'s unique standard vertex there. Consequently P₂⊂SL₂(Z[1/S₂]) already in the same coordinates, and the preceding mod-prime/Nakayama argument upgrades its span to M₂(Z[1/S₂]) in those coordinates. Thus any ascending family of perfect stages admits one initial simultaneous rational conjugation. This gives exact trace-order control but still no actual unipotent factors in a nonarithmetic subgroup.

## Integral overlaps: conditional alternative, not product density

Now suppose P is finitely generated perfect and NIU, and set Λ=P∩SL₂(Z) (in any rational basis). Every rational matrix commensurates SL₂(Z) by bounded-denominator congruence subgroups; hence P commensurates Λ. All other integral intersections obtained by rational conjugation are commensurable with Λ.

If Λ is infinite, it cannot be elementary: an infinite elementary real-discrete subgroup has a one- or two-point limit set, preserved by its commensurator, whereas P is non-elementary. The projective P is real nondiscrete (a nontrivial discrete rational Fuchsian perfect group is impossible by the surface/finite cyclic presentation and orders 2,3), hence its real closure is the full simple Lie group by the nonzero Lie-algebra ideal argument. Thus Λ has dense real commensurator. Were Λ finitely generated, the classical Greenberg theorem for finitely generated Fuchsian groups with dense commensurator would make it a lattice. As a subgroup of SL₂(Z) it would then have finite index and contain a nonidentity unipotent, contradicting NIU. This theorem is quoted explicitly in the introduction of Brody–Fisher–Mj–van Limbeek, Greenberg–Shalom's commensurator hypothesis and applications, https://arxiv.org/abs/2308.07785 (the real finitely generated case is classical, not conditional GS).

Therefore if Λ is infinite it is infinitely generated and virtually free. Its intersection with any torsion-free finite-index subgroup of SL₂(Z) is a free group of infinite rank (a finite-index finitely generated subgroup would make Λ finitely generated), with infinite-dimensional H₁(Q). The same holds for torsion-free finite-index overlaps with any rationally conjugated integral section. This rules out any hypothesis bounding their first Betti numbers in the infinite-section branch.

If instead Λ is finite, P is discrete diagonally in the finite product of its denominator primes: the intersection of the standard compact opens equals Λ, which can be eliminated from a sufficiently small identity neighborhood. The previously proved local-discreteness obstructions imply perfect P is nondiscrete at every individual place. Thus this branch is a candidate for the Greenberg–Shalom minimal-discrete-product obstruction, conditional on GS. **We do not exclude it unconditionally.** In particular density of individual local projections does not establish density of the diagonal in a product (the projection of a closed subgroup need not be closed, as illustrated by irreducible lattices); a naive product Goursat argument would be invalid.

Accordingly no unconditional existence or impossibility of arbitrary finitely generated perfect NIU subgroups has been established here. The theorem supplies their exact maximal-order structure and a sharp integral-overlap restriction.


## Equivalent elementwise characterization of the finite-section branch

For any rational subgroup P, an infinite-order element g with tr(g)∈Z forces an infinite integral section. Indeed the Cayley–Hamilton relation shows that the Z-module L=(Z I+Z g)Z² is finitely generated, rank two, and stable under both g and g^-1 (since g^-1=tr(g)I-g). Thus in a rational basis g is integral and so are all its powers. The corresponding rational conjugate integral section contains an infinite cyclic group. Since intersecting P with commensurable rational conjugates of SL₂(Z) gives commensurable sections, Λ=P∩SL₂(Z) is infinite. Conversely an infinite subgroup of the virtually free group SL₂(Z) contains an infinite-order element, automatically of integral trace. Therefore Λ is finite iff no infinite-order element of P has globally integral trace. In the NIU case the only allowed integral traces in this finite-section branch are those of finite-order matrices (0,±1,±2, with ±2 scalar). In particular one infinite-order integrally traced element, together with finite first Betti of a torsion-free finite-index integral overlap, excludes perfect NIU P by the real commensurator argument above. No existence of such an element in arbitrary P is proved.
