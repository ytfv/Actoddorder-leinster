# Length-based compact characters and local frame transport obstructions

2026-12-30. Follow-up to the fixed-cylinder criterion d452bb5. These are exact obstructions to several natural compact-representation construction methods that use local tree length, congruence-local trace data, or locally equivariant edge transport. They do not exclude all compact representations of the residual free group, especially discontinuous ones using the complete rational marked trace function.

Let H be a hypothetical faithful rational NIU Springer group in the finite-adelically-discrete branch, S its minimal infinite denominator support, A=H_S. Then A is Zariski dense and discrete in each p∈S. Work on a torsionfree finite-index subgroup A₀≤A (available for the rational virtually free tree group), or any finite-index subgroup of it. Every nonidentity element of A₀ is hyperbolic at every inside prime: a cyclic subgroup with bounded p-powers would intersect the discrete A in a finite group. Write L(a)=(ℓ_p(a))_(p∈S), the vector of positive tree translation lengths for a≠1. For rational semisimple a with p-unbounded powers, ℓ_p(a)=2log_p|tr(a)|_p, so L(a) specifies exactly the denominator of its rational trace (integral outside S).

Because A₀ is free, every projective compact representation τ:A₀→SO₃ lifts to SU₂ by choosing lifts of free basis images. Define α(a)=|tr(tildeτ(a))|, independent of these signs. A genuine SU₂ character can also be treated without absolute values, but the absolute-value formulation below directly addresses the projective target.

## 1. Simultaneous disjoint axes for a conjugate

Fix a∈A₀ nonidentity. There is c∈A₀ having no common fixed endpoint with a at any p∈S. Indeed each local eigenline of a is defined over an algebraic extension of Q of degree ≤2 (a split p-adic semisimple matrix); the condition that a rational c preserve one of these finitely many lines is a proper algebraic condition over Qbar. Zariski density of A₀ excludes their finite union. Choose c also nonidentity. It is hyperbolic in every inside tree.

For sufficiently large N, b=c^N a c⁻N has axis disjoint from a's axis in **every** inside tree: both endpoints of b tend to the attracting endpoint of c, which lies in a boundary half-tree off a's axis; eventually their joining line lies entirely in that half-tree. There are only finitely many p∈S. Let d_p be the positive separation of the two axes. For all n,m≥1 the elementary tree axis product rule gives

**ℓ_p(a^n b^m)=ℓ_p(a^n b^(-m))=(n+m)ℓ_p(a)+2d_p**, for every p∈S.

This argument also works inside any finite-index normal congruence subgroup of A₀, which remains Zariski dense.

## 2. No dense compact character depending only on L(a) (or trace denominator)

Suppose α(a) depends only on L(a). Take a,b as in §1, and write tr tildeτ(a)=2cosθ. Since b is conjugate to a in A₀, the chosen lift has the same trace. The Fricke trace identity gives

tr tildeτ(a^n b^m)+tr tildeτ(a^n b⁻m)=4cos(nθ)cos(mθ).

Both summands have the same absolute value by the equal tree length vectors. When the right side is nonzero they have the same sign; hence this common absolute value equals 2|cos(nθ)cos(mθ)|.

Compare (n,m)=(k,k) and (k−1,k+1). The length vectors of all four corresponding products agree. Whenever the three involved cosines are nonzero, the comparison therefore gives

|cos((k−1)θ)cos((k+1)θ)|=cos²(kθ).

By the elementary trigonometric identity, the left side is |cos²(kθ)−sin²θ|. Hence sin²θ=0 or sin²θ=2cos²(kθ). If cosθ≠0, choose arbitrarily large integers k with kθ→0 mod 2π (elementary circle recurrence). For large such k, all three cosines are nonzero and 2cos²(kθ)>1, so the second alternative is impossible. Thus θ∈πZ. The only remaining possibility is cosθ=0.

Consequently every image τ(a) is identity (θ∈πZ) or a half-turn (cosθ=0). As all nonidentity elements of A₀ are infinite-order, the image group has exponent dividing two. Any such group is abelian; in SO₃ it is finite of order at most four (commuting distinct half-turns have orthogonal axes, producing a Klein four group). This proves

**no dense projective compact character on A₀ can depend only on simultaneous inside translation length, or only on the denominator of the rational trace.**

For a signed SU₂ trace depending only on L, one gets the stronger central-image conclusion immediately by comparing (n,m)=(1,3),(2,2): cosθ cos3θ=cos²2θ forces cos2θ=1. We used the absolute-value argument to cover the actual projective target.

This result requires neither invariant virtual compatibility nor representation uniqueness. A tree-length-only rotation prescription is intrinsically inconsistent with the exact Fricke product relation.

## 3. Robust obstruction with complementary congruence trace data

A similar theorem holds if the compact character is allowed to see complementary trace residues, provided the dependence is uniformly controlled across inside length patterns. Suppose τ:A₀→SO₃ and its absolute trace character α has this property:

For every ε>0 there exists an integer M supported outside S such that for all g,g'∈A₀,

L(g)=L(g'),  tr(g)≡tr(g') mod M in Z[1/S]

