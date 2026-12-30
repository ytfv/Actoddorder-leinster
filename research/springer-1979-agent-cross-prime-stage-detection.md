# Cross-prime finite-stage trace pinning and p-tree representation detection

Status: exact reductions of the cross-prime representation target and structural restriction on any p-dense finite stage. No cofinal bounded-degree exotic q-adic representation construction is established.

Use the actual hypothetical full-Springer rational H. Let p≠q and L be the p-open subgroup of H from the cross-prime investigation, and pick a fixed \(\ell\in L\) with \(v_q(\operatorname{tr}\ell)<0\) as established there. Fix d and a fixed nonidentity g∈H. The requested constructive target is: cofinally many finitely generated stages J containing g,ℓ have representations to GL_d(Q_q) under which g survives and all eigenvalues of ℓ are q-units.

## 1. A single trace inequality is enough, and exact finite-stage pinning

Let α,α⁻¹ be the eigenvalues of ℓ in an algebraic closure of Q_q, picking \(s=-v_q(\alpha)>0\). Since v_q(tr ℓ)<0 the two valuations differ and the ultrametric triangle equality gives \(s=-v_q(\operatorname{tr}\ell)\), a positive integer. Choose a fixed positive integer m with
\[
ms>\log_q d.
\]

**Claim.** For any finite-dimensional representation of H of dimension≤d over an algebraically closed characteristic-zero valued extension field of Q_q (valuation extends the q-adic one), if its semisimplification is nontrivial then
\[
v(\operatorname{tr}\rho(\ell^m))<0.
\]

Indeed full Springer uniqueness transfers to irreducible constituents over such a field. Each constituent descends to a countably generated characteristic-zero subfield of its entries with a finite Burnside spanning witness, hence embeds as a complex irreducible; uniqueness gives its characteristic polynomial and trace equalities to the corresponding rational symmetric power, and injectivity of the field embedding transfers those exact equalities back. No valued embedding into C is asserted or needed.

If r≥1 is the largest nontrivial symmetric-power exponent present and c its multiplicity, then 1≤c≤d. The semisimple trace of \(\ell^m\) includes the term \(c\alpha^{rm}\) of valuation \(-rms+v_q(c)\), with \(v_q(c)\le\log_q d<ms\). Every remaining summand has valuation at least \(-(r-1)ms\) before its integer multiplicity; integer multiplicities can only increase valuation. The unique smallest-valued term is therefore \(c\alpha^{rm}\), giving the strict negative valuation. Trace ignores extensions, so the claim follows.

If all composition factors are trivial, the representation image is conjugate to a group of upper triangular unipotent matrices, hence solvable; the perfect H has trivial image. Consequently
\[
\operatorname{tr}\rho(\ell^m)\text{ integral}\quad\Longrightarrow\quad\rho\text{ trivial}.
\]
Thus the original constructive target can be weakened to finding a fixed-degree representation of each cofinal stage with just one scalar trace \(\operatorname{tr}\rho(\ell^m)\in\mathbb Z_q\) and ρ(g)≠I. It is not necessary to bound the whole vertex subgroup or even all eigenvalues of ℓ.

The pinning is exact already on some finite stage, without asking g's image to be separated from identity in the q-adic topology. If counterexample representations existed on every cofinal fg stage in a countable exhaustion, take a nonprincipal ultrapower of Q_q and its valuation ring, or first of an algebraic closure with a valuation extension. The valuation-ring predicate transfers by coordinatewise definition; integral trace remains integral, while ρ(g)≠I at every coordinate remains exactly nonidentity in the ultraproduct. Eventual matrices define a representation of H in the same fixed dimension. Pass to an algebraic closure if necessary and extend the valuation; characteristic zero and restriction to the embedded Q hold. The preceding argument yields a contradiction. This establishes that for the fixed d,g,ℓ,m there is a finite stage beyond which every representation with integral trace of ℓ^m kills g, even if no uniform nonzero norm defect is prescribed. It is a single-trace version of the prior q-unit pinning, not a construction of its forbidden representations.

## 2. Compactness on an entire p-open vertex is much stronger than one unit-spectrum element

Let J≤SL₂(Q) be p-dense, no Springer hypothesis, and let \(A=J\cap\mathrm{SL}_2(\mathbb Z_p)\). For q≠p, any representation \(\rho:J\to\mathrm{GL}_d(\mathbb Q_q)\) bounded on A is bounded on J.

Proof. Set \(G_p=\mathrm{SL}_2(\mathbb Q_p)\), D equal to the topological closure of ρ(J) in GL_d(Q_q), and C the closure of the graph inside \(G_p\times D\). Projection C→G_p is surjective: over the compact open K_p, density of A in K_p and compactness of ρ(A)'s closure give convergent graph subsequences, so every element of K_p is in the projection. For an arbitrary p-element choose a J-element with the same left K_p coset and multiply. The kernel is \(\{1\}\times N\) for a compact subgroup N (every graph element over identity is a limit of graph points over K_p, whose q-images are relatively compact). N is normalized by ρ(J) and thus normal in D.

