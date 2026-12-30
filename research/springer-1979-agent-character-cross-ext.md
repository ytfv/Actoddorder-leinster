# Bidirectional Ext deformation criterion in bounded higher dimension

## Why nonsplit extensions alone are insufficient

The abstract group G=Q²⋊SL₂(Q) has the same irreducible finite-dimensional complex representations as SL₂(Q) (pullback), while it has a nonzero affine cocycle in H¹(G,V), V the natural module. Indeed a finite-dimensional irreducible representation restricted to the abelian normal Q² has finitely many joint generalized characters. The SL₂(Q)-action permutes these; no finite quotient of SL₂(Q) implies each is invariant. Since [SL₂(Q),Q²]=Q², invariant characters are trivial. Q² therefore acts unipotently with common nonzero fixed space, which is G-invariant by normality; irreducibility makes the entire action trivial. The affine cocycle (v,g)↦v is non-coboundary since translations act trivially on the coefficient module.

This example is not a faithful rank-two rational image, but proves that the all-dimensional uniqueness hypothesis alone does not convert Ext into trace variation. A unipotent radical of a proalgebraic completion can encode many extensions without new simple representations.

## Exact sufficient condition using opposite Ext classes

Let K be a finitely generated rational stage and F≤K a fixed Zariski-dense core. Let A=1, B=Sym^r(V), r≥1, distinct irreducibles on F, and ρ=A⊕B. Suppose c∈H¹(K,B) restricts nontrivially to H¹(F,B). Self-duality of B supplies an opposite nonzero class d∈H¹(K,B*) with nonzero restriction. Via the offdiagonal summands Hom(A,B), Hom(B,A) of Endρ these give a first-order deformation of ρ.

If H²(K,Endρ)=0, standard obstruction recursion integrates this cocycle to a formal representation ρ_t over C[[t]]: at successive orders, the multiplicative defect is a 2-cocycle in the adjoint coefficient module, and a 1-cochain correction kills it when H²=0. More generally it suffices that this particular bidirectional first-order direction integrates.

The generic representation is absolutely irreducible already on F. Otherwise, over an algebraic closure of C((t)) choose a proper F-invariant subspace. After a finite ramified extension of the DVR (t=s^m up to a unit), properness of the Grassmannian extends it to the special fiber. Since A and B are distinct simple F-modules, its specialization is either A or B. In the corresponding Grassmannian chart the subspace is the graph of a map f(s) from that summand to the other, with f(0)=0. At powers below m, invariance says successively that the coefficients of f intertwine the distinct simple modules; all vanish. At order m, the invariance equation states that the offdiagonal cocycle in the relevant direction is a coboundary. This contradicts its nonzero restriction to F.

The character of this absolutely irreducible generic core representation cannot equal the prescribed Sym^{r+1}(V) character: specializing t→0 would equate that irreducible character with the distinct sum 1+Sym^r(V). Therefore the formal deformation yields an actual complex representation with exceptional core character (take an algebraic point off the finite prohibited character loci, or embed the countable coefficient field into C after retaining the nonvanishing witnesses).

This gives a bounded dimension r+2 contradiction to finite-stage Springer contraction if such a class and integration exist in arbitrarily large stages, with fixed r and fixed F.

### Smaller obstruction module for even r

For even r≥2, B carries an invariant nondegenerate symmetric form β. W=1⊕B with form 1⊕β is orthogonal. The offdiagonal element
[
 X_b=\begin{pmatrix}0&-β(b,\cdot)\\ b&0\end{pmatrix}
]
embeds B as a submodule of so(W). The cocycle c therefore yields both opposite Ext classes while preserving the orthogonal form. Vanishing of H²(K,so(W)) suffices for formal integration within SO(W), by the same obstruction recursion using exponentials and BCH in its Lie algebra. Generic irreducibility on F follows as above.

Here so(W)≅B⊕Λ²B, and Λ² Sym^r(V) decomposes as Sym^{2r-2}(V)⊕Sym^{2r-6}(V)⊕...⊕Sym²(V) for even r. Thus neither untwisted H² nor the top Sym^{2r} obstruction is required. This can be sharper for square-complex cohomology.

## Exact square-cocycle integration, and why its simplest case vanishes

In the torsionfree two-tree discrete branch, take the quotient square complex X=(T_p×T_q)/K. A flat assignment of representation matrices to oriented edges encodes ρ. If a Lie-algebra 1-cocycle c vanishes on every vertical edge, modify each horizontal edge matrix M_e to exp(t c_e)M_e and leave vertical matrices unchanged (reverse edges determined by inverse). For each square, the cocycle equation says precisely that the two opposite horizontal Lie-algebra variations are conjugate via the unchanged vertical holonomy (with the appropriate orientation). Exponentiation preserves this relation, so every square remains exactly flat for all t. The same works after gauge transformation if c restricts to coboundaries on the vertical components.

But in the genuine minimal product-only discrete branch, the vertical components correspond to vertex stabilizers in the p-tree splitting. Edge stabilizers are Zariski-dense. The Bass–Serre Mayer–Vietoris sequence has
[
 \prod_e H^0(K_e,B)\longrightarrow H^1(K,B)\longrightarrow\prod_v H^1(K_v,B).
]
For nontrivial B=Sym^r(V), the left term vanishes by Zariski density; hence a class coboundary on all vertical components must itself vanish. Therefore the easiest exactly integrable one-direction cocycles do not provide the desired nonzero c. A useful cocycle must couple both tree directions.

Likewise the canonical tree-action cocycle in a finitely supported edge permutation module cannot be projected equivariantly to B, since Hom_K(C[oriented edges],B)=∏_e B^{K_e}=0.

No nonzero cross-Ext class on a fixed core with the required formal integrability or vanishing twisted H² has been established for actual rational product-only discrete stages. This remains the substantive gap.