imply |α(g)−α(g')|≤ε.

This includes a character determined by L together with any fixed finite collection of outside congruence residue data of the rational trace. It also includes uniformly equicontinuous dependence on the full complementary trace argument for all L. It does **not** follow from separate continuity at each length if its modulus deteriorates with length.

Assume τ dense. Choose ε≤1/10 and M as above. Let C=A₀∩ker(mod M) be the normal finite-index congruence subgroup. Since SO₃ is connected and τ dense, τ(C) is also dense (closure is a finite-index closed subgroup). Choose a∈C with SU₂ eigen-angle θ satisfying cos²θ∈[0.4,0.6] (indeed choose an interior interval near π/4). It is nonidentity, hence infinite-order in A₀. Use §1 within C to choose b conjugate to a in C with axes disjoint at all inside p.

Choose integers k→∞ with kθ→0 mod 2π. The products

a^k b^k, a^k b⁻k,
a^(k−1)b^(k+1), a^(k−1)b^(-(k+1))

all lie in C, have trace congruent to 2 modulo M, and have the identical vector of inside lengths (2k)L(a)+2d. For the first pair, Fricke says the sum of their two signed lifted compact traces is 4cos²(kθ)→4. Both signed traces are ≤2, so for large k both are close to +2 (hence abs close to 2). The uniform property makes the absolute traces of the second pair within ε of these; for sufficiently large k both absolute traces are at least 1.8.

But the sum of the second signed pair, again by Fricke, is

4cos((k−1)θ)cos((k+1)θ)→4cos²θ∈[1.6,2.4].

A sum of two signed numbers with absolute values in [1.8,2] is either of magnitude at most 0.2 (opposite signs) or of magnitude at least 3.6 (same signs). Contradiction.

Thus **no dense compact projective representation has uniform complementary congruence-local trace dependence at fixed inside lengths**. This robust variant rules out prescriptions using L plus finitely many outside trace residues, not just L alone. It leaves complete rational marked-trace dependence and nonuniform/discontinuous complementary dependence entirely open.

For completeness, ordinary trace continuity at identity in a local factor where A is dense is also an obstruction: if α(a)=F(tr a) with F continuous at 2 in that local topology and F(2)=2, then a→I implies τ(a)→I (absolute SU₂ trace tending 2 means projective image tending identity). Thus τ is continuous for that local topology. At an outside prime where A is dense in SL₂(Z_q), it extends to that compact profinite group, whose image in the compact Lie SO₃ is finite. If A is real dense and F real-continuous at 2, τ extends to SL₂(R), whose continuous compact Lie images are trivial (noncompact simple real Lie algebra cannot inject into so₃; or contractible root parameters plus conjugacy). The same profinite argument works for continuity along all complementary compact factors jointly. None of these topology arguments applies to merely p-discrete inside S or a discontinuous full rational trace assignment.

## 4. Locally equivariant edge-frame transport cannot supply the representation

Consider the usual local Bruhat–Tits edge joining lattices

L₀=Z_p e₁⊕Z_p e₂,  L₁=Z_p e₁⊕p Z_p e₂.

Their common stabilizer I (Iwahori) consists of integral determinant-one matrices with lower-left c∈pZ_p. The link of a vertex corresponds to P¹(F_p) of its reduced lattice. On the L₀-link reduction is upper triangular [[a,b],[0,d]], whereas in the basis e₁,p e₂ it is lower triangular [[a,0],[c/p,d]] on the L₁-link. In particular E(1)∈I acts nontrivially on the L₀-link but identically on the L₁-link; F(p) gives the reverse. Even deleting the distinguished neighbor does not help: E(1) acts nontrivially (as translations) on the p remaining neighbors of L₀ and trivially on those of L₁.

Hence there is **no I-equivariant bijection transporting the two local link sets across the edge**, even with the distinguished edge removed. If H is p-dense, H∩I is dense in this open compact, and the finite link action is continuous; it has the same joint finite permutation image as I. Therefore no H-locally-equivariant finite link-frame transport of this type exists either. An arbitrary frame transport chosen only A-equivariantly can give many graph holonomy representations, but nothing makes it compatible with all commensurations.

A broader continuous local-frame obstruction: if continuous compact group representations of the two vertex stabilizers agree on their common edge stabilizer after one fixed gauge conjugation, then they extend by the tree edge-amalgam presentation PSL₂(Q_p)=K₀ *_I K₁ to a continuous compact representation of PSL₂(Q_p). Such a homomorphism is trivial: every upper/lower elementary root element is conjugate by diagonal powers to elements tending to identity, and in a compact target continuity and compactness of conjugators force the original image identity (equivalently use a conjugacy-invariant compact metric). Both root groups generate the local projective group. Thus genuine matching continuous compact vertex data cannot give a nontrivial invariant holonomy. This does not rule out nonlocal/discontinuous gauges or approximate compatibility.

## Status

Exact length-preserving constraints do not themselves make a fixed dense cylinder feasible; the basic natural compact prescription based solely on those lengths is already inconsistent by Fricke. The robust result extends to uniform congruence-local dependence on complementary traces, and the Iwahori kernel calculation blocks a canonical continuous edge-frame construction. A successful invariant compact representation would have to use more delicate, nonlocal and complementary-discontinuous information from the full marked rational character or other structure. We have no such construction, and no general vanishing beyond these classes.
