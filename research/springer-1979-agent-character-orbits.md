# Orbit indicators, tensor multiplicities, and a translation criterion

Partial work on Springer 19.79. The established finite-index split torus criterion elsewhere reduces the problem to obtaining one rational-vector scalar orbit stabilizer of finite index (or the stronger cofinite-unit criterion). The representation hypothesis has not been shown to imply this.

Let H≤SL₂(Q) be a prospective unipotent-free image with the Springer representation property. Put V=Q² and Ω=V\{0}. The H-action on Ω is free: a matrix fixing a nonzero vector has trace two, and hence is the identity if there are no nonidentity unipotents.

## Exact multiplicities in the function representation

Let M=C^Ω denote *all* functions with left translation action. Choose a representative v_O of each H-orbit O in Ω. For any finite-dimensional representation U of H, there is a natural vector-space isomorphism

    Hom_H(U,M) ≅ ∏_{O∈H\Ω} U*.

Explicitly, assign to an intertwiner T the covectors ℓ_O(u)=T(u)(v_O). Conversely arbitrary covectors define an intertwiner by

    T(u)(h v_O)=ℓ_O(h⁻¹u).

Freeness makes this formula unambiguous. Each intertwiner has finite-dimensional image, so the same formula applies if M is replaced by its subspace of locally finite vectors.

In particular all Sym^j irreducibles admitted by Springer occur in the locally finite function module with their precise, unrestricted multiplicity spaces. If there are infinitely many H-orbits, the product above is infinite dimensional. The Springer hypothesis controls the number of isomorphism classes of irreducibles, not these multiplicities. Orbit indicators are legitimate invariant functions but only produce copies of the trivial representation; multiplying a polynomial matrix coefficient by an orbit indicator produces another copy of the same symmetric power.

The scalar group Q× commutes with H on Ω, so acts on these multiplicity spaces. This does not produce new H-isomorphism types either. It is therefore invalid to use a bound on the number of H-irreducible types as a bound on orbit count or on the index of any scalar stabilizer.

More geometrically, for any rational split semisimple h∈H its two rational eigenlines have the same stabilizer in H (commutativity of line stabilizers follows from absence of unipotents). The graph of all H-translates of this pair is an H-equivariant matching on its endpoints: two distinct torus pairs cannot share exactly one endpoint, since the two line stabilizers would then give a nontrivial upper-unipotent commutator. This produces an equivariant partner map on the orbit, but no regularity. Indeed the orbit of a pair of distinct points is dense in real ordered pairs by real density of H, so an equivariant matching there must be discontinuous wherever both coordinates are defined.

## Translation bridge: every finite affine-invariant function space is polynomial

There is a useful rigorous extra condition which would make orbit indicators informative.

**Proposition.** Let E be a finite-dimensional complex vector space of functions on all of V, invariant under H and under every additive translation of V. Then every function in E is a polynomial in the two rational coordinates.

Proof. The translations act by commuting invertible matrices on E, so their simultaneous generalized eigencharacters form a finite set of homomorphisms λ:V→C×. Conjugation by H permutes these characters because H normalizes the translation subgroup. Since H has no nontrivial finite quotient, each λ is H-invariant.

Pick a nonidentity h∈H. By absence of unipotents, h−I is invertible on V. Consequently λ((h−I)v)=1 for every v, and hence λ is the trivial character.

Every translation matrix is therefore unipotent. The finite nilpotent logarithm of these commuting matrices is additive in the translation parameter. If T_w denotes translation by w=(w₁,w₂), then

    log(T_w)=w₁ log(T_e1)+w₂ log(T_e2),

since additive maps on Q-vector spaces are Q-linear. The two logarithms commute and are simultaneously strictly upper triangular in a suitable basis of E. Consequently their finite exponential gives T_w with entries polynomial in w₁,w₂. Evaluation at 0 of T_w f is f(w) (or f(−w), depending on the translation convention), so every f∈E is polynomial. ∎

An H-invariant polynomial is constant: invariance under Zariski-dense H implies invariance under SL₂(C), which is transitive on nonzero complex vectors, and those are Zariski dense in C².

This proposition gives a genuine finite-dimensionality criterion, but it cannot be assumed for orbit indicators. H-finiteness alone need not imply finite translation span, even for the full SL₂(Q): the invariant function δ₀ has infinitely many linearly independent translates. The additional affine-invariance condition is indispensable.

The remaining obstacle is therefore not the computation of multiplicities or invariant polynomial functions, but obtaining a nontrivial algebraic restriction on the set of scalar orbits from the original uniqueness hypothesis. No such restriction proving the finite-index torus condition has been established.
