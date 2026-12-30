# Deformation cohomology on actual tree stages

Partial work on Springer 19.79. No unconditional solution is claimed.

Let M=sl₂(C) with the adjoint action of a rational inclusion. A tangent deformation is a class in H¹(K,M). Actual representation rigidity only pins points of the reduced character variety; it does not automatically imply that this tangent space vanishes.

## 1. Why edge bending cannot be assumed in the nondiscrete branch

Let K≤SL₂(Q) be Zariski dense and act on the Bruhat–Tits tree at p. Vertex and edge stabilizers are commensurated by K: stabilizing a vertex and an adjacent edge has finite index in the vertex stabilizer, since the tree is locally finite, and the assertion propagates along every finite path.

If the p-adic projection is nondiscrete, every such stabilizer is infinite. An infinite commensurated subgroup C of a Zariski-dense K has Zariski-dense image: the identity component of the Zariski closure of C is unchanged by passage to finite index, and commensuration makes this positive-dimensional connected subgroup normal in the Zariski closure SL₂. Simplicity of its Lie algebra proves density.

Thus in the nondiscrete local branch **all edge stabilizers are Zariski dense**, not cyclic with a nontrivial torus centralizer. Their adjoint invariant spaces vanish. Standard bending by an element centralizing an edge group gives nothing. A finite vertex stabilizer instead witnesses local discreteness, because an open neighborhood of the vertex stabilizer then contains only finitely many subgroup elements and can be shrunk to isolate the identity.

## 2. Exact linear obstruction in the two-prime proper-action case

Suppose K is a finitely generated torsion-free subgroup discrete in SL₂(Q_p)×SL₂(Q_q), with both projections nondiscrete. This is a genuine special case of the finite-adelic-discrete branch, after taking a torsion-free finite-index stage when available.

The Bass–Serre graph of groups for the action on the minimal p-adic invariant subtree has finite underlying graph (a finitely generated group acts cocompactly on its minimal simplicial subtree). Its vertex groups A_v and edge groups C_e act discretely on the q-adic tree: they fix a compact set at p, and K is discrete in the product. Since K is torsion-free, these groups act freely on the q-adic tree and are free, possibly of infinite rank. In particular H^i(A_v,M)=H^i(C_e,M)=0 for i≥2.

By Section 1 their adjoint invariant spaces are zero. The graph-of-groups cohomology exact sequence therefore reduces to

    0 → H¹(K,M) → ⊕_v H¹(A_v,M) --d→ ⊕_e H¹(C_e,M)
      → H²(K,M) → 0,

where d is the difference of the two restriction maps at each edge, with the usual conjugation transport for edges outside a maximal tree.

This is a precise formulation of the prospective deformation calculation. Compatible vertex classes lie in ker d. The entire obstruction space H²(K,M) is coker d. Since each edge group has finite index in the adjacent vertex groups, each individual restriction is injective over C (restriction followed by transfer is multiplication by the index). It need not be surjective, and their sums need not be surjective. Infinite rank of all these free groups does not supply a dimension argument: both source and target can be infinite dimensional, and a subspace intersection can be zero.

Equivalently, K acts freely on the locally finite square complex T_p×T_q (vertex stabilizers in the product are finite by discreteness, hence trivial by torsion-freeness). Let Y be the quotient. It is a two-dimensional K(K,1). The adjoint trace pairing is nondegenerate and invariant, so linear duality gives

    H²(K,M) ≅ Hom_C(H₂(Y,M*), C).

The latter homology consists of finite-support twisted cellular 2-cycles, since there are no three-cells. Thus d is surjective exactly if every such twisted 2-cycle is zero. Infinite covolume of Y by itself does not visibly force this: a branched square complex can support a finite two-cycle even when its total quotient is infinite, and a vanishing argument needs more than the usual fundamental-class argument for a noncompact surface.

## 3. What would integrate a core-visible class

Fix a finite core F whose traces are pinned in sufficiently large stages by the Springer hypothesis. For a cocycle c:K→M, the first-order trace derivative at f is

    D_c tr(f) = tr(c(f) f).

