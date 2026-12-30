# Local affine density obstruction for H¹ and cohomological limits of tree-stage rigidity

Status: exact local structure of any hypothetical nonzero rational cocycle, plus primary-source applicability limits. No global H¹ vanishing or geometric realization theorem for arbitrary split rational NIU subgroups.

Let H≤SL₂(Q) be the putative Springer candidate, with project-established local density in SL₂(Q_v) at the real and all finite places. Write S_j=Sym^j(Q²), j≥1, and S_j(F)=S_j⊗F for a characteristic-zero field F.

## 1. Base-field reduction for first cohomology

For any such module there is the ordinary bar-complex duality
H¹(H,S_j(F)) ≅ Hom_F(H₁(H,S_j(Q)^*)⊗_Q F,F).
Indeed, finite-dimensional coefficient-module duality identifies cochains over F with the F-linear dual of the dual-module chain complex; dualizing vector spaces is exact. Scalar extension from Q is flat and commutes with bar homology. Here H is countable, so the rational vector space H₁(H,S_j(Q)^*) has at most countable dimension (the bar chains are countably spanned).

Consequently:
- H¹(H,S_j(Q)) vanishes iff H¹(H,S_j(C)) vanishes iff H¹ with coefficients extended to any Q_p vanishes.
- The same holds for finite dimensionality; if finite, the dimensions are equal over the corresponding fields.
- If infinite, the complex dimension is the continuum: it is the dual of a countably infinite-dimensional space, and the sequences λ^n for distinct λ∈C* form a continuum-sized linearly independent family by Vandermonde. The rational dual also then has continuum dimension as a Q-space.
- A finite family of Q-linearly independent rational cohomology classes remains independent after extension to every local field F. One can find a finite family of rational homology vectors distinguishing their independent evaluations.

Thus any nonzero class or arbitrarily large finite independent family can be studied with rational cocycles simultaneously at every local place, not merely with complex coefficients. This does not use finite generation.

## 2. Affine graph closure theorem, including simultaneous independent cocycles

Proposition. Fix j≥1 and a finite family of cocycles c₁,...,c_r:H→S_j(Q) with linearly independent classes in H¹(H,S_j(Q)). For every local field F∈{R,Q_p}, let W=S_j(F)^r and consider the graph homomorphism
h ↦ ((c₁(h),...,c_r(h)),h) ∈ A(F)=W⋊SL₂(F).
Its image is dense in A(F), not merely Zariski dense.

Proof.

**(a) Algebraic density.** By §1 the classes remain independent over F. Let L be the Zariski closure of this graph in the algebraic semidirect product A over F. Projection onto SL₂ is algebraically surjective since H is dense. Its kernel is an algebraic subgroup of the additive W; in characteristic zero it is a vector subspace, invariant under SL₂. As S_j is absolutely irreducible and End_SL₂(S_j)=F, every invariant subspace of the isotypic module W is S_j⊗U for a subspace U≤F^r.

If the kernel is proper, choose a nonzero linear functional α on F^r annihilating U. Project to S_j⋊SL₂ by α on the vector coordinate. The algebraic image of L is closed (image of an algebraic group homomorphism) and projects isomorphically onto SL₂, since its kernel is now trivial. It is therefore the graph of an algebraic cocycle. Every such algebraic cocycle is a coboundary by complete reducibility of finite-dimensional algebraic SL₂ representations (split the associated extension of 1 by S_j). Restricting to H, the corresponding nonzero linear combination of the c_i is a coboundary, a contradiction. Thus L=A.

