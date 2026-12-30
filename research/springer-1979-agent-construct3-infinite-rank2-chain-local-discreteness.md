# Infinite rank-two rational chains: all local discreteness must eventually fail

This is an unconditional obstruction to extending the arbitrarily-long finite real-Schottky examples into a single infinite strict chain. No inversion or root-operation hypothesis is needed.

Let K₀≤K₁≤...≤SL₂(Q) be an increasing chain of nonabelian free groups of rank two. Assume infinitely many strict inclusions and let K=∪K_i. Their projective images are still free because torsion-free groups cannot contain -I.

## Real discreteness cannot persist

Suppose infinitely many stages are discrete in PSL₂(R). By increasingness, every stage is discrete. Then K itself is discrete. Otherwise take nonidentity projective g_n∈K tending to identity. Choose two real hyperbolic elements h₁,h₂ in K₀ with disjoint endpoint pairs (a non-elementary discrete torsion-free group contains such elements).

For sufficiently large n, g_n cannot interchange the endpoints of either h_j since it tends to identity. If both <g_n,h_j> were elementary, g_n would preserve each h_j's endpoint pair and therefore fix all four points, making it identity. Thus at least one pair is non-elementary. Passing to a subsequence fix this j. The pair lies in some discrete stage, hence satisfies Jørgensen's inequality

 |tr(g_n)^2-4| + |tr([g_n,h_j])-2| ≥ 1,

but both terms tend to zero (take lifts near I), contradiction. Reference T. Jørgensen, On discrete groups of Möbius transformations, American Journal of Mathematics 98 (1976), 739–749, https://doi.org/10.2307/2373814.

Now K is torsion-free and discrete, so is the fundamental group of an orientable hyperbolic surface. If compact it is finitely generated. If noncompact it is free, possibly of infinite rank (standard surface topology). In the latter case its free rank is at most two: otherwise three independent elements of the abelianization can be represented by elements of K, all contained in one K_i, contradicting that the image of K_i under the abelianization of K has rank at most two. Thus K is finitely generated in either case. Any finite generating set already lies in one stage, forcing stabilization. Contradiction.

In particular no infinite strictly increasing real-Schottky rank-two chain exists over Q or even over R, regardless of the Nielsen/root scheme.

## Finite-place discreteness cannot persist either

Fix p. If infinitely many stages are discrete in SL₂(Q_p), every stage is discrete. Each intersects the standard compact open SL₂(Z_p) in a finite group (closed discrete subgroup intersect compact), hence trivially by torsion-freeness. Therefore their union avoids the same fixed identity neighborhood, except identity, and is discrete.

The union acts freely on the Bruhat–Tits tree: every vertex stabilizer is compact, so intersects a discrete torsion-free subgroup trivially, and SL₂(Q_p) preserves vertex types, hence no edge inversion. Thus K is free. The same abelianization-rank argument makes its rank at most two, so K is finitely generated and the chain stabilizes. Contradiction.

## Consequence: eventually no individual local discreteness at all

Let S be the finite denominator support of a generating pair of K₀. Outside S, K₀ lies in SL₂(Z_p) and is infinite, so cannot be discrete there. Neither can any containing stage. If infinitely many stages were discrete in some individual completion, the completion would have to lie in the finite set {R}∪{Q_p:p∈S}. By pigeonhole one such completion would occur infinitely often, contradicted by the two arguments above.

Hence any infinite nonstabilizing increasing rank-two free rational chain is eventually nondiscrete at every individual place. In particular the arbitrarily long finite split-inverted root chains from springer-1979-agent-construct3-split-root-overlap-long-chains.md cannot be kept real Schottky in a single infinite extension.

If in addition all stages are NIU, then a sufficiently late stage is finitely generated, Zariski dense, NIU and individually nondiscrete at every completion. By the conditional Greenberg–Shalom minimal-discrete-product obstruction in springer-1979-agent-construct3-all-local-niu-model.md, such a stage would refute GS; equivalently, assuming GS excludes infinite chains of this type. This last implication is conditional, not an unconditional NIU classification.

No assertion is made that an arbitrary split-inverted Nielsen/root chain remains free or NIU, or that any infinite nondiscrete chain exists. The theorem demonstrates that any such free NIU infinite construction must leave every one-place Schottky/discrete regime.
