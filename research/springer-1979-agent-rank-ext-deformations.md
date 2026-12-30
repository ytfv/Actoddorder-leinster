# Extensions, unipotent proalgebraic radicals, and genuine deformation criteria

Status: conditional reductions and rigorous obstruction; not a solution of Springer 19.79.

Let H≤SL₂(Q) be countable and Zariski dense, with no nontrivial finite quotients. Let S_j=Sym^j(C²) restricted to H. Under the Springer hypothesis these are the unique irreducible complex H-modules of their dimensions. We consider the unresolved NIU (nonidentity-unipotent-free) case.

## 1. Nonsplit extensions alone do not give exotic irreducibles

Over C,

    Ext¹_H(S_a,S_b) = H¹(H,Hom(S_a,S_b))
                   = ⊕_{j=0}^{min(a,b)} H¹(H,S_{a+b−2j}).

This is ordinary group cohomology; the decomposition follows from self-duality and Clebsch–Gordan. H¹(H,C)=0 since H is perfect. In particular Ext¹ in the two opposite directions has the same dimensions.

For a nontrivial irreducible V=S_n and a nonzero cohomology class of a cocycle z:H→V, form the graph representation

    h ↦ (h,z(h)) ∈ SL₂(C) ⋉ V.

Its Zariski closure projects surjectively onto SL₂. The kernel is an algebraic subgroup of the additive vector group V stable under SL₂, so it is either zero or all V. If zero, the projection is an isomorphism of characteristic-zero algebraic groups, and the graph is that of an algebraic cocycle of SL₂. That cocycle splits by complete reducibility of algebraic SL₂-representations. This contradicts the nonzero cohomology class on H. Hence the Zariski closure is the entire semidirect product.

Every irreducible algebraic representation of this semidirect product is trivial on V: a connected normal unipotent group has a nonzero fixed vector, and its fixed subspace is invariant under the whole group. Consequently every irreducible constituent obtainable from this extension by finite tensor constructions, taking duals, direct sums, and subquotients is still a symmetric power of the original inclusion. There is no contradiction with uniqueness.

More generally for any finite-dimensional H-representation, its composition factors are algebraic symmetric powers if Springer holds. In a basis adapted to a composition series the diagonal block action factors through SL₂. The Zariski closure of the image then maps to the diagonal algebraic image of SL₂ with unipotent kernel (possibly trivial); this allows nonsplit extensions without new simple objects. Across all finite-dimensional representations, the proalgebraic completion can have a pro-unipotent radical. Uniqueness does not by itself imply semisimplicity of the representation category.

## 2. A genuine deformation implication using H²

**Theorem.** Suppose a≠b, H¹(H,Hom(S_a,S_b))≠0, and

    H²(H,End(S_a ⊕ S_b)) = 0.

Then H has an irreducible complex representation of dimension a+b+2 inequivalent to S_{a+b+1}. In particular these two cohomological conditions cannot simultaneously hold under Springer.

**Proof.** Put U=S_a, W=S_b, and ρ₀=U⊕W. By self-duality, choose 1-cocycles in Hom(U,W) and Hom(W,U) both representing nonzero classes. Combining them in off-diagonal blocks gives a 1-cocycle c with coefficients in End(U⊕W), where the action is conjugation by ρ₀. Set ρ_t(h)=(I+t c(h))ρ₀(h) modulo t². This is a representation modulo t².

Suppose a representation modulo t^k has been constructed. Choose lifts of its matrices modulo t^{k+1}. The multiplicative defect, divided by t^k and reduced modulo t, is a 2-cocycle in End(U⊕W); this follows by comparing the two associations of a product of three lifts. Altering lifts by factors I+t^k X(h) changes the defect by a coboundary. Since H²=0 the lifts can be corrected. Inducting gives an actual homomorphism ρ_t:H→GL_d(C[[t]]) with prescribed first-order class. This argument applies to arbitrary groups, not merely finitely presented ones.

The generic representation over C((t)) is absolutely irreducible. Suppose instead there is a proper nonzero invariant subspace over an algebraic closure. It is defined over some finite extension of C((t)) (a basis requires finitely many algebraic entries), which can be written C((s)) with t=s^e after choice of uniformizer. Intersect this subspace with the full lattice C[[s]]^d. The intersection is saturated, hence a direct summand of the lattice, with reduction of the same dimension. Its reduction is an invariant subspace of ρ₀. Since U,W are distinct irreducibles, this reduction must be precisely U or W.

If it is U, the lattice summand is the graph of a matrix f(s):U→W with f(0)=0 (projection to the U-coordinates is invertible modulo s, hence invertible). Graph invariance gives, for each h, the block equation

    C_h + D_h f = f(A_h + B_h f),

where the blocks of ρ_t(h) reduce to U(h), W(h), and first-order off-diagonal terms occur at s^e. At degrees 1,...,e−1, the graph equation inductively says that the coefficient f_i is an intertwiner U→W; it is zero by Schur. At degree e, the equation says exactly that the chosen Hom(U,W) cocycle is a coboundary of f_e, contradiction. If the reduction is W, the opposite off-diagonal class gives the same contradiction. Thus the generic representation is absolutely irreducible.