The continuous surjection C→G_p is open by the locally compact open-mapping theorem (C is second countable and σ-compact); therefore the map induced by its q-projection modulo N defines a continuous homomorphism
\[
G_p=C/N\longrightarrow D/N.
\]
The latter is locally pro-q: D is a closed subgroup of GL_d(Q_q), intersect a small principal pro-q subgroup and pass to its open compact quotient modulo N. This argument requires no algebraic representation continuity at the initial J level.

Any continuous homomorphism \(G_p\to D/N\) is trivial for p≠q. Restrict to a compact open pro-p subgroup of G_p and take the preimage of an open compact pro-q subgroup of D/N. The intersection is an open pro-p subgroup whose continuous image lies in a pro-q group and is therefore trivial. Thus the kernel is open normal. SL₂(Q_p) has no proper open normal subgroup (projective topological simplicity, and SL₂(Q_p) itself is perfect). Hence the map is trivial. In particular ρ(J)⊂N, proving global boundedness. QED.

Consequently a q-adic representation built by gluing bounded vertex-group representations along the p-tree is automatically globally compact. It then yields finite quotient detections by congruence reductions (after conjugating a compact matrix group into GL_d(Z_q)). This is not inherently impossible for fg J (it is residually finite), but bounded degree uniformly in J is the missing difficulty. A target using only integral trace of a fixed ℓ^m avoids this unnecessary global compactness requirement.

## 3. Exact algebraic detection on every p-open subgroup of a p-dense stage, without Springer

For p-dense J, its action on the p-tree has the usual single edge quotient (type-preserving SL₂ action; J meets every relevant open coset). Thus
\[
J=A*_C B
\]
with A/B the two adjacent vertex stabilizers and C their common edge stabilizer, finite index in both. Let π be **any** finite-dimensional representation of J over an algebraically closed field of characteristic zero. Then
\[
\overline{\pi(A)}^{\,\mathrm{Zar}}=
\overline{\pi(B)}^{\,\mathrm{Zar}}=
\overline{\pi(C)}^{\,\mathrm{Zar}}=
\overline{\pi(J)}^{\,\mathrm{Zar}}.
\]

Proof. The first three closures share the same identity component R because C has finite index in A,B. This connected subgroup is normalized by their images and hence by the closure of π(J). Pass to the algebraic quotient of this closure by R. Images A',B',C' there are finite groups with C'≤A',B'. The vertex maps agree on the edge, so the Bass–Serre universal property gives a surjection of J onto the **abstract** finite-group amalgam \(A' *_{C'} B'\): each vertex maps surjectively onto its image, which is considered as a vertex in the abstract amalgam rather than merely in the matrix quotient.

If C' is a proper subgroup of either vertex, this abstract amalgam has a finite quotient preserving the vertex groups and the edge indices. Explicitly choose a common finite set supporting a number of copies of the regular left actions of A' and B' (take a common multiple of their orders). Restricted to C' both are disjoint unions of the same number of free regular C'-orbits, so identify their sets by a C'-equivariant bijection. The resulting faithful vertex permutation actions agree on C' and glue to a finite permutation representation, where the proper edge index remains proper in that vertex.

But every p-open subgroup of p-dense J, in particular C, is profinitely dense in J: for any finite quotient π₀ of J, the kernel is finite index and its p-closure is a finite-index closed subgroup of G_p, hence G_p; every kernel coset meets every p-open subgroup. Thus π₀(C)=π₀(J), contradiction. It follows A'=B'=C'. The whole image modulo R is generated by this same finite group; its Zariski closure is finite, so the identity component of the original full closure is R. Each of the three vertex/edge closures contains R and has exactly the same component group as the full closure, hence is equal to it. QED.

The same equality holds for any deep compact-open subgroup \(J\cap U_p\) contained in a vertex stabilizer: finite index in the vertex gives the same identity component R, and the finite component group of the full closure is detected by its profinite density. For a general p-open subgroup containing such a deep vertex subgroup the equality follows by inclusion.

In particular irreducibility, intertwining maps, and all algebraic invariant subspaces of **any** stage representation are already detected on a deep p-open subgroup. This is an extension to fg stages of the earlier all-representation commensurated-closure theorem for full Springer H; here the proof uses the actual one-edge amalgam and profinite density, not uniqueness of irreducibles.

## 4. Consequence for q-adic representation construction attempts

The classical algebraic bending idea is to choose matching vertex representations on C and conjugate one vertex by a matrix centralizing the common edge image. Section 3 shows that for an actual representation of the p-dense J the centralizer of the edge image equals the centralizer of each vertex image, so this bending cannot create a new representation. This includes disconnected algebraic images: one cannot simply exploit a finite component on an edge whose vertex component group is larger, since such a finite amalgam quotient would violate profinite density.

It does **not** show that all possible matching representations are conjugate to the defining rational one. Their connected algebraic closure and detailed character on L may differ. Nor does the theorem make a single element of L compact in any of those representations. It narrows the target to genuinely different matching vertex data (or a different non-tree construction), rather than a classical centralizer bend of an existing representation.

No cofinal construction of fixed-degree representations with the single integral trace of §1 has been achieved. Finite quotient representations with dimension growing with stage, field embeddings of the rational inclusion, and compactness of the p-open core alone do not meet this requirement. The Springer gap remains unresolved.
