# Virtual compact intersection module: invariant duals, finite quotients, and genus under commensuration

Let H≤SL2(Q) be as in the Springer reduction and A≤H a real-discrete Zariski-dense commensurated core of infinite covolume. Assume H is perfect and, where stated, has the full Springer irreducible uniqueness property. Pass to a torsionfree finite-index subgroup A₀ of the projective A (existence for rational Fuchsian groups explained in the previous Green-character note); H still commensurates it. All surfaces S_B=B\H² below, B≤A₀ finite index, are orientable and noncompact.

## 1. Canonical normalized virtual intersection form

Define
```
W = colim_{B≤_f A₀} H_c¹(S_B,R)
```
using pullback along finite-sheeted covers. These pullbacks are injective: the ordinary cover transfer (sum over local sheets) composed with pullback is multiplication by the degree. W carries an H action: conjugation gives isometries to the hBh^-1 quotient, and restriction to a common finite-index core of A₀ gives a well-defined virtual class.

For two classes represented on the same S_B, put
```
Ω(α,β)= [A₀:B]^-1 ∫_{S_B} α∧β .
```
It is independent of finite-index refinement because pullback multiplies the integral by the cover degree. Let C=A₀∩hA₀h^-1. A direct index computation gives
```
Ω(hα,hβ)=Δ(h) Ω(α,β),   
Δ(h)=[hA₀h^-1:C]/[A₀:C].
```
The commensuration index modulus Δ:H→Q_{>0} is multiplicative (compare each index on a common finite-index subgroup for a product of two commensurations). Since H perfect, Δ=1. Thus Ω is an H-invariant alternating form, without needing any invariant finite measure on the quotient surfaces.

Let V=colim H¹(S_B,R)=colim Hom(B,R) (ordinary/virtual real characters) by restriction. The natural map j:W→V has kernel exactly rad Ω. Indeed if an ordinary class vanishes, pairing against every compactly supported class vanishes by Stokes; conversely a nonzero ordinary class pairs nontrivially with some compactly supported class on the same surface by orientable surface Poincaré duality H_c¹≅H_1 and universal coefficient theorem H¹≅Hom(H_1,R). Refinement does not kill a nonzero ordinary class because real characters restrict injectively to finite-index subgroups. Consequently
```
U=W/rad Ω ≅ j(W) ⊂ V
```
is a weak symplectic H-module. It has infinite symplectic rank: finite-index surfaces have arbitrarily large embedded compact genus, by the Hall virtual-retract construction and explicit high-genus covers from the previous note. Their compact homology handles have nondegenerate intersection matrices of unbounded size, preserved under normalized pullback.

This is *weak* symplectic: the bilinear form injects U into its algebraic dual but need not be onto, so absence of fixed vectors alone would not rule out finite-dimensional quotients. The following handles invariant functionals directly.

## 2. Exact normalized transfer computes A₀ coinvariants

Let tr_{B→A₀}:H_c¹(S_B)→H_c¹(S_A₀) denote transfer (sum over sheets), and define
```
P([α]_B)=[A₀:B]^-1 tr_{B→A₀} α.
```
This is independent of refinement, and is A₀-invariant. It is the identity on the A₀ stage. In fact
```
W_{A₀} := W/span{a w−w:a∈A₀,w∈W}  ≅ H_c¹(S_A₀,R)
```
via P. Proof: refine a class to a finite-index normal core C◁A₀. The finite group A₀/C acts by deck transformations on that stage, and the average of these translates is precisely the pullback of the normalized transfer P. Thus w−P(w) is in the indicated difference-span; conversely every difference is killed by P. This also shows every vector of W has finite A₀ orbit and is fixed by some finite-index subgroup.

Moreover P sends rad Ω to the radical of the intersection form on H_c¹(S_A₀): transfer commutes with the ordinary cohomology map, and the ordinary image of a virtual radical class is zero. Conversely every radical on the base pulls into the virtual radical. Therefore
```
U_{A₀} ≅ H_c¹(S_A₀,R)/rad(intersection).
```
If S_A₀ has finite topological genus g, the latter has dimension 2g, as intersection of compact cycles sees exactly the handle homology and kills separating/end cycles. But this is only an A₀-coinvariant quotient, **not an H-equivariant quotient**, since A₀ is merely commensurated. The compressed maps P h ι_A form Hecke correspondences after double-coset averaging; they do not generally satisfy group multiplication. A finite-dimensional spherical compact-fixed subspace can belong to an infinite-dimensional H representation. Thus finite genus supplies no finite-dimensional H quotient by this operation.

