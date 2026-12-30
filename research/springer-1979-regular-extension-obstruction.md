# A second obstruction to word-adjunction constructions: relative smoothness

This is about the original uniqueness of irreducible *complex* representations, not just absence of compact representations. No solution or counterexample to 19.79 is claimed.

Let H=⋃ K_i ≤ SL₂(Q) be an increasing countable union of finitely generated subgroups, with the rational inclusion ρ. Suppose K_0 is a Zariski-dense free subgroup of rank two (or has an analytic inclusion deformation that changes a hyperbolic word trace). Fix h∈K_0 with |tr ρ(h)|>2 whose trace varies along some local analytic deformation of the inclusion. Suppose each extension has a **finite relative presentation**

    K_{i+1} = < K_i, x_1,…,x_n | w_1=1,…,w_r=1 >,

where each w_j is a word in the new generators and elements of K_i and the displayed presentation is the actual relative group, not merely a quotient that might have more relations.

For each stage consider the analytic map on SL₂(C)^n of the new matrices,

    Φ_i(old,new) = (w_1(old,new),…,w_r(old,new)).

Assume that at the inclusion tuple, its differential with respect to the *new matrices only* surjects onto the tangent space of SL₂(C)^r at (I,…,I). Then H cannot have Springer's unique irreducible degree-two representation if it is perfect.

## Proof

Choose generators of K_i and use local complex analytic coordinates around their inclusion matrices. A word in them depends analytically on these matrices even when arbitrary nearby matrices need not satisfy K_i's relations. The hypothesis on the Jacobian in the new variables and the complex implicit function theorem give a neighborhood of the old inclusion tuple on which one can choose new matrices analytically solving all r word equations. Restrict to nearby actual representations of K_i. The identities give genuine representations of K_{i+1} by the assumed full relative presentation, specializing to its inclusion tuple.

Induction on a *finite* chain of extensions lifts a sufficiently small initial deformation to any K_j. The neighborhood may shrink with j; no uniform radius is required. Since the initial trace is a nonconstant analytic function, for every j there exists a representation σ_j:K_j→SL₂(C) with

    tr σ_j(h) ∉ {2,tr ρ(h)}.

For a free initial group with a hyperbolic element h this variation follows because the word trace is a nonconstant polynomial on the irreducible variety SL₂(C)^2 (it takes the value 2 at the trivial tuple and another value at inclusion); it cannot be constant on an analytic neighborhood.

Introduce one matrix variable X_g for each g∈H, impose det=1, X_1=I, multiplication equations, and a further variable z with

    z (tr X_h−2)(tr X_h−tr ρ(h))=1.

Every finite subsystem has a solution from sufficiently large j. Hence the ideal over Q is proper; a maximal ideal quotient is a countable characteristic-zero field embedding into C. This supplies a representation σ:H→SL₂(C) with the same forbidden trace inequality. A reducible image of a perfect group lies in a solvable triangular group and is trivial, so σ is irreducible. The differing trace proves it is inequivalent to the natural representation. ∎

## Significance for almost-law adjunctions

The Gerstenhaber–Rothaus nonsingular exponent-sum obstruction prevents constructing a group with no finite-dimensional unitary representations by regular *compact* equation extensions. Almost-law words have zero exponent sums and can evade that obstruction.

However, zero exponent sums are a property of the differential at the trivial tuple, not necessarily at a noncommuting split tuple. The word maps of nontrivial words on SL₂(C) are dominant, and over characteristic zero their differential is surjective on a nonempty Zariski-open subset (Borel's word-map theorem and generic smoothness). Generic solutions in transcendental amalgam constructions therefore risk preserving noncompact core deformations. Actual relative smoothness at their solution tuples must be checked; dominance alone does not prove smoothness at an arbitrary fixed target.

The proposition shows that a successful counterexample constructed from a free rational core cannot use exclusively regular relative solution tuples, even if singular *exponent sums* and almost laws manage to eliminate all compact images. Somewhere the construction needs extra actual relations, critical solution tuples in the appropriate relative Jacobians, or another mechanism that genuinely pins a noncompact core trace.

This does not prove that such obstructions cannot occur in a unipotent-free rational group. The currently open task is to establish that restriction of sufficiently large finite-stage representation varieties has a nonconstant core-visible trace, or construct a rigid unipotent-free rational group despite these constraints.
