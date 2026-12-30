# Compact-real obstruction to all mixed root towers

## Main theorem

Let P be obtained from a finite-rank free group by finitely many free-generator steps and root adjunctions
    L → <L,r | r^m=w>,  m≥1, w arbitrary in L.
Let ρ:P→SL₂(C) be a representation for which the image of every root target w has distinct eigenvalues.

**Every geometric irreducible component of Hom(P,SL₂) containing ρ has SU(2)-valued representations Zariski dense in it.** In particular a trace constant on any such component is real and belongs to [-2,2].

No nonzero-homology condition or restriction to words in the original free subgroup is imposed. This proves the obstruction needed for Springer for all mixed root-tower targets, without proving all-prime integral specialization.

### Proof

Restrict the successive characteristic-zero representation schemes to the open loci where all root targets so far have distinct eigenvalues. The natural point belongs to every such open.

Initially Hom(F_r,SL₂)=SL₂(C)^r is irreducible and SU(2)^r is Zariski dense: the Lie algebra of the Zariski closure of SU(2) contains the complex span of su(2), which is sl₂(C). Free-generator steps take products with SL₂ factors and preserve density.

A root step over a previous representation with target matrix B imposes A^m=B, det A=1. Where tr(B)^2−4≠0 this is finite étale of degree m in characteristic zero. Indeed A commutes with B and is diagonal in its eigenbasis; after the étale eigenvalue cover the equation becomes a^m=b for an ordered eigenvalue b of B, with derivative ma^(m−1) invertible.

Crucially **every** determinant-one complex matrix root of a distinct-eigenvalue B∈SU(2) belongs to SU(2). It commutes with B, hence is diagonal in the unitary eigenbasis of B; its eigenvalues have modulus one because their m-th powers do. This holds on every root branch.

The open stage schemes are smooth by the product and finite étale descriptions, hence their irreducible components are disjoint open and closed. Nonempty open restrictions preserve density. At a finite étale step, each nonempty component maps onto a previous connected component and the projection is open. The image of any nonempty open in a root component is therefore nonempty open in the relevant previous component, and contains an SU(2) point. Some point of the chosen open lies above it, and every such lift is SU(2)-valued by the root observation. Hence compact points are dense on every new component. Induction proves density on the open locus containing ρ, which is dense in any component of the full scheme through ρ. Finally the eigenvalues of an SU(2) matrix are inverse unit-modulus numbers, so its trace lies in [-2,2]. ∎

## Application to the Springer NIU gap

Let H≤SL₂(Q) be a hypothetical faithful Zariski-dense image with unique two-dimensional irreducible representation and only trivial one-dimensional representations.

Some h∈H has |tr(h)|>2: otherwise all its traces are bounded. Select four matrices h_j∈H spanning M₂(Q) by Zariski density. The nondegenerate trace pairing and the uniform bound on tr(gh_j), g∈H, give uniform entry bounds on every g. The closure of H in SL₂(R) is then compact. Averaging a positive definite real form conjugates a compact subgroup into SO(2), contrary to Zariski density. No simultaneous p-adic density is assumed here.

By the previously established polynomial compactness/trace-pinning result, there is a finitely generated K₀≤H containing h such that on every fg overgroup K≥K₀, every SL₂(C)-representation has tr(h) in {2,tr(h)_natural}. Thus every geometric irreducible component of Hom(K,SL₂) through the natural inclusion has tr(h) constantly equal to the natural value outside [-2,2].

Suppose such a K has a finite root-tower truncation P→K with chosen lifts of the K generators, with two conditions:
1. Evaluating any P representation on those lifts yields a K representation, e.g. by the finite-relator-ideal truncation argument.
2. The natural P→K→SL₂ representation has distinct eigenvalues on every root target.

The evaluation map Hom(P,SL₂)→Hom(K,SL₂) is regular. The irreducible image closure of a natural P component lies in a natural K component. On that closure tr(h) is pinned outside [-2,2]. Yet the theorem supplies an SU(2) point on that P component, whose evaluated K representation is still SU(2). Contradiction.

This excludes cofinal sequences of compatible root-tower truncations even for *mixed homologically trivial target words depending essentially on earlier roots.* The previous valuation results only covered two special classes of targets; the present obstruction covers all.

For a finite tree of free groups whose child edge images are separate powers of distinct free-basis generators, the root construction applies without any rational-homology condition. If its vertex images are faithful in a NIU rational group, every edge basis word has infinite order and thus distinct eigenvalues: repeated eigenvalues ±1 would yield a nonidentity unipotent directly or on squaring. In particular this excludes nonabelian-edged tree truncations of that form.

## General compact-density transfer criterion

Let X,Y be irreducible representation components with a dominant regular restriction map f:X→Y. Suppose SU(2)-valued points are dense in Y and, on some nonempty open of X and nonempty open of Y, every representation above an SU(2) point is SU(2)-valued. Then compact points are dense in X: the image of any nonempty open in X contains nonempty open of Y (dense constructible image, Chevalley), which contains a compact point; a lift in the chosen open is compact by hypothesis.

For example consider the operation of amalgamation L*_E V with [V:E]<∞. On the open where the edge representation is irreducible, if the restriction to L is SU(2)-valued, the whole V image is relatively compact, being a finite union of cosets of the bounded E image. It preserves a positive definite Hermitian form. That form is invariant under the irreducible edge image already lying in SU(2), hence by Schur is a scalar multiple of the standard form. Thus V preserves the standard form as well. A faithful nonabelian edge image in a NIU group is irreducible (triangular group commutators would be nonidentity unipotents if noncommuting). Consequently a sequence of such amalgams with dominant restriction maps on the chosen natural components transfers compact density and is likewise excluded by trace pinning.

The dominance hypothesis is essential and is not automatic: vertex compatibility equations may cut a proper subvariety out of the previous component and remove all compact points. This is the remaining generic nonabelian gluing obstruction in arbitrary p-tree truncations.

## Limits

The theorem does not establish that every mixed root-tower component has nonempty special fiber at each p; rather, its compact trace bound is already sufficient for the desired exclusion, independently of p. Nor does it show every finite p-tree truncation is a root tower or dominant finite-index amalgam construction. The central Springer existence gap remains unresolved.