## 3. Invariant functionals correspond to invariant virtual real characters

An H-invariant linear functional L on W factors via P through H_c¹(S_A₀). By the Poincaré-dual pairing, there is a unique c∈H¹(S_A₀,R)=Hom(A₀,R) representing it:
```
L([α]_B) = [A₀:B]^-1 ∫_{S_B} α∧res_B c .       (1)
```
Here duality with transfer follows from summing over sheets: integrating tr α against c equals integrating α against the pullback of c.

For any h∈H choose a finite-index core C≤A₀∩h^-1 A₀ h so both C and hCh^-1 lie in A₀. Since Δ(h)=1 their indices in A₀ are equal. Invariance L(hα)=L(α) applied to arbitrary α∈H_c¹(S_C) and formula (1) give
```
∫_{S_C} α∧(h^*res_{hCh^-1}c−res_C c)=0 .
```
Duality against all compact classes implies equality of the ordinary classes in parentheses. Thus c is an H-invariant virtual real character.

Conversely an H-invariant virtual real character admits a representative c on A₀: choose a normal finite-index core C₀ on which it is defined, and virtual A₀ invariance plus injectivity of restriction of real characters give exact conjugation invariance on C₀. Then finite-index transfer/averaging extends uniquely to a character of A₀ (equivalently H¹(A₀,R)≅H¹(C₀,R)^{A₀/C₀}; this follows by the usual transfer with finite quotient and characteristic zero). Formula (1) is then well-defined and H-invariant by virtual invariance and equal commensuration indices.

Therefore
```
(W^*)^H ≅ (V)^H
```
as real vector spaces, where W^* is the full algebraic dual and V the virtual real-character space, not just the symplectically represented part of W^*. This specifically addresses the invariant-functional question missed by the weak symplectic pairing alone.

**Conditional consequence using the earlier invariant-character exclusion.** If the previously established no-nontrivial-H-invariant-virtual-real-character result applies to this core (as assumed in the current Springer research branch), then W and U have no nonzero H-invariant linear functionals. In particular they have no nonzero trivial finite-dimensional quotients.

In fact under full Springer uniqueness they have **no nonzero finite-dimensional H quotient at all**: choose finitely many classes whose quotient images span. They are fixed by a common finite-index B≤A₀, hence the kernel of the finite-dimensional representation contains Zariski-dense B. Over C every nontrivial irreducible constituent would have to be a positive-degree symmetric power of the standard rational inclusion (the unique irreducible in its dimension); such a representation is nontrivial on B, contradiction. All constituents are trivial. The image is therefore upper unitriangular in a composition-series basis, and H perfect forces that solvable image trivial. The quotient is a trivial representation, already excluded by the invariant-functional implication. This remains conditional on the prior invariant-character exclusion; the proof here supplies the exact dual reduction, not an independent extension theorem for virtual characters.

The same local-finiteness argument shows that, given the invariant-character exclusion, no finite-dimensional H-invariant subspace of the Green derivative span inside V can be nonzero: each derivative vector is defined on a finite-index core and hence has finite A₀ orbit; the argument above forces the action on a finite-dimensional span trivial, making each vector invariant. Infinite-rank Green-character transfer thus cannot hide a nontrivial finite-dimensional representation by simply taking canonical intersection quotients.

## 4. Finite genus is not a virtual topological invariant: explicit cusp-free first-kind example

This example is a caution about topology of finite covers, not a dense-commensurator or rational Springer candidate.

Construct a planar hyperbolic surface S by gluing isometric pairs of pants with all geodesic boundary lengths equal to 1 along the edges of an infinite trivalent tree. Every cuff is glued to another cuff, no funnels or cusp pants are attached. The surface is complete: uniform positive embedded collar widths ensure that paths crossing infinitely many cuffs have infinite length; finite unions of pants are compact. Every compact subsurface lies in a finite tree of pants and has genus zero. The metric has uniform local injectivity lower bound (standard fixed cuff collars and the compact interior of one fixed pant), hence no cusp ends/parabolics. Each geodesic pant lies in the convex core (lift it to the convex domain bounded by its boundary axes; its free subgroup has that pant as convex core), so the convex core of the whole surface is all of S. Thus the uniformizing Fuchsian group is of first kind and cusp-free.

