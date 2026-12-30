# Literature audit: commensurator rigidity does not supply the missing unipotent

Date: 2026-12-30. Status: **no proof or counterexample**. This note isolates a recent stronger-than-index commensurator invariant and its exact limitation for rational subgroups. It does not revisit the already checked arithmeticity bridge.

## Official status

The editors' [December 14 update](https://kourovkanotebookorg.wordpress.com/2026/12/14/december-2026-update-2-for-the-21st-edition/) links the [current notebook](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=155). PDF page 155, printed p. 155, includes both 19.78 and 19.79 without solved/unverified marks or solution comments. Exact problem 19.79 asks for an SL2(Q) quotient under one irreducible complex representation in every positive dimension. The two recent multiple-problem papers [2607.17477v2](https://arxiv.org/html/2607.17477v2) and [2608.29219](https://arxiv.org/html/2608.29219) have no occurrence of 19.79 in the full HTML text. This is not an exhaustive proof that no unpublished solution exists.

## A new September 2026 commensurator invariant

Adrien Le Boudec, [Free abelian quotients of commensurators](https://arxiv.org/html/2609.35323v1), Thm 2.6, defines for **every** group Γ a homomorphism

    d^Γ : Comm(Γ) → Z^(FS),

where FS indexes finite simple groups. For a virtual isomorphism α:A→B with A and B finite-index subnormal in Γ, the S component is n_S^Γ(B)−n_S^Γ(A), using the multiplicities of the finite simple factors in a subnormal composition chain. Lemma 2.5 ensures subnormal representatives exist; Lemma 2.14 shows the multiplicative image under the orders of simple groups is [Γ:B]/[Γ:A]. This invariant refines the traditional relative index. Theorem 2 and Corollary 3 identify the abstract commensurator's quotient by automorphism-generated subgroup for a **finitely generated** free group. These assertions are unavailable for the possibly infinite-rank free congruence subgroup in the hard Springer branch. Even when the finite-rank result applies, a subgroup of a simple group need not be simple, and triviality of d on that subgroup doesn't imply it is the entire kernel.

### Exact restriction: rational commensurations of the integral section have no nonabelian-factor component

Let H≤SL2(Q), Γ=H∩SL2(Z), and j:H→Comm(Γ) be rational conjugation, well-defined since the two integral lattices are commensurate. Then d^Γ∘j takes values in the direct sum of cyclic prime-order simple-group coordinates, and hence is uniquely determined by the ordinary relative index. No assumptions of finite generation, local density, or NIU are required.

Proof. Fix g∈H and choose a finite prime set S containing all denominator primes of g and g⁻¹. Put

    U_k = product_{p in S} ker(SL2(Z_p) → SL2(Z/p^k Z)).
    Γ_k = { x in Γ : (x_p)_{p in S} in U_k }.

If S is empty the conjugation preserves Γ and d=0 immediately. Otherwise Γ_k is normal finite index in Γ. Choose n≥1 with g U_n g⁻¹ ⊆ U_1; choose N≥n with U_N⊆g U_n g⁻¹, possible by compact-open local congruence bases. Set A=Γ_n and B=gΓ_n g⁻¹. Since g∈H, and conjugation by g preserves integral points at every p outside S,

    B = {x in Γ : (x_p)_{p in S} in g U_n g⁻¹}.

Indeed x in the right-hand side has g⁻¹xg integral at all primes and belongs to H, so belongs to Γ_n after conjugation. Thus both A,B lie in Γ_1 and contain Γ_N. The quotient Γ_1/Γ_N embeds in the finite direct product of the p-groups U_1(p)/U_N(p). It is finite nilpotent. Every subgroup of a finite nilpotent group is subnormal and all its simple factors are cyclic of prime order. Consequently A and B are finite-index subnormal in Γ and conjugation is a Γ-subnormal representative. For any nonabelian finite simple group T, both factor multiplicities n_T^Γ(A), n_T^Γ(B) equal n_T^Γ(Γ_1). Their differences are zero. For the cyclic factors, unique factorization and Lemma 2.14 recover the difference from [Γ:B]/[Γ:A]. ∎

In particular if H is perfect, the composite is identically zero already since its target is abelian, and no stronger obstruction is obtained from its new nonabelian coordinates. This disposes of an apparent way to use the recent theorem for the commensurated integral section. It does **not** show Γ is finite index or imply any new rational element.

## Other primary rigidity results checked

* [Le Boudec–Reid, Lattices determined by their commensurator, Apr 2026, Theorem A](https://arxiv.org/html/2604.05123v1): assumes a finitely generated cocompact lattice in a tdlc G, and a dense commensurator containing that lattice. In addition G has a core-free compact open, closed normal subgroups discrete or open, and G is *not* locally finitely generated. The conclusion concerns finitely generated commensurated subgroups. In the intended p-adic local factor PSL2(Q_p), the last condition fails because a principal compact open subgroup is p-adic analytic and topologically finitely generated. Theorem B concerns the **whole** automorphism group of a locally finite tree and already assumes a cocompact tree lattice; it is not a theorem about arbitrary dense rational subgroups of PSL2(Q_p).
* [Bridson–McReynolds–Reid–Spitler, On the profinite rigidity of triangle groups](https://math.rice.edu/~ar99/TrianglePublished.pdf), §2, distinguishes finiteness of Zariski-dense characters (algebraic trace field) from integrality of traces (quaternion order). Their Theorem 2.3 assumes a finitely generated Galois-rigid subgroup of an integral quaternion-order group and an isomorphic profinite completion of a finitely generated residually finite comparison group. Theorem 1.2 assumes a source with property FA and a target with a positive-dimensional character component containing a discrete faithful representation. None of those hypotheses follows from finite relative trace pinning on rational NIU stages; in particular, nontrivial rational image with all primes unbounded does not have property FA. Finiteness of character restrictions on a fixed core is not an assertion of all-stage integrality or profinite equivalence.
* [Dey–Hurtado, Irreducible groups and ergodicity in the boundary, Oct 2026 v2](https://arxiv.org/html/2512.12141v2), Theorem 1.8: for a finitely generated Zariski-dense **discrete** subgroup of a connected noncompact real semisimple Lie group with finite center containing a subgroup that acts ergodically (and likewise every finite-index subgroup acts ergodically) on the Furstenberg boundary, algebraic entries of the latter force algebraic entries of the former; integral entries force integral entries; there is also a free-product exclusion. The diagonal product theorem 1.1 assumes intersection commensurable to diagonal PSL2(Z). Neither applies to the real-dense rational image or to mere discreteness in a mixed real/p-adic product, nor does rationality alone ensure integral entries or the diagonal-lattice hypothesis.

## Precise unresolved theorem needed

For a proper rational NIU image H without finite quotients, one wants a fixed finite core F and degree d such that every sufficiently large finitely generated intermediate K≤H has a semisimple complex d-dimensional character whose restriction to F is not a sum of the allowed symmetric powers. Alternatively, a direct algebraic relative-character deformation that survives arbitrary finite K would suffice. The cited work proves no such assertion. The relative hypothesis of eventual character pinning can be weaker than local isolation of the full K-character, and a source of exotic characters for a free local vertex subgroup need not extend across the actual H relations. No applicable theorem was identified that overcomes these obstructions.
