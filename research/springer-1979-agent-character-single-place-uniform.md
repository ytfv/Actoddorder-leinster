# Uniform degree bound for rational stages discrete at a single place

This gives a genuine uniform criterion independent of the denominator set and of the varying discrete place.

## p-adic discreteness

Let K≤SL₂(Q) be discrete in SL₂(Q_p) for some p, possibly depending on K. Its Bruhat–Tits tree action has finite vertex stabilizers and no edge inversions. Every finite subgroup of SL₂(Q) is conjugate over R into SO₂(R) (average a positive definite form); thus cyclic, and rational traces restrict its order to 1, 2, 3, 4, or 6. Their lcm is 12.

The Bass–Serre graph of finite groups of K admits a homomorphism into Sym(12) that is free on each vertex subgroup: give every vertex group the disjoint union of 12/|G_v| copies of its regular action. Restrictions to any given edge group's two images are equivalent free permutation actions on 12 points. Choose a spanning tree of the quotient graph, adjusting vertex permutation actions recursively by conjugation to match along tree edges. For non-tree edges, choose the stable-letter permutations to intertwine the two restrictions. Bass–Serre relations then define the required homomorphism.

A point stabilizer L has index at most 12 in K and intersects every conjugate of every vertex stabilizer trivially, since the latter acts freely on the 12 points. Hence L acts freely on the tree, and is a free group. This bound does not depend on p or on K's rank.

## Real discreteness

Let K≤SL₂(Q) be discrete in SL₂(R); pass to its discrete projective image K̄ in PSL₂(R). Every infinite-order h remains infinite-order under this quotient. For finitely generated K̄, the orientable Fuchsian-group signature has cone orders only 2 and 3 (rational trace upstairs).

If the quotient orbifold is noncompact, its group is a free product of finite cyclic groups and a free group, so the preceding regular-permutation construction gives a torsionfree free subgroup of index at most 6.

For a compact orientable signature (g;2^a,3^b), there is a uniform torsionfree-index bound independent of a,b,g. Use the presentation with g handle commutators and a+b cone generators whose product is 1.

* If g≥1, retain one handle and at most one cone of each type; pair all removed equal-order cone generators. The residual genus-one signature with at least one cone is one of finitely many hyperbolic signatures; if there are no residual cones, the residual presentation can map trivially. Set other handle generators trivial.
* If g=0 and a+b≤8, retain all cones. If a+b>8, remove identical-order pairs until 7 or 8 cones remain; the residual signature is hyperbolic because at least five cone orders ≥2 remain, and belongs to a finite set of signatures.

For each of the finitely many residual hyperbolic Fuchsian signatures, take a finite quotient injective on all cone subgroups using Selberg's lemma (a torsionfree finite-index subgroup, then its normal core). Let N be a common multiple of all these quotient orders and 6. Use the disjoint union of regular actions of the corresponding quotient on N points. In the original presentation, arrange each removed pair consecutively and assign inverse fixed-point-free permutations of its cone order; they contribute identity to the product relation. (Cone-generator order can be chosen arbitrarily in the standard signature presentation.) Keep the residual permutation representation and other handles trivial. Every cone subgroup therefore acts freely; a point stabilizer is torsionfree of index at most N. It is the group of an orientable closed hyperbolic surface in the compact case, or free in the noncompact case.

Closed orientable surface groups of genus at least 2 are residually free (indeed limit groups; also all such groups are finite-index subgroups of the genus-two surface group). Thus each nontrivial element of the obtained subgroup can be mapped nontrivially into a free group.

## Uniform representation consequence

Suppose H is a candidate Springer group and a cofinal family of its finitely generated stages K_m is discrete at at least one single local place (real or p-adic; place may vary). Take N≥12 at least the absolute real-discrete bound above. Fix an infinite-order h∈H, included in all stages under consideration. In each stage there is L_m of index ≤N, free or residually free (in the real case use K̄_m and h̄). The fixed power h₀=h^{N!} lies in every L_m and is nonidentity. It survives a map L_m→free group. Fix transcendental μ∈C*. By dominance of the nontrivial trace word map, its trace can be made μ+μ⁻¹ in a two-dimensional SL₂(C) representation of L_m, giving eigenvalue μ on h₀.

Induce to K_m (or to K̄_m and pull back). The degree is at most 2N, and restriction to L_m contains the original representation so h₀ has eigenvalue μ. Pad with trivial summands to degree 2N. The polynomial identity det(π(h₀)-μI)=0 holds at every stage. Countable algebraic compactness over Q(μ) produces a complex representation of H satisfying it. But every Springer composition factor is a symmetric power of the natural rational representation, with algebraic eigenvalues on h₀; diagonal-block eigenvalues exhaust those of any finite-dimensional representation. This contradiction establishes that a cofinal family of stages discrete at a single place is impossible under the Springer hypothesis.

The condition does not cover a stage discrete only in a product of two or more local groups while all projections are nondiscrete. There is no proof that actual rational NIU stages must satisfy the single-place condition.

## A limitation of uniform good-reduction arguments

A fixed finite prime set cannot universally supply a compact local projection even for NIU Schottky groups preserving a fixed free core. Choose a real Schottky core Γ≤SL₂(Z) with disjoint ping-pong domains leaving a spare interval, and a rational basis C whose two projective eigenlines lie in small disjoint subintervals of that spare interval. For any finite prime set P, choose integer r divisible by every p∈P and sufficiently large. The element B=C diag(r,r⁻¹) C⁻¹ then satisfies its own ping-pong conditions in the spare domains, so <Γ,B> is still real Schottky and NIU. Yet tr B=r+r⁻¹ has negative valuation at every p∈P, so the group is unbounded there. These groups still satisfy the uniform single-place criterion at the real place, but show why a bounded missing-prime argument alone cannot prove it.
