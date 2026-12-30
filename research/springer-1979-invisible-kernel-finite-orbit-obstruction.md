# The invisible kernel has no small compact open subgroup; finite quotient orbit obstruction

30 Dec 2026. Work in the full rational commensurator branch from quotient cc9344d and b0887e6c. Write G=PSL₂(Q), C=G//Λ, q:C→A for the finite adelic projection, N=ker q, D=closure(H) in C, and P=D∩N. The preceding results give D open, P compact open in N and normal in D, q(D)=A, and H dense in D. The hypothetical H has no nontrivial finite quotients (as does its projective image). The earlier kernel structure theorem d4a60dd1 excludes solvable open subgroups of N. In particular P is nonabelian.

## 1. Finite orbit rigidity of open normal subgroups

If Q is a D-invariant open normal subgroup of P, then D acts by conjugation on the finite group P/Q. The homomorphism D→Aut(P/Q) is continuous: checking the actions on finitely many representatives imposes finitely many open conditions since Q is open in P and P has its subspace topology. Its restriction to H is trivial by the hypothesis of no finite quotients. Density of H makes the entire homomorphism trivial. As P itself is contained in D, all its inner automorphisms on P/Q are trivial. Hence P/Q is abelian.

More generally, if an open normal Q⊴P has finite H-conjugacy orbit, the stabilizer of Q in D is open. Indeed the continuous D-action on the compact set Q allows one identity neighborhood to conjugate all of Q into Q (use compactness and openness in P), and shrinking symmetrically gives equality. Therefore H and D have the same orbit on Q. The intersection of its finite orbit is an open D-invariant normal subgroup R≤Q, and the preceding paragraph shows P/R is abelian, hence so is P/Q. Thus

**every open normal Q⊴P with nonabelian P/Q has infinitely many conjugates under H.**

The same proof works for every closed D-normal subgroup K≤P, using normal open Q in K and continuity on the compact group K. In particular all D-invariant finite quotients of every such K are abelian.

## 2. No small or topologically finitely generated compact open

A profinite group is small if it has finitely many open subgroups of any prescribed finite index. If P were small, every open normal subgroup would have a finite conjugacy orbit under D, so every finite quotient of P would be abelian. Residual finiteness of the profinite group P would then force P abelian, contradiction.

In fact no compact open subgroup V of N can be small. If V were small, the open subgroup W=V∩P would be small too: open subgroups of given index n in W have common index n[V:W] in V. A finite-index extension of a small profinite group is small. To see this, let U≤P be open index n. W∩U has index ≤n in W, so takes finitely many possible values K. For fixed K the core of K in P has finite index (K open), is contained in U, and only finitely many U are possible from the quotient by this core. Thus smallness of W would force smallness of P, contradiction. Every topologically finitely generated profinite group is small, since homomorphisms to any finite symmetric group are determined by finitely many topological generators. Consequently N admits no topologically finitely generated compact open subgroup, independently of any local linearity assumption. This excludes also, e.g., compact opens isomorphic to the profinite completion of a finitely generated abstract group.

## 3. An actual infinite bounded-exponent compact quotient with a nontrivial adelic outer action

Choose an open normal Q⊴P for which the finite group F=P/Q is nonabelian (use separation of a nonidentity commutator by a finite quotient). Let R be the intersection of all H-conjugates of Q. By openness of the stabilizer and density, R is D-invariant. Distinct kernels of a fixed-index finite quotient cannot be infinitely many in a finite group, so P/R is infinite. It embeds as a closed subgroup of the countable direct product F^I, where I is the H-orbit of Q; the embedding is the product of all conjugated quotient maps. In particular P/R has finite exponent dividing exp(F). It is locally finite in the abstract sense: for k elements in F^I, the coordinate k-tuples take at most |F|^k possible values, so their abstract generated subgroup embeds in F^{|F|^k} and has order at most |F|^{|F|^k}. Every finitely generated subgroup of P/R has this bound. Yet P/R is not abelian and its finite quotient F retains infinitely many distinct kernels, permuted by D.

Because all the kernels are normal in P, the D-action on I factors through D/P=A. The stabilizer of a kernel is open in D, so this is a continuous infinite-orbit action of the finite adelic group on the discrete set of equal-index open normal subgroups of P/R. This explicitly locates necessary non-small profinite behavior in an infinite, D-equivariant, bounded-exponent quotient of the invisible compact kernel. It does not mean that a general locally finite profinite group cannot support such actions.

## 4. Non-prosolvable branch: an infinite direct power of one nonabelian finite simple group

Let K=intersection of the closed derived series of P. It is characteristic in P and hence D-normal. If P is not prosolvable, there is a finite nonsolvable quotient of P. Compactness makes the image of K equal the intersection of the derived series of that finite quotient: for each element in the intersection, its fibers in the nested closed derived subgroups are nonempty compact sets. The finite intersection of the derived series is a nontrivial perfect finite group, so it has a nonabelian finite simple quotient T. Thus there is a continuous epimorphism K→T.

By Section 1 the open normal kernel of K→T has infinitely many H-conjugates. These give an infinite family of surjections K→T with pairwise distinct kernels. Every finite subfamily induces a surjection K→T^m. This follows by induction and Goursat's lemma: any proper subdirect product of T^{m-1}×T with surjective first projection and last projection identifies the final factor, through an automorphism, with one of the prior factors (every simple quotient of T^{m-1} is a coordinate quotient), contrary to distinct kernels. The image of K in the countable product is compact, and all finite projections are full; hence the full product image is closed and dense and equals T^N. The common kernel is D-invariant if we use the whole orbit. Therefore:

**Either P is prosolvable, or its stable closed derived subgroup K admits a D-equivariant quotient whose underlying profinite group is a countably infinite direct power of a single nonabelian finite simple group.**

Here equivariance means the naturally induced D-action on the quotient, not that the individual coordinate maps are D-equivariant.

## Remaining gap

These constraints use the no-finite-quotient hypothesis in addition to the nonlinear/flat-rank conclusions. They rule out small, in particular topologically finitely generated, compact opens of N. They do not rule out arbitrary non-small profinite groups (including unrestricted products of finite groups), and the full commensurator branch is still not excluded. No nonidentity rational unipotent in H is proved.