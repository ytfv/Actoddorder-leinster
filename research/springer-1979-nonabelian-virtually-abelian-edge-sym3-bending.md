# Uniform Sym^3 bending over nonabelian virtually abelian edges

30 Dec 2026. This is a genuine extension of 173cb43b to **nonabelian** edge subgroups. It gives a uniform degree-4 detector for saturated normalizer incidences (both vertices may be nonabelian/nonvirtuallysolvable), and a uniform degree-8 detector for every virtually abelian vertex amalgam with nonabelian virtually abelian edge, of arbitrary index. No universal existence of such a splitting is proved, so Springer 19.79 remains open.

Throughout Γ≤SL₂(Q) is NIU (no nonidentity unipotents), its specified amalgam Γ=A*_C B is actual (normal form holds), and C is infinite virtually abelian, nonabelian. Such C lies in a torus normalizer N, and contains both an infinite-order diagonal c and a reflection r swapping the two eigenlines of c. Here and below diagonal is in the common complex eigenbasis. To justify this description, take an infinite abelian finite-index subgroup of C, then a finite-index normal abelian subgroup D₀ by passing to its core. In dimension two an infinite abelian subgroup consisting of semisimple matrices contains a noncentral element; its simultaneous eigenspace torus has torsion only the finitely many roots of unity of a fixed rational quadratic eigenfield. Thus D₀ contains an infinite-order element, its eigenpair is normalized by C, and noncommutativity forces a reflection in C. (Finite rational subgroups of SL₂(Q) are cyclic: conjugate the finite subgroup in SL₂(R) into SO₂ using an invariant positive form.) Write D for the diagonal torus, N its normalizer. Every reflection in N squares to −I, and conjugates diagonal elements to their inverses.

## 1. Nonzero entries

If b∈Γ maps either eigenline of c to either eigenline, bcb⁻¹ shares an invariant line with c. Their commutator is triangular with diagonal entries 1, hence is the identity by NIU. Thus they commute, and b normalizes the entire eigenpair. Contrapositively every b∉N has all four natural matrix entries nonzero in this basis.

If Γ=A*_C B and a∈(A∩N)\C, then since C contains a reflection r, multiplying a by r as needed gives a diagonal a'∈A\C. If b∈(B∩N)\C, we have b a' b⁻¹ = a' or a'⁻¹, contradicting amalgam reduced normal form. Therefore at most one incidence can have normalizer intersection strictly larger than C.

## 2. Sym³ cross-block invertibility (the key rank-two identity)

Use V=Sym³(C²), splitting into the two absolute-weight spaces
  W₃=span(e₁³,e₂³), W₁=span(e₁²e₂,e₁e₂²)
(each dimension 2, both N-invariant). For b=[[a,b],[c,d]] with all entries nonzero and ad−bc=1, the block matrices in the indicated ordered bases are
  ρ(b)_{W₃,W₁} = [[a²b, ab²],[c²d,cd²]],
  ρ(b)_{W₁,W₃} = [[3a²c,3b²d],[3ac²,3bd²]].
Their determinants are respectively abcd(ad−bc)=abcd and 9abcd(ad−bc)=9abcd. Hence both blocks are invertible, with no possible signed-path cancellation at block level. This allows bounded power traces to replace scalar leading-coefficient arguments.

## 3. Degree 4, both normalizer incidences saturated

Suppose A∩N=B∩N=C. Take the natural Sym³ representation on A and on B conjugate Sym³ by S(z), acting as zI on W₁ and z⁻¹I on W₃. S commutes with ρ(C), giving a valid SL₄(C) representation of Γ.

For a cyclically reduced hyperbolic word h=a₁b₁⋯a_l b_l, every syllable is outside N by saturation, so all cross-blocks of all factors are invertible. In the block expansion of tr ρ_z(h), the highest possible z exponent is 2l, coming from every bent B factor with row W₁, column W₃. Each corresponding A factor has row W₃, column W₁. Thus the coefficient at z^(2l) is tr(M), where M is the product of the l pairs of invertible 2×2 cross-blocks (cyclically indexed), hence invertible. In tr ρ_z(h^k) the coefficient at z^(2kl) is tr(M^k). At least one of tr M,tr M² is nonzero (otherwise 2det M=(tr M)²−tr M²=0). So at least one of tr(h),tr(h²) is nonconstant in this degree-4 family. No bound on l, index, generators, or denominator support.

## 4. General coarsening: degree 4 on the full saturated splitting

If T=A∩N strictly contains C, §1 implies B∩N=C. Put B'=T*_C B, embedded naturally by normal form. Then Γ=A*_T B'. We claim B'∩N=T. If b∈B'\T has reduced word t₀b₁t₁⋯b_l t_l (l≥1, b_i∈B\C, intermediate t_i∈T\C), then b₁⁻¹t₀⁻¹ c t₀ b₁ cannot belong to C: if it did, being infinite order it would be diagonal in N, so b₁ normalizes the eigenpair and B∩N=C contradicts b₁∉C. Thus b⁻¹ c b is a reduced word in T*_C B involving B syllables and cannot lie in T. A normalizer element would send c to c or c⁻¹, impossible. This proves saturation at both incidences in Γ=A*_T B'. If A=T, there is no proper coarsened splitting; handle separately below. Otherwise §3 applies to its hyperbolic words. Consequently finite-stage rigidity forces fixed old cores elliptic in *every* such saturated coarsening, including when both original vertex groups are nonabelian and one incidence is larger. It does not assert ellipticity in the original tree when all its hyperbolic syllables at the enlarged incidence lie in T.

## 5. Degree 8, an arbitrary virtually abelian vertex (no index bound)