If H²(K,M)=0, then every first-order cocycle integrates formally. To see this without an analytic convergence claim, start with ρ₁(g)=(I+t c(g))g modulo t². At the next order the defects of multiplication form a 2-cocycle in M; vanishing of H² lets one choose a 1-cochain correction. Determinants remain one by lifting in SL₂ and making traceless tangent corrections. Repeat to get a homomorphism K→SL₂(C[[t]]) with first-order derivative c. The usual obstruction calculation applies to any group; finite generation suffices for the representation equations below.

If D_c tr(f)≠0 for some f∈F, this formal representation has nonconstant trace at f. It contradicts pinned traces already as a field-valued solution: a finite polynomial certificate pinning the trace to a finite set of complex constants evaluates identically over C((t)), where a nonconstant series cannot equal a constant. There is no need to embed C((t)) into C or prove convergence.

In particular, in the two-prime case it is sufficient to prove **surjectivity of d and existence of a compatible class in ker d with nonzero derivative on the pinned core**. The two conditions are separate; the freeness of vertex/edge groups only supplies the exact sequence, not either missing condition.

Finally it is invalid to regard a nonzero H¹ as automatically a new irreducible representation: one can always use it to form an upper-triangular block representation

    g ↦ [[g, c(g)g], [0,g]]

of dimension 4, but its two composition factors are the existing natural irreducible. This is compatible with uniqueness of irreducible isomorphism classes.

No vanishing of the twisted 2-cycle obstruction, nor a core-visible compatible class in arbitrary finite stages, is proved here. The exact reduction explains why free integral sections and local tree actions do not by themselves supply the missing deformation.

## 4. Tangent compactness and finite trace detection

For completeness, nonzero adjoint cohomology of H is equivalent to the existence of a fixed finite core on which tangent classes from arbitrarily large finite stages remain nonzero.

Choose an ascending exhaustion K₁≤K₂≤⋯ with K₁ containing a noncommuting irreducible core. Each H¹(K_i,M) is finite dimensional, because the value of a cocycle on finite generators determines it. The restriction images from all later stages into H¹(K_i,M) form a descending sequence of subspaces and hence stabilize.

If the stable image at some i is nonzero, choose a nonzero class in it. It extends to the next stable image: the affine fibers over the prescribed class in the finite-dimensional space H¹(K_{i+1},M), intersected with successive later restriction images, are nested nonempty affine subspaces and stabilize. Iterating gives compatible classes on all later stages. Choose actual cocycles representing them sequentially. When a cocycle at the next stage restricts to one cohomologous to the already chosen cocycle, subtract the corresponding global coboundary from it to obtain equality on the earlier stage. Their union is a cocycle on H, nontrivial on the original stage. Conversely, if a cocycle restricts to a coboundary on every K_i, the vector defining that coboundary is the same for all stages: it is unique already on K₁ since its adjoint invariant space is zero. Hence it is a global coboundary. A nonzero global class therefore restricts nontrivially to some stage and supplies the asserted stable image.

A nonzero class in H¹(H,M) must change the trace of at least one h to first order. Here is a quick algebraic proof. Put R=C[ε]/(ε²) and σ(g)=(I+ε c(g))g. If all traces of σ(g) equal those of g in R, choose four elements b_i of H that form a basis of M₂(C). The σ(b_i) are a basis over R by reduction modulo ε. Define the R-linear bijection T:M₂(R)→M₂(R) sending b_i to σ(b_i). Equality of the traces of all pair and triple products shows, through the nondegenerate trace Gram matrix, that T respects multiplication. The traces of g b_i similarly give T(g)=σ(g) for all g. As T reduces to the identity, its first-order part is a derivation of M₂(C), hence inner (all derivations of a matrix algebra over its center are inner). Thus c is a coboundary, a contradiction.

Consequently, if Springer rigidity holds but H¹(H,M) is nonzero, there exists a fixed h with nonzero trace derivative and every sufficiently large finitely generated stage containing h has H²(K,M) nonzero: otherwise the formal integration argument of Section 3 contradicts the pinned trace at h. In a two-prime proper tree stage this forces a nonzero finite-support twisted 2-cycle. The existence of such a cycle, or a proof it cannot exist, would be actual information beyond first-order tangent dimension. None is proved here.