**(b) Nondiscreteness of the graph.** At the real place use the classical Auslander projection theorem in the exact form [Benoist–Miquel, Arithmeticity of discrete subgroups containing horospherical lattices, Proposition 4.17](https://arxiv.org/pdf/1805.00045): if a real algebraic group is a semidirect product of a semisimple Lie group and a normal unipotent group, the projection of any Zariski-dense discrete subgroup onto the semisimple factor is discrete. Here step (a) verifies Zariski density and projection H is dense in SL₂(R), so the graph is not discrete. This proposition does **not** require a lattice or a unipotent element in H.

At a finite place p, let K be a compact open subgroup of SL₂(Q_p). Since H is dense, H∩K contains an infinite-order element h: finite-order rational special-linear matrices have traces only in {-2,-1,0,1,2}, whereas trace varies on an open p-adic subgroup. Let (w,h) be its graph image. Its powers are relatively compact: the linear powers h^n are bounded in K, and the vector coordinate of a positive power is Σ_{k=0}^{n−1} h^k w, bounded uniformly in n by the ultrametric inequality because the compact group K acts boundedly on W. Negative powers obey the same bound. A discrete subgroup has finite intersection with a compact set, contradicting infinite order of (w,h). Thus the graph is nondiscrete.

The same argument applies after replacing W by any nonzero SL₂-invariant quotient (provided the resulting graph is algebraically dense; step (a) ensures every such quotient graph is dense algebraically).

**(c) Topological closure.** Let C be the closure of the graph in A(F) and I its Lie algebra. By the closed-subgroup theorem in real or p-adic Lie groups, C is a Lie subgroup, and step (b) implies I≠0. Its Lie algebra is invariant under the graph's adjoint action because C is a subgroup; the stabilizer of a vector subspace of the ambient Lie algebra is algebraic, so algebraic density from (a) makes I an ideal of Lie(A)=W⋊sl₂.

Every nonzero ideal here meets W nontrivially: if its projection to the simple Lie algebra sl₂ is zero, it is a nonzero subspace of W; otherwise that projection is all sl₂ and bracketing with W gives all [sl₂,W]=W. Set W'=I∩W, a nonzero SL₂-submodule. Let N=C∩W(F), the additive kernel of the projected closure. By the Lie subgroup intersection theorem, Lie(N)=W'. Also N is invariant under all SL₂(F): it is normalized by the graph's dense projection H and is closed.

Over R, the additive identity component of N is exactly W'(R). Over Q_p, N∩W'(Q_p) contains an open ball in W' by the additive Lie subgroup description. It contains all of W': for each nonzero diagonal weight subspace of W', that ball contains a small p-adic ball in the weight subspace; applying arbitrary positive and negative powers of diag(p,p^{-1}) expands these to its full weight space. The SL₂(F)-span of all nonzero weight spaces is W', since W' is a sum of copies of the nontrivial irreducible S_j. Thus W'(F)⊂N also over Q_p.

In either case N/W'(F) is a closed discrete additive subgroup of W/W'. Over Q_p a nonzero additive vector has multiples p^n x→0, so a discrete additive subgroup is zero. Over R, any continuous orbit of the connected SL₂(R) in that discrete subgroup is a point, hence it consists of invariant vectors; W/W' has no trivial constituents, so it is zero. Therefore N=W'(F).

If W'≠W, quotient the affine group by W'(F). This is a closed normal vector subgroup contained in C, so the image C' is a closed subgroup and equals the closure of the quotient graph. Its intersection with the new vector subgroup is zero by the identification of N. The same ideal argument applied to the algebraically dense quotient graph says that any nonzero Lie algebra of C' must meet that vector subgroup nontrivially. Hence Lie(C')=0, so C' is discrete. But this contradicts step (b) applied to the quotient, whose projection is still H. Thus W'=W, C contains all W(F), and its projection is closed and dense in SL₂(F), hence equals SL₂(F). Therefore C=A(F).

This proves the proposition.

### Exact consequences

1. For a single rational cocycle into nontrivial S_j, being a coboundary is equivalent to being bounded on H∩K_p for **one** prime p with H dense and one compact open subgroup K_p. Coboundary implies boundedness by compactness of the local action. Nontrivial class implies the entire graph is dense, and its portion over K_p has dense vector coordinate in S_j(Q_p), hence unbounded. This is a strong exact sufficient criterion for H¹ vanishing if such boundedness can be established uniformly for all cocycles.
2. Every nontrivial rational extension class is maximally discontinuous at every local place: for every neighborhood U of the identity in SL₂(F), c(H∩U) is dense in the entire vector space. This holds simultaneously for every finite independent family. In particular no nontrivial rational cocycle extends continuously in any of the given local topologies.
3. This does not imply H¹=0. A graph of a cocycle is an abstract copy of H inside a larger affine group, and its topological density does not supply an actual nonidentity translation (the graph intersects the vector kernel trivially). Likewise, local density individually at each place does not imply simultaneous density in finite products without further argument. There is no asserted contradiction with the defining count of irreducibles, since these affine extensions are generally nonsemisimple.

## 3. H² obstruction in the finite-rank p-tree splitting case

For a fg torsion-free stage Γ≤SL₂(Q) dense at p, assume the stabilizers of vertices of its p-adic tree are finite-rank nonabelian free groups. The quotient graph is finite; edge inclusions are finite index. For any finite-dimensional Σ=S_j(C), j≥1, vertex and edge stabilizers have no invariant vectors: their closure contains compact open subgroups of SL₂(Q_p), hence are Zariski dense (rational polynomial equations extend to their local closure). By the tree-action cohomology exact sequence (Bass–Serre or Brown), H¹(Γ,Σ) is the kernel and H²(Γ,Σ) the cokernel of the map
⊕_vertices H¹(Γ_v,Σ) → ⊕_edges H¹(Γ_e,Σ),
and higher cohomology is zero. Each free-group term of rank r has dimension (r−1)dimΣ, since H⁰ vanishes and cd=1.

The Euler characteristic calculation in the preceding product-tree note (p+1 regular tree and finite-index ranks) gives χ(Γ)>0. Therefore
dim H²(Γ,Σ) − dim H¹(Γ,Σ) = (j+1) χ(Γ) > 0.
In particular **H² cannot vanish for any nontrivial symmetric-power coefficient** under these exact hypotheses, including the adjoint module S₂. One cannot hope to integrate first-order character deformations simply by invoking automatic H² vanishing on these hard finite-rank stage splittings. This does not apply when their stabilizers have infinite rank, nor imply H² of the full countable H is nonzero (restriction limits need not preserve these classes).

## 4. Primary-source audit of neighboring routes

- [Benoist–Miquel, Proposition 4.17](https://arxiv.org/pdf/1805.00045) supplies the exact Auslander projection theorem used above, with no lattice hypothesis. Their main horospherical arithmeticity theorem does require a lattice in a unipotent radical, so it does not apply to NIU.
- [Winkelmann, On discrete Zariski-dense subgroups of algebraic groups](https://arxiv.org/abs/alg-geom/9311004) characterizes existence of discrete Zariski-dense subgroups in algebraic groups over local fields. Its results do not assert rigidity or geometric origin for arbitrary dense split rational subgroups.
- [Garland/Borel–Serre cohomological theory of S-arithmetic groups](https://www.math.uni-bielefeld.de/lag/man/232.pdf) concerns arithmetic groups acting on their associated buildings with additional global lattice/finiteness structures; tree-product actions alone do not furnish those assumptions. The elementary H² computation above is instead valid for the indicated graph splitting without arithmeticity.
- The literature on rigidity and integrality of rank-two local systems (Corlette–Simpson, Loray–Pereira–Touzet) assumes a geometric source; it does not derive smooth or normal quasiprojective realizability from abstract uniqueness of irreducibles. Our previous resolution argument expands the class of permitted geometric sources but cannot establish the source for a general stage.
- The existence of dense nonsemisimple affine graphs is compatible with all prior category counterexamples. The useful new target for a vanishing proof is an independent reason that every rational cocycle must be bounded on a single compact-open preimage (or continuous in one local topology). No such reason was found in the full NIU hypotheses.

No unconditional H¹/H² vanishing theorem or theorem forcing geometric origin was found for arbitrary countable split rational NIU groups. The affine-density proposition and H² obstruction are new exact conditional information, not a resolution of Springer 19.79.