Since H is countable, the field generated over Q by the entries of all generic representation matrices is countable. It embeds into C (choose an embedding of its countable transcendence basis and extend over algebraic elements). Absolute irreducibility survives this embedding: Burnside's theorem provides finitely many image matrices whose vectorized determinant is nonzero over the formal field, and the determinant survives. The character differs from S_{d−1}: for some h the constant term of its trace is χ_U(h)+χ_W(h)≠χ_{S_{d−1}}(h), by Zariski density and character independence. The latter trace is rational, so the nonzero difference survives the field embedding. The actual resulting complex irreducible is inequivalent. ∎

This avoids the invalid inference that a nonzero tangent vector automatically gives an irreducible nearby representation. H² is a sufficient obstruction-vanishing hypothesis, not known for the hypothetical NIU subgroup.

## 3. Smaller obstruction modules via classical forms

When a,b have the same parity, S_a,S_b admit invariant bilinear forms of the same symmetry type. Use their orthogonal direct sum and deform in its special orthogonal group (even a,b) or symplectic group (odd a,b). The corresponding Lie algebra decomposes respectively as

    𝔤 = Λ²U ⊕ Λ²W ⊕ (U⊗W),
    𝔤 = Sym²U ⊕ Sym²W ⊕ (U⊗W).

Its off-diagonal summand is Hom(U,W), with the opposite block prescribed by negative adjoint. A nonzero class therein produces nonzero classes in both directions. Lifting modulo powers of t uses the same defect 2-cocycle, now in 𝔤; corrections can use exp(t^k X). The classical group is smooth, so lifts modulo one higher power exist before correction (or lift via formal Lie parameters near each constant matrix). Therefore the theorem in §2 already follows from H²(H,𝔤)=0 instead of vanishing for the larger End module.

Most directly, for the inclusion itself there is the following necessary condition for Springer:

    H¹(H,S₂) ≠ 0   ⇒   H²(H,S₂) ≠ 0.

Indeed 𝔰𝔩₂≅S₂. If H² vanishes a nonzero tangent class lifts to a formal SL₂-representation. Irreducibility of its reduction implies absolute irreducibility generically by the same lattice argument. If its generic character equalled the inclusion, the two absolutely irreducibles would be conjugate over a finite extension C((s)). Scale a conjugator to an integral matrix with nonzero reduction; that reduction is an intertwiner of the original irreducible inclusion, hence scalar and invertible. Normalize it to I. Successively normalize scalar coefficients before degree e (they commute with H by the intertwining equation). The coefficient at degree e now says the first-order cocycle is a coboundary, contradiction. The countable field specialization produces a second complex 2-dimensional irreducible as in §2. This condition is weaker than claiming H¹ vanishes.

## 4. Actual H² obstruction for free vertex groups

Suppose additionally H=A *_E B with A,B,E free or virtually free and E finite-index in both. Their complex-coefficient cohomological dimensions are at most one (in the virtually free case transfer/finite quotient cohomology gives this from a free finite-index subgroup). For any finite-dimensional module M, Bass–Serre Mayer–Vietoris gives

    H²(H,M) = coker[H¹(A,M) ⊕ H¹(B,M) → H¹(E,M)].

Using H¹(C,M)=Hom_C(H₁(C,M*),C), even for infinitely generated C, the restriction-difference map is the algebraic transpose of the ordinary inclusion map on homology. A transpose is surjective iff the original map is injective. Thus

    H²(H,M)=0 iff H₁(E,M*) → H₁(A,M*) ⊕ H₁(B,M*) is injective.

This map uses ordinary inclusions with signs, not normalized transfers from the earlier virtual cohomology note. Vanishing is exactly the absence of a finite-support homology class in E killed in both vertices. No uniform stage rank estimate has yet proved this for the required coefficient modules.

Indeed even equal finite indices do not imply vanishing. If A and B are free of equal finite rank a and E has equal index r, then rank(E)−1=r(a−1). If M has no vertex or edge invariants (e.g. a nontrivial symmetric power under Zariski density), the dimension of H¹(C,M) is (rank(C)−1)dim M. Hence

    dim H²(H,M) ≥ (r−2)(a−1)dim M.

For r=p+1≥3 this lower bound is positive when a>1. These finite-rank examples are only illustrations of the obstruction, not H satisfying Springer (a finitely generated rational linear group has finite quotients). At infinite rank the same dimension count says nothing.

## Conclusion

The nonsemisimple-extension route must supply an actual unobstructed deformation, not just a nonsplit extension. The concrete goals are to exhibit nonzero cross H¹ and simultaneously prove H² vanishes in the relevant Lie obstruction module, or to find another way to annihilate all the higher obstruction classes. The finite-support homology criterion states precisely one such problem for a free-vertex decomposition. Neither goal has been established in the NIU case.
