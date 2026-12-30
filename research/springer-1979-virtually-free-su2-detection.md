# Faithful SU(2) detection for finitely generated virtually free rational stages

**Proved restricted result.** This does not resolve the unrestricted Springer/Kourovka question. The missing general assertion is still a nonidentity trace-2 element in the dense rational image.

## Theorem

Every finitely generated virtually free subgroup `Gamma <= SL_2(R)` admits a faithful homomorphism into SU(2). In particular this holds for every finitely generated virtually free subgroup of SL_2(Q). The representations have dimension two regardless of the free subgroup index.

## Proof

A finitely generated virtually free group is the fundamental group of a finite connected graph of finite groups (the standard Bass–Serre characterization). Fix such a graph and a spanning tree. Vertex groups embed in Gamma, so each finite vertex group has a faithful given representation in SL_2(R); finite subgroups of SL_2(R) are cyclic, as follows by averaging a positive definite real inner product and conjugating into SO(2).

For each vertex v, choose a conjugate sigma_v of its given inclusion that takes values in SU(2). For an oriented edge e, with injections i_e into the origin vertex group and j_e into the terminal vertex group, the two representations sigma_o i_e and sigma_t j_e are conjugate over SL_2(C), because the original global representation satisfies the graph-of-groups edge relation. They are also conjugate by some k_e in SU(2): if a complex intertwiner T between unitary representations is given, its polar positive factor commutes with the domain representation, so the unitary factor intertwines; rescale by a scalar of modulus one to obtain determinant one.

Use orientation so k_e sigma_t(j_e(a)) k_e^{-1} = sigma_o(i_e(a)). The space of all complex transporters is k_e Z_e, where Z_e centralizes the image of the terminal edge group. As that image is cyclic, Z_e is either SL_2(C) (if central) or a maximal complex torus conjugate to C^× (if noncentral). Thus Z_e is connected and Z_e ∩ SU(2) is a connected real-analytic compact subgroup Zariski dense in Z_e: in the central case SU(2) is a compact real form of SL_2(C); in the noncentral case the compact circle is Zariski dense in the complex torus.

For every edge choose an independent parameter z_e in Z_e. Root the spanning tree. Starting with P_root=I, recursively set P_t=P_o k_e z_e for each tree edge oriented toward the child (reverse the edge notation if necessary). Represent the vertex group at v by P_v sigma_v P_v^{-1}. This makes each tree-edge relation hold. For each non-tree edge, give its stable letter matrix P_o k_e z_e P_t^{-1}, with the convention that conjugation by that stable letter sends the terminal edge subgroup to the origin subgroup. This satisfies its defining edge relation. Thus each parameter tuple yields a homomorphism rho_z:Gamma→SL_2(C). If all z_e are in the compact centralizers, every matrix is unitary.

The parameter family includes the original faithful inclusion up to global complex conjugation. Indeed, conjugate the given inclusion first to put its root vertex restriction equal to sigma_root. For each vertex choose P_v intertwining sigma_v with the resulting original inclusion, with P_root=I. On a tree edge P_o^{-1}P_t is an admissible transporter. On a non-tree edge, if its original stable-letter image is L_e, then P_o^{-1}L_e P_t is an admissible transporter. Each transporter has the form k_e z_e for some z_e in Z_e. The recursion and stable-letter formula reproduce those matrices.

For g≠1 in Gamma, evaluation rho_z(g) is an algebraic matrix-valued function of the parameters (matrix inversion is regular on SL_2). Its equality to I is not identically true on the complex product of the Z_e, since the original faithful tuple belongs to that product. The compact product is Zariski dense in the complex product, hence the equality is also not identically true there. Each factor of the compact product is connected real-analytic (SU(2) or a circle). By the real-analytic identity principle the closed bad set {z:rho_z(g)=I} has empty interior. Gamma is countable, so Baire's theorem on the compact parameter product produces a tuple outside all bad sets simultaneously. This is a faithful SU(2) representation.

No assertion about a reduced graph, noncentral loops, or free index bounds is needed. The special dimension2 result extends to arbitrary finite vertex groups already represented faithfully in SL_2(C), after using the corresponding (possibly disconnected) centralizer components with care; the SL_2(R) hypothesis makes the cyclic connected case immediate.

## Application to the Springer finite-stage rigidity reduction

Let H <= SL_2(Q) be the rational image in the current problem, with all irreducible complex representations equal to symmetric powers of the natural one. Fix a hyperbolic h in H (exists since H is real dense). At dimension two the finite-stage algebraic trace forcing already established by the team gives a finitely generated Gamma_2 <= H containing h such that every 2-dimensional unitary representation of Gamma_2 has trace(h)=2. Briefly, on H a two-dimensional representation is either two trivial summands or the natural irreducible; the latter has hyperbolic trace outside [-2,2], so only the first is unitary. Finite-stage exact forcing is an algebraic consequence of the uniqueness/trace conditions, not of taking limits of compact representations.

If H were locally virtually free (every finitely generated subgroup virtually free), the theorem would provide a faithful SU(2) representation of Gamma_2. A nonidentity matrix in SU(2) has trace strictly below 2. This contradicts the exact stage forcing. Thus H is not locally virtually free. This restricted class was already excluded by a less sharp bounded-index route; the present lemma removes the free-index dependence entirely.

**Important:** do not replace exact finite-stage trace forcing by a compact-limit argument. Faithful representations at each stage may converge to trivial on a fixed element without a uniform separation bound. The fixed-word almost-law phenomenon is a warning that faithfulness alone does not provide that bound.

## Remaining gap

There is no established theorem that all finitely generated no-unipotent subgroups of SL_2(Q) are virtually free. Nor does the proof give compact representations for general such stages with infinite edge groups or nontrivial representation-variety constraints. Consequently the theorem does not obtain a trace-2 witness in H and does not finish the conjecture.