Suppose A⊂N itself, while C nonabelian as above. Write D_A=A∩D; then A=D_A ∪ D_A r, with a chosen reflection r∈C. Every a∈A has a sign ε∈{0,1} and unique expression d r^ε, d∈D_A. The diagonal intersection D_C=C∩D contains −I and C=D_C∪D_C r.

Take a cyclically reduced hyperbolic h=a₁b₁⋯a_l b_l. Each a_i∈A\C has diagonal component d_i∉D_C. Choose a complex character χ of D_A/D_C nontrivial on at least one d_iD_C (characters separate elements of any abelian group, by divisibility of C×, or finite-rank S-unit structure). Let D_T be its kernel preimage and T=D_T∪D_T r, a subgroup since r normalizes D_T and r²=−I∈D_C. Coarsen Γ=A*_T B', B'=T*_C B; absorb each A syllable in T into the adjacent B word. At least one A syllable survives; remaining word cyclically reduced with a_i∈A\T, b_i∈B'\T. As T contains r, there is a diagonal a'∈A\T. If any b∈B'\T normalizes the torus, b a' b⁻¹=a' or a'⁻¹ contradicts the new reduced normal form. Thus b_i∉N and all its natural entries nonzero.

On A use two Sym³ representations:
- First copy natural.
- Second copy on diagonal d=diag(λ,λ⁻¹) has action on weight +k (k=1,3) equal to λ^k χ(d), and on weight −k equal to λ^(−k)χ(d)⁻¹. Keep reflection r's natural Sym³ action, interchanging signed weights.
This is a homomorphism on A, since reflection conjugates d to d⁻¹ (satisfied by swapping signs) and reflection squared is the natural action of −I (χ(−I)=1). Both copies determinant one, agree on T. Regroup by absolute weight W₃,W₁ and within each by signed weight and multiplicity copies. On both + and − signed weights apply the same fixed multiplicity change-of-basis P=[[1,1],[1,−1]]. For any a_i=d_i r^ε outside T, on each absolute-weight block its multiplicity off-diagonal entries are invertible signed-weight 2×2 blocks: for diagonal d, each sign's scalar factor is nonzero times (1−χ(d)^±1)/2; for d r, the reflection's signed-weight anti-diagonal permutation/scaling is invertible and unchanged in multiplicity. On T the change-of-basis leaves the duplicate natural matrices unchanged.

On B' take two natural Sym³ copies. Bend with S(z) acting as identity on multiplicity in W₃ and diag(z,z⁻¹) on multiplicity in W₁, identically for both signed weights. On T this agrees with A because T preserves absolute weights and acts identically on multiplicities. Thus there is an honest SL₈(C) family ρ_z.

The trace expansion can now be performed over absolute-weight index and multiplicity index, leaving signed-weight 2×2 matrices as blocks. Each A factor preserves absolute weight, every B factor preserves multiplicity. An individual B factor contributes exponent at most +1: W₃ row,W₁ column forces multiplicity 2 for +1; W₁ row,W₃ column forces multiplicity 1 for +1; same absolute weight contributes exponent 0. For even l, exponent l in tr ρ_z(h) requires all absolute weights to alternate and all B multiplicities to be forced as just described. This gives EXACTLY TWO cyclic patterns of absolute-weight/multiplicity indices. Each A factor in either pattern uses an off-diagonal multiplicity entry, an invertible signed-weight block by construction. Each B factor uses an invertible signed-weight cross-block by §2. Hence each pattern contributes the trace of an invertible 2×2 product M₊ or M₋. The coefficient at z^l is tr M₊+tr M₋.

For h^k with even l, the same maximizing patterns repeat every l syllables, so coefficient at z^(kl) is tr(M₊^k)+tr(M₋^k). The block diagonal M₊⊕M₋ is invertible of dimension four. Newton identities imply at least one of its first four power traces nonzero. Thus at least one of tr(h^k), k=1,2,3,4, has a nonzero highest Laurent coefficient, and varies nontrivially with z.

If l is odd, use h² with even cyclic syllable count and apply the same argument. Some tr(h^(2k)), k=1,…,4, varies. Uniform conclusion: in degree 8, at least one of the traces of h^j for 1≤j≤8 varies, for every hyperbolic word of every proper amalgam with virtually abelian A and nonabelian virtually abelian C. The dimension is independent of all indices, torsion ranks and syllable lengths.

## 6. Consequences and limits for the actual tower

Let H be the hypothetical NIU rational Springer subgroup. Fix finite S⊂H and pin finite traces in dimensions 4 and 8 of all s^j and (st)^j for s,t∈S, 1≤j≤8, using algebraic compactness and the symmetric-power uniqueness. The allowed trace values at a fixed word and dimension form a finite set even for nonsemisimple representations (composition-factor traces).

For sufficiently late Γ≤H, every s and every pair product st is elliptic in any saturated virtually abelian nonabelian-edge amalgam tree of §3–4, and in any original tree of §5, by the nonconstant trace contradictions. Pairwise intersection of fixed subtrees follows from the elementary tree product criterion; finite Helly yields a vertex fixed by <S>.

This is strictly broader than abelian-vertex/abelian-edge degree-4 bending: it includes nonabelian virtually cyclic/virtually abelian edge groups and potentially both nonvirtuallysolvable vertex groups after saturation. No proof that the actual late stages must split over such an edge is known. In particular density-derived p-adic tree amalgams can have Zariski-dense edge groups; then Sym³ irreducible on the edge and this bending is unavailable. Also §4 loses detection of words entirely inside the enlarged coarsening vertex unless the original vertex is virtually abelian and §5 applies. The final universal tower/unipotent gap remains unresolved.
