# Ascending radical for free products of bounded-degree unitary groups

This strengthens the free-radical obstruction in quotient bfc58cb. Assume the hypothetical rational H is real-dense, perfect, and has precisely the prescribed symmetric powers as irreducible complex representations. The NIU and centerless hypotheses are not needed for the proof below except as part of the original candidate. It does not force U.

## 1. Statement

Fix an integer D≥1. Let C_D denote the class of all free products of groups each admitting a faithful unitary representation of dimension at most D. There is no bound on the number or order of the factors, nor must the factors be finitely generated, finite, or abelian. The embeddings are abstract: no topology assumed on the factors.

For each g∈H, there exists a finitely generated J≤H containing g such that

    every homomorphism J→K, K∈C_D, kills g.

Thus for any ascending fg exhaustion J_i of H, the ascending radicals
    R_D(J_i)=⋂_{K∈C_D} ⋂_{φ:J_i→K} ker φ
have union H. In particular there cannot be a cofinal family of stages residually C_D. Taking D=1 includes free products of arbitrary cyclic groups, and of torsion-free abelian subgroups of the circle, a strict improvement on residual freeness; the order-three torsion obstruction alone no longer explains the radical. Taking D=2 includes free products of arbitrary subgroups of U(2), even dense infinite nonabelian groups.

## 2. Finite-stage spectral pinning

Set d=D+1≥2. For any fixed real-hyperbolic h∈H, let λ, λ⁻¹ be its inverse eigenvalues, with |λ|>1. In every d-dimensional complex representation of H, the multiset of eigenvalues at h is the union of the multisets of its simple composition factors (block-triangular form). The possible factors are Sym^r of the natural rep, dimension r+1. Consequently the possible characteristic polynomials at h form a finite set P, parametrized by the finitely many partitions of d. The traces likewise form a finite set. The only polynomial in P whose roots all have modulus one is (X−1)^d: any nontrivial Sym^r has an extreme weight λ^r with modulus greater than one.

There exists one fg stage J_h containing h on which every d-dimensional complex representation has characteristic polynomial at h in P. Here is an explicit algebraic compactness argument independent of semisimplicity or finite presentation. The finite subset of possible characteristic coefficient tuples is cut out by finitely many equations: for every choice of one coordinate from each allowed tuple, take the product of the corresponding coefficient discrepancies. All these products vanish exactly on the finite set. Each such equation holds in all global representations. If no finite stage forces an equation, the group multiplication, invertible matrix equations over the countable rational H, and one equation asserting invertibility of that forbidden discrepancy polynomial are finitely satisfiable. The polynomial ideal is proper, and its countably generated characteristic-zero residue field embeds into C, giving a forbidden global representation. Contradiction. Take one finite stage encompassing all the finite equation witnesses. The coefficients are rational since the natural representation is rational. This establishes the spectral pinning.

## 3. Mixed-word deformation in free products

Let K=*_{i}K_i∈C_D. For each factor choose faithful unitary representation padded to dimension D and append one trivial dimension, producing σ_i:K_i→GL_d(C). Then σ_i(x) is nonscalar for all x≠1: a scalar must equal 1 by the appended trivial coordinate, and faithfulness then forces x=1.

Consider any nonidentity k∈K. If it is conjugate to a nonidentity element of a single factor, extend that factor's unitary representation to all of K trivially on the other factors. The matrix of k is conjugate to a nonidentity unitary. It cannot have characteristic polynomial (X−1)^d, and all its eigenvalues have modulus one.

Otherwise k is conjugate to a cyclically reduced mixed word
    x_1⋯x_m,  x_j∈K_{i_j}\{1},  m≥2,
where adjacent indices differ including i_m≠i_1. Only finitely many factors and syllables are involved. For each involved factor choose Q_i∈GL_d(C) such that for each syllable x in that factor, the (1,2)-entry of Q_i⁻¹σ_i(x)Q_i is nonzero. For a nonscalar matrix the condition that an offdiagonal entry vanish in all bases is impossible (otherwise every line would be invariant); thus each forbidden condition is a proper algebraic subset of GL_d, and finitely many can be avoided simultaneously. Write
    T_t=diag(t,t⁻¹,1,…,1),  t∈C^×.
The conjugated syllable T_t Q_i⁻¹ σ_i(x) Q_i T_t⁻¹ has Laurent degree≤2 and leading coefficient a_x E₁₂, a_x≠0.

For each involved factor choose P_i∈GL_d(C) so that N_i=P_i E₁₂ P_i⁻¹=u_i v_i^T has rank one, v_i^T u_i=0, and v_i^T u_j≠0 whenever i≠j. Explicitly choose distinct lines in a fixed two-dimensional subspace and nonzero annihilating forms on that plane, extend the forms by zero on a complementary subspace. Such rank-one square-zero matrices are all similar to E₁₂. Define a representation of the free product by the factor maps
    ρ_t(x)=P_i T_t Q_i⁻¹ σ_i(x) Q_i T_t⁻¹ P_i⁻¹  (x∈K_i);
extend unused factors trivially. Every trace ρ_t(k) is a Laurent polynomial in t with leading coefficient at degree 2m equal to
    (∏_j a_{x_j}) tr(N_{i_1}⋯N_{i_m})
  = (∏_j a_{x_j}) ∏_j (v_{i_j}^T u_{i_{j+1}}),
    with i_{m+1}=i_1.
Every factor is nonzero by cyclic reducedness. Hence this trace is nonconstant and unbounded as positive real t→∞. The deformation does not require the factors to be discrete or the full free-product representation to be faithful.

## 4. Deduction for the ascending radical

For real-hyperbolic h and stage J_h of §2, suppose φ:J_h→K∈C_D detects h. If φ(h) is conjugate into a factor, compose with the unitary representation of §3: its characteristic polynomial at h has all roots on the unit circle but is not (X−1)^d. This contradicts spectral pinning. If the image is a mixed cyclically reduced conjugacy class, choose t so the trace of ρ_t(φ(h)) lies outside the finite set of traces allowed by P. This also contradicts pinning. Thus J_h kills h in every such map.

For arbitrary g∈H, choose h∈H with both h and h⁻¹g real-hyperbolic. Indeed in a real basis where the (2,2)-entry of g is nonzero (such a basis exists for any invertible g), the matrices diag(t,t⁻¹) and diag(t⁻¹,t)g have absolute traces greater than 2 for sufficiently large t. The property is real-open, and real density supplies h. Encompass J_h and J_{h⁻¹g} in one fg stage J: restriction of any map J→K kills both elements, hence kills g=h(h⁻¹g). The trivial element is immediate. Along an ascending exhaustion every fixed finite witness stage is eventually contained in some J_i, and restriction proves R_D monotone with union H. ∎

## 5. Scope and limitation

This strengthens the free-radical obstruction even for torsion-generated CSA stages. C3*C3, free products of arbitrary finite cyclic groups and many nondiscrete compact-linear free products have trivial such radicals, so none can be cofinal under full Springer uniqueness even though ordinary maps to free groups might all kill them. It also gives a new conditional route via a cofinal residual family of free products of bounded-degree unitary-linear groups, without requiring locally discrete rational embeddings of the stages. The actual rational NIU stages have not been shown to belong to such a class, or to have nontrivial residual C_D detectors. Arbitrary finite quotients do not suffice because their faithful representation dimensions may grow unboundedly. The required degree bound D must remain fixed across all stages. No proof or counterexample satisfying all hypotheses is obtained.