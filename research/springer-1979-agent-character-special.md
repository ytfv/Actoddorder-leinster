# Virtual specialness: sharp degree-two obstruction and a uniform criterion

## An explicit virtually compact special group not residually SU(2)

Take the finite cyclic-HNN trace gadget constructed in `springer-1979-agent-character-finite-rigidity-gadget.md`, with core x=D=[A,B], y=ADA⁻¹, where A=U(2), B=L(2). Its generic Cayley-twist embedding in SL₂(Q(r₁,...,rₙ)) is faithful and torsion-free, with no nonidentity unipotents. The abstract group is a finite graph of finitely generated free groups with cyclic edge groups: the original comparison loops form HNN extensions of the free base, over its specified maximal cyclic subgroups (including duplicated loops that give the equivalent centralizer extension description).

It has no non-Euclidean Baumslag–Solitar subgroup BS(m,n), |m|≠|n|. Indeed an infinite-order semisimple element a with eigenvalues λ,λ⁻¹ has λ of infinite multiplicative order. A relation t a^m t⁻¹=a^n forces equality of eigenvalue multisets, hence m=±n. The generic subgroup's nontrivial elements are semisimple and infinite-order, so this rules out the relevant embeddings.

By Hsu–Wise, *Cubulating graphs of free groups with cyclic edge groups*, such a graph-of-groups group with no non-Euclidean Baumslag–Solitar subgroup is virtually compact special. This precise virtual-special conclusion is explicitly quoted by Hagen–Wise, *Special groups with an elementary hierarchy are virtually free-by-Z*, Groups Geom. Dyn. 4 (2010), p.602, https://ems.press/content/serial-article-files/29558?nt=1#page=6.

Nevertheless, in every homomorphism σ to SU(2), the closure of σ(<x,y>) is proper. Otherwise it is Zariski-dense in SL₂(C), and the finite trace pinning forces tr σ(x)=±18, impossible in SU(2).

A proper closed subgroup of SU(2) is contained in a maximal-torus normalizer or is a finite exceptional binary polyhedral group (binary tetrahedral, octahedral, icosahedral). In the normalizer, every square belongs to the torus. For the exceptional finite groups, orders divide 24, 48, or 120. Thus with N=lcm(24,48,120)=240, every SU(2) representation satisfies
[
 [σ(x)^N,σ(y)^N]=1.
]
But [x^N,y^N] is nonidentity under the faithful natural embedding: x,y are noncommuting infinite-order semisimple matrices with distinct eigenline pairs, so no nonzero powers commute.

Consequently virtual compact specialness, even with an explicit balanced cyclic graph-of-free-groups hierarchy and a faithful unipotent-free SL₂ embedding in characteristic zero, does NOT imply that degree-two unitary representations detect all nontrivial elements. This example uses the generic rational-function field; one rational specialization preserving all-word unipotent-freeness is not known.

## Positive result: uniform virtual cyclic retraction index

Let H be a candidate Springer group, K_m increasing finitely generated stages, and h∈H infinite-order fixed. Suppose for every sufficiently large m there is L_m≤K_m of index at most N (uniform), containing h^{a_m} for some 1≤a_m≤N, and a homomorphism φ_m:L_m→Z nonzero on h^{a_m}. Choose a circle-valued character χ_m of L_m such that χ_m(h^{a_m})=-1, and induce to K_m. The resulting unitary representation π_m has degree [K_m:L_m]≤N. Since its restriction to L_m contains χ_m, π_m(h^{a_m}) has an eigenvalue -1. Therefore
[
 2\le\|π_m(h^{a_m})-I\|\le a_m\|π_m(h)-I\|\le N\|π_m(h)-I\|.
]
Pad by trivial summands to degree N. Compactness of U(N)^H yields a global unitary representation nontrivial on h, contradiction (the Springer irreducibles are symmetric powers of the rational natural representation and each nontrivial one has an eigenvalue off the unit circle at any hyperbolic element).

In the simpler case of a virtual retract L_m→<h>, h belongs to L_m and retracts to itself; composing with the sign character and inducing gives a finite signed-permutation image of degree≤N. Thus even the absence of finite quotients in H alone contradicts uniform virtual retract indices by finite compactness.

All virtually special groups have property VRC (every cyclic subgroup is a virtual retract), by Minasyan, *Virtual retraction properties in groups*, Corollary 1.6, https://arxiv.org/abs/1810.02654. But the associated indices may grow without bound, and local VRC is not the uniform criterion above.

## A concrete uniform-bound version in terms of RAAG words

It suffices that for every sufficiently large m there is a homomorphism f_m:K_m→A(Γ_m), a right-angled Artin group, taking h to a nontrivial word of length at most L in standard generators, uniformly in m. Retract A(Γ_m) to the full subgraph on the support of this word, which has at most L vertices; the image of h is unchanged and nontrivial. Up to graph relabeling there are finitely many graphs on at most L vertices and finitely many words of length at most L. For each nontrivial word choose one finite-index subgroup retracting onto its cyclic subgroup by VRC. The maximum chosen index N(L) is finite. Pull the retract subgroup back under f_m and compose with the retraction. This supplies exactly the uniform virtual-detection criterion.

Thus uniform control of a single fixed element's RAAG word length would suffice. Neither virtual specialness of all actual rational unipotent-free stages nor such uniform complexity bounds has been proved.
