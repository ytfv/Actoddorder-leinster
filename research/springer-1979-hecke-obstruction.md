# Hecke data and a unipotent-free adelically dense subgroup

This note concerns the adelic-dense branch in the rational image reduction of Springer 19.79. It does not prove or disprove Springer’s question.

Put S=SL₂(Q), and let G_f=SL₂(A_f), where A_f is the finite adele ring.

## 1. Exact Hecke equivalence at every congruence level

Let H≤S be finite-adelically dense. For any compact open subgroup K≤G_f put L_K=S∩K and Γ_K=H∩K. Then both S and H are dense in G_f (for S this is strong approximation), and Γ_K is dense in K since K is open.

The inclusion induces a bijection of coset sets

    H/Γ_K → S/L_K → G_f/K.

Indeed for any s∈S or g∈G_f, its open right coset modulo K contains an element of H; injectivity is immediate from Γ_K=H∩K. The double coset decomposition also coincides: Γ_K-orbits and L_K-orbits on G_f/K are exactly K-orbits. For the reason, the stabilizer inside K of any gK is K∩gKg⁻¹, an open subgroup of K. Every coset of that stabilizer meets Γ_K by density. Consequently

    Γ_K\H/Γ_K  ≅  L_K\S/L_K  ≅  K\G_f/K.

The bijections of coset sets preserve double-coset types of pairs of cosets, since these types are determined by the relative element in K\G_f/K. Thus they preserve the finite subdegree counts and all finite convolution structure constants of the Hecke algebra, with normalization assigning volume one to K. This proves an isomorphism of Hecke algebras, not merely of their basis sets.

In particular the spherical Hecke algebra and every congruence-level Hecke algebra (using K open in SL₂(Ẑ)) of H are the same arithmetic Hecke algebras as for S. This requires no representation uniqueness or unipotent in H.

## 2. An explicit existence proof showing the arithmetic limitation

**Proposition.** There exists a countably generated free subgroup F≤SL₂(Q) that is dense in G_f, discrete in SL₂(R), and contains no nonidentity unipotent. Consequently it has all the exact finite-adelic Hecke data of S while its integral intersection F∩SL₂(Z) has infinitely many orbits on P¹(Q).

The existence of a finite-adelically dense free subgroup of S is already a special case of Breuillard–Gelander, *A topological Tits alternative*, Annals of Mathematics 166 (2007), Proposition 1.7 (https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p04.pdf). The explicit rank-one construction below also guarantees real discreteness and absence of unipotents.

This is NOT a Springer counterexample: F is free, has many finite quotients and irreducible representations, and is real discrete. It shows the finite-adelic data and unconstrained Hecke correspondences alone cannot force the missing unipotent or finite rational cusp orbit set.

**Lemma (placing a rational hyperbolic in prescribed local and real conditions).** Fix a nonempty open O in G_f and disjoint closed arcs A,R of positive length in P¹(R). There is a rational determinant-one matrix g in O satisfying

    g(P¹(R) \ R) ⊂ int(A),
    g⁻¹(P¹(R) \ A) ⊂ int(R).

Proof: choose s∈S∩O by ordinary strong approximation. By continuity, there is an integer N≥1 such that K(N)sK(N)⊂O, where K(N) is the kernel of the reduction SL₂(Ẑ)→SL₂(Z/NZ).

We first recall why integral hyperbolics have freely prescribable attracting and repelling arcs: choose distinct rational points x,y in the selected attracting and repelling open arcs. Choose nonidentity parabolics P_x,P_y in SL₂(Z) fixing these respective points; they exist by conjugating the standard integral shear by integral matrices taking ∞ to x,y. For positive n tending to infinity, each P_x^n and P_x^{-n} converges projectively to x uniformly on compact sets avoiding x, and likewise for y. Therefore large products P_x^n P_y^n send the complement of the repelling arc strictly inside the attracting arc, and their inverses satisfy the opposite containment. The products and inverses have fixed points in the respective disjoint arcs, by the fixed-point property of a continuous self-map of an interval. The products are not projectively the identity, by strict containment. Two distinct real projective fixed points then imply hyperbolicity. Positive powers until the reduction mod N is the identity give the desired hyperbolics also in SL₂(Z)∩K(N), without changing endpoints or dynamics.

Choose such a u with attracting point u⁺ in int(A), and repelling point u⁻ distinct from u⁺. Choose v with repelling point v⁻ in int(R) and attracting point v⁺ distinct from v⁻ and s⁻¹u⁻. This extra finite exclusion can be achieved by selecting its attracting arc avoiding those points. Take u,v∈SL₂(Z)∩K(N).

For g_m=u^m s v^m, we have g_m∈O. On the compact complement of int(R), v^m converges uniformly to v⁺; hence sv^m converges uniformly to sv⁺≠u⁻, and u^m sv^m converges uniformly to u⁺ in int(A). Likewise g_m⁻¹=v⁻ᵐs⁻¹u⁻ᵐ converges uniformly to v⁻ in int(R) on the compact complement of int(A), because s⁻¹u⁻≠v⁺. Sufficiently large m proves the lemma.

**Construction.** The restricted product G_f is second countable; enumerate a countable basis of nonempty opens O₁,O₂,… . Choose pairwise disjoint closed arcs A_i,R_i, all of positive length and contained in one fixed compact proper arc B of P¹(R). For instance choose infinitely many small closed subintervals of the interior of B with disjoint closures, and label consecutive subintervals as A_i,R_i. Apply the lemma to obtain g_i∈SL₂(Q)∩O_i with the indicated two inclusions. Put F=⟨g_i:i≥1⟩.

For any generator or its inverse, its attracting and repelling arcs are the corresponding A_i,R_i, with the order reversed for its inverse. Every nonempty reduced word sends any point outside the repelling arc of its rightmost letter, and in particular any fixed x₀ outside B, into the attracting arc of its leftmost letter. This follows by induction: successive letters are not inverse, so the previous attracting arc is disjoint from the next repelling arc. Thus all nonempty reduced words are projectively nonidentity, proving F is a free group on the g_i, and also showing every nonidentity element sends x₀ into B. Because B is compact and excludes x₀, that last condition excludes a neighborhood of the identity in SL₂(R), proving real discreteness.

Every cyclically reduced nonempty word maps its own leading attracting arc into its interior (the cyclic reduction ensures it avoids the repelling arc of the rightmost letter). Its inverse likewise maps its leading attracting arc, distinct from the word’s arc, into its interior. It therefore has two distinct real fixed points and is projectively nonidentity, hence is hyperbolic. Every nonempty word is conjugate to a cyclically reduced one, so F contains no nonidentity unipotent.

Finally each g_i belongs to O_i, so F is dense in G_f. Taking K=SL₂(Ẑ), Section 1 gives all the claimed Hecke data and S=F·SL₂(Z). The subgroup U(Q) of upper shears acts freely by right multiplication on F\S, since F is unipotent-free. Each U(Q)-orbit contains infinitely many U(Z)-orbits (indexed by Q/Z). Under F\S≅(F∩SL₂(Z))\SL₂(Z), this is precisely infinitely many orbits of F∩SL₂(Z) on primitive columns, hence on P¹(Q). ∎

The construction highlights the precise additional properties needed for Springer: real density, no finite quotients, and representation rigidity. Finite-adelic approximation and the full Hecke algebra are insufficient by themselves.
