# Finite-depth infinitesimal rigidity from the full Springer property

This is an exact obstruction to a cohomology-based alternative representation construction. It does not establish actual unipotent existence or vanishing of H^1/H^2.

Let H be a hypothetical faithful rational Springer image, with irreducibles exactly the standard symmetric powers. Work over C. Fix an irreducible standard representation rho of dimension d≥2, and let E be End(C^d) acted on by conjugation through rho.

## 1. Trace derivatives separate H^1 at an irreducible point

A cocycle c:H→E gives a deformation rho_t(h)=(I+t c(h))rho(h) modulo t². Write D(h)=c(h)rho(h). Then D(gh)=D(g)rho(h)+rho(g)D(h). If tr D(h)=0 for all h, take any finite relation sum a_i rho(h_i)=0. For all k,

tr[(sum a_i D(h_i))rho(k)]
= sum a_i tr D(h_i k) − tr[(sum a_i rho(h_i))D(k)] =0.

Burnside's theorem gives span rho(H)=M_d(C); nondegeneracy of the trace pairing forces sum a_i D(h_i)=0. Thus D descends to a derivation of M_d(C), which is inner (e.g. the standard matrix-unit calculation); consequently c is a coboundary. Conversely coboundaries have zero trace derivatives. Hence the linear maps [c]↦tr(c(h)rho(h)), h∈H, separate H^1(H,E).

## 2. Fixed finite-depth obstruction on a finite stage

For each h, let s_1,...,s_k be the distinct possible traces of h in d-dimensional complex representations of H (finite list from the semisimple partitions). Let P_h(X)=product_i(X−s_i). By the countable algebraic compactness argument already established in the cofinite-characteristic relative rigidity note, there is a finitely generated subgroup L containing h such that every complex d-dimensional representation of L has trace at h among these same values.

Give L finitely many generators and use matrix-entry and inverse-matrix variables, with every multiplication relator and inverse equation. This is a finite-variable polynomial ring (even if L is not finitely presented). Nullstellensatz gives some N≥1 such that P_h(tr h)^N belongs to the relation ideal. This membership is witnessed by finitely many relation polynomials; hence the identity holds in every representation of L over every commutative C-algebra. We may extend L while keeping the same certificate.

Suppose an infinitesimal deformation of rho restricted to L has nonzero trace derivative alpha at h. Then P_h(tr rho_t(h)) = t P_h'(tr rho(h))alpha modulo t²; the coefficient is nonzero because the s_i are distinct. If this deformation extended to C[t]/(t^{N+1}), the N-th power of this expression would be nonzero at coefficient t^N, contradicting the finite polynomial identity. This is a finite-depth obstruction, not merely absence of an infinite compatible lift.

For ANY fixed finite-dimensional subspace T of H^1(H,E), the separating trace derivatives of section 1 admit a finite subfamily that is jointly injective on T, by decreasing dimension of successive kernels. Take the union of the associated finite stages and max of the corresponding N. Every nonzero class of T fails to lift at that common finite depth on that common finitely generated subgroup, with the specified first-order restriction. In particular the obstruction does not rely on mere cardinality of the full representation functor.

## 3. Consequences for H^2

If H^2(H,E)=0, all first-order cocycles lift recursively to C[[t]]. Indeed at each small extension over C[t]/t^{n+1}, choose arbitrary invertible matrix lifts; their multiplicative defect in t^n E is a group 2-cocycle by associativity, and changing lifts by a 1-cochain changes it by a coboundary. Vanishing H^2 gives a compatible lift. Section 2 excludes this for nontrivial classes. Thus

H^1(H,End(Sym^r V))≠0 => H^2(H,End(Sym^r V))≠0,

where V=C². In characteristic zero End(Sym^r V) decomposes as direct sum Sym^{2i} V for i=0,...,r. Perfectness kills degree-one cohomology of the trivial summand. This implication gives a concrete cohomological obstruction that must occur at some finite even symmetric-power coefficient if a nontrivial even-symmetric coefficient H^1 is present.

## 4. General even or odd coefficient: two-sided extensions

Let U=Sym^r V, r≥1. Suppose H^1(H,U) is nonzero. Since U is self-dual, take nontrivial cocycles b in Hom(C,U) and c in Hom(U,C). At the reducible representation sigma=1⊕U, their sum gives an infinitesimal deformation in the two off-diagonal blocks. Suppose H^2(H,End(1⊕U))=0. The preceding recursion gives a formal lift sigma_t.

Claim its generic fiber is absolutely irreducible. Otherwise, take an invariant subspace over an algebraic closure of C((t)), which is defined over a finite extension. Use the valuation ring of that extension (a complete DVR with uniformizer s, t=s^k times a unit). The invariant subspace intersects the standard lattice in a saturated submodule; its reduction is an invariant subspace of sigma of the same rank. Since 1 and U are nonisomorphic simples, the reduction is exactly one summand. In the direct-sum lattice splitting, the saturated submodule is the graph of a matrix map from that summand to the other, with coefficients in (s). The invariance equation at every order below k says its corresponding coefficients are H-intertwiners, hence zero (starting with the lowest nonzero term); at order k it says one of the two off-diagonal cocycles is a coboundary, up to a nonzero unit scalar. Both were chosen nontrivial. Contradiction.

The generic irreducible would have to have the character of the standard degree dim U+1 irreducible. To justify this over an extension field, the field generated by the entries of the representation, their inverses, and enough group words to witness irreducibility by a matrix span is countably generated over Q (H is countable). It embeds into C; absolute irreducibility survives the embedding, and Springer uniqueness forces equality of traces with the rational standard values. Thus the same equality holds in the original extension field. Specializing at t=0 forces the character of 1⊕U to equal that of Sym^{r+1} V, impossible (distinct composition factors, or evaluate on an element with |tr|>2). Therefore H^2(H,End(1⊕U)) cannot vanish.

Explicitly End(1⊕U) splits into two trivial summands, two copies U, and Sym^{2i} V for i=1,...,r. We obtain a necessary conclusion: for any r≥1 with H^1(H,Sym^r V)≠0, at least one H^2 among the trivial, r-th, or even 2,...,2r-th coefficient must be nonzero. If all those H² vanished, the cohomological strategy would give the desired contradiction to full Springer.

## Limitation and relation to compact-chain module

In the finite-adelically discrete branch the existing compact-chain dual computes H^1(H,V) and H^2(H,V) as duals of smooth derived coinvariants. Neither the new local coinvariant vanishing of W_c nor the finite-length acyclicity of its quotients yet proves these required H² vanishings, nor H¹ nonvanishing. The above does not infer smooth invariants from absence of coinvariants. It narrows the deformation strategy to a concrete obstruction: an actual nonzero class with vanishing obstruction cohomology (or an explicit lift bypassing it). No such class established here, and no unipotent or counterexample follows.