Choose infinitely many separated edges e_n in disjoint subtrees branching off a fixed ray. For each e_n, declare its own edge even (0 mod 2), and choose at each of its two endpoints the other two branches to extend along disjoint infinite rays. Their union at an endpoint is a bi-infinite path; declare each edge of these paths odd. Choose the e_n/subtrees and rays disjoint so paths never meet another designated pair. Set all remaining edges even. At each pant vertex exactly zero or two cuffs are odd, so the boundary relation of that pair of pants is satisfied in Z/2. Because the dual graph is a tree, these pants characters glue to a global character π1(S)→Z/2; it is nontrivial.

Let S' be its connected double cover. Each compact four-holed sphere consisting of the two pants joined across e_n has all four *exterior* cuffs odd. Its lifted cover is connected, degree two, with four boundary components (one double cover of each odd cuff). The Euler characteristic is −4, so the lifted core has genus one. Infinitely many of these lifted cores have disjoint interiors, yielding infinite genus of S'. The two Fuchsian groups are commensurable (indeed index two), while the base has genus zero and the cover infinite genus. First-kind and absence of parabolics persist under finite-index passage.

Hence even the dichotomy finite/infinite genus is not a commensuration invariant among cusp-free first-kind Fuchsian groups. This does not disprove a stronger theorem that a real-discrete infinite group with dense commensurator must have infinite genus in the NIU branch (that would require an argument using dense commensuration, not just invariance under finite covers); no such theorem is established here. The virtual symplectic quotient from §1 correctly uses *all finite covers* and avoids assuming genus invariance.

## 5. Why the Hilbert/Hodge route still lacks continuity

One can put normalized L² norms on suitable harmonic compact-intersection forms over finite covers, dividing squared norm by [A₀:B]. Pullback scales by the cover degree; h scales by Δ(h)=1, so inductive-limit completion carries an isometric H action. But continuity in the dense real topology is not automatic. For h_n→1 real, pullbacks converge on fixed compact subsets of H², whereas normalized norms/matrix coefficients on S_C, C=B∩hBh^-1, are averages over [B:C] fundamental-domain translates. These representatives may go arbitrarily far, and b^-1 h_n b need not approach identity uniformly. This is precisely the uncontrolled Hecke-coset escape issue. No norm-continuity or finite-dimensional quotient follows from this completion.

## 6. Fixed compact-core embeddings cannot exploit real density

In the actual exterior-compact realization A=H∩K_out, take any finitely generated Zariski-dense B₀≤A (for example the group of an embedded negative-Euler compact core). Its exterior finite-adelic closure is open in K_out by strong approximation for simply connected SL2: it contains full K_q at all good exterior primes and a congruence-open subgroup at each of finitely many exceptional primes.

If h∈H satisfies hB₀h^-1≤A, then the exterior coset h_out^-1 K_out is fixed by B₀. At every good prime, full K_q fixes only the standard vertex of the type-preserving tree orbit. At an exceptional prime, any congruence-open subgroup of K_q fixes only a finite set of vertices: it contains K_q(q^n), normal in K_q; a vertex of Cartan exponent k can be moved by conjugating a root element E(q^n) once 2k>n (root parameter becomes nonintegral through the diagonal conjugation). Thus its fixed vertices lie in a fixed finite ball. Consequently there are only finitely many exterior right cosets fixed by B₀; h_out lies in finitely many left K_out cosets. Intersect H, giving finitely many left A cosets Ah_i, whose real projections form a discrete set because A is real-discrete.

So real density of the commensurator cannot be used to move one fixed embedded compact genus core (or other fixed ZD finite core) into A along arbitrarily small or generic real changes. The allowed actual embeddings are discrete; commensuration can instead move progressively smaller finite-index cores. This is another exact obstruction to proving infinite genus of the original surface from density by direct core relocation.
