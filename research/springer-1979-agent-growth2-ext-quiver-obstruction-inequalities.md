# All-weight Ext and obstruction inequalities from unique simple modules

Status: new necessary inequalities under finite relevant cohomology dimensions, not actual contradiction. H is the faithful rational Springer candidate. Put V_a=Sym^a(Q²), e_j=dim_Q H¹(H,V_j), f_j=dim_Q H²(H,V_j). We assume dimensions occurring in each displayed inequality finite unless explicitly stated; infinite obstruction dimension makes inequality vacuous. Perfectness gives e₀=0. Finite rational cohom dimensions agree with complex ones by vector-space bar-chain duality.

By Clebsch–Gordan,
    E_ab=dim Ext¹(V_b,V_a)=Σ_{j=|a−b|,step2}^{a+b} e_j,
    F_ab=dim Ext²(V_b,V_a)=Σ_{j=|a−b|,step2}^{a+b} f_j.
Both matrices symmetric, all entries nonnegative. If −I∈H all odd e_j,f_j vanish by central-element cohomology contraction, but that assumption is not automatic.

## 1. Finite-dimensional associative degree quotient, without fg H

For fixed N, if Ext¹ between all simples of dimension≤N is finite, the space of all matrix coefficient functions of H arising in representations of degree≤N is finite-dimensional. Proof: choose a composition ordering of simple factors of a representation, and put its matrices in upper triangular block form with exactly fixed standard diagonal representations. Diagonal coefficient functions finite span. For block i,j normalize f_ij(h)=ρ_ij(h)ρ_j(h)⁻¹. Multiplication formula says its group coboundary is an inhomogeneous expression consisting of finitely many products of functions of lower block distance and fixed diagonal inverses. By induction these right hand sides range in a finite-dimensional subspace of functions on H×H. Kernel of the coboundary operator on block functions is Z¹(H,Hom(V_j,V_i)), finite by hypothesis. Therefore its preimage of that finite-dimensional RHS subspace is finite-dimensional, proving inductive claim. Arbitrary conjugation only forms linear combinations, and finitely many composition orderings exist for each N.

Consequently the quotient B_N of QH by intersection J_N of kernels of all complex reps of degree≤N is finite-dimensional. Indeed over C its dual coefficient span finite. It descends over Q: J_C invariant under Aut(C/Q); choose from rational group words a C-basis of quotient, then coefficients of every rational group word in this basis fixed by every automorphism, hence rational. This strengthens mere algebraicity of the degree-N proalgebraic completion to a finite-dimensional associative quotient. If A fg, previous finite-codimension ideal argument already gave same result.

For a framed formal deformation of degree N representation W, coefficient ring is completion of countable universal matrix-coordinate ring at rational natural point W. Finite tangent gives presentation S/J with S finite-variable formal power series Q-algebra, J⊂maximal ideal squared. This follows by recursively lifting tangent generators in completion. Standard small-extension obstruction (as in previous Ad note) gives
    # minimal relations of J ≤ dim H²(H,End W);
proof: S/nJ→S/J, obstruction components in J/nJ must be independent, since killing a nonzero functional and lifting universal framed rep would give a ring section, impossible as relation has no linear terms. For determinant-fixed representation replace End by End₀; perfectness means tangent unchanged and obstruction dimension reduced by f₀.

Every generic field point of this formal ring factors through B_N: matrix entries of countable H generate countable subfield of fraction residue field, embeds in C, and then J_N acts zero by definition. Thus j∈J_N entries nilpotent in formal ring. Similarly every trace equals trace of W at every prime: traces of a degree-N rep take finitely many rational values at each h (composition sums); corresponding polynomial relation is nilpotent in universal countable ring, and at local residue W all factors except the fixed trace invertible. Therefore reduced formal germ lies in finite-type B_N representation scheme with exactly semisimplification W, even though actual infinitesimal lifts need not factor through B_N. This justifies using ordinary dimension bounds of the reduced scheme.

## 2. General quiver dimension inequality

Let W have ordered simple factors S_1,...,S_r with dimensions d_i, multiplicities m_a, total N, M₂=Σ m_a². A representation with semisimplification W preserves a composition flag of these dimensions in some finite ordering. For each ordering flag dimension Σ_{i<j} d_i d_j. Diagonal block reps conjugate to respective simple modules, total orbit dimension Σ_i(d_i²−1). After fixing diagonal blocks, off-diagonal blocks by distance solve inhomogeneous cocycle equations; their affine solution dimension at most
    dim Z¹(H,Hom(S_j,S_i))=E_ij+d_i d_j−δ_(S_i,S_j).
This can be counted on finite-type B_N rep variety by evaluating on finite algebra basis; Ext¹_B≤Ext¹_H. Thus dimension upper bound for all composition-fixed reps is
    N²−r + Σ_{i<j} E_ij − Σ_a binom(m_a,2).
Framed formal deformation tangent dimension is N²−M₂+Σ_{i,j}E_ij, and obstruction bound gives Krull dimension at least this minus ΣF_ij (plus f₀ if determinant-fixed). Comparing, using E symmetric, gives
    Σ_i E_ii + Σ_{i<j}E_ij ≤ Σ_{i,j}F_ij + (M₂−r)/2.
For determinant-one deformation subtract f₀ on the right (End₀ obstruction and same tangent). For large multiplicities, the matrix 2F−E+I must be copositive (nonnegative on nonnegative real vectors), since rewriting gives
    mᵀ(2F−E+I)m ≥ Σ_a m_a(E_aa+1)
in the un-fixed determinant version. This is a precise conditional necessary weight relation, not a proof of integrability.

## 3. Stronger two-simple connectedness obstruction

Take W=S⊕T for two distinct simples, e=Ext¹(S,T)=Ext¹(T,S)>0, D=N²−2 dimension of split conjugacy orbit. Reduced composition-fixed locus is union of two extension loci (invariant submodule S or T), intersecting precisely the split orbit. Each extension locus smooth near split W of dimension D+e: incidence parameterizes invariant flag of S dimension, fixed simple diagonal conjugacy orbits, and affine vector space of extension cocycles. These are smooth bundles locally (matrix frames/torsors), and every actual extension has degree N, factors B_N by definition. Projection forgetting flag is proper (closed incidence in Grassmannian; trace conditions ensure exact simple type), and at each geometric point the relevant submodule unique by multiplicity1. Its infinitesimal flag fiber tangent Hom_H(S,T)=0. Thus on reduced locus this is an unramified radicial proper embedding, a closed immersion. Same for T. Their reduced intersection split orbit smooth of dim D.

Let S_formal be regular local formal ambient for framed H deformations at W, dimension
    n=D+E_SS+E_TT+2e.
All reduced formal points are in one of those two loci by section 1; conversely each actual B_N extension locus supplies H deformations, so the radical of relation ideal J is exactly intersection of formal ideals I_+,I_- of the two smooth loci. Each quotient S_formal/I_± regular of dimension D+e, hence I_± generated by regular sequence of length n−D−e (regular local ring onto regular local ring). The radical of I_++I_- cuts split orbit, regular dimension D, so local cohomological dimension of sum is n−D. Mayer–Vietoris exact sequence gives
    H^(n−D−1)_(I_+∩I_-)(S_formal) → H^(n−D)_(I_++I_-)(S_formal) → H^(n−D)_(I_+)(S_formal) ⊕ H^(n−D)_(I_-)(S_formal)=0.
Middle nonzero, since smooth split orbit ideal regular sequence. Local cohomology depends on radical, so cd(J)≥n−D−1; minimal relation count at least that. Combining with H² obstruction bound:
    F_SS + F_TT + 2F_ST ≥ E_SS+E_TT+2E_ST−1    if E_ST>0.
For determinant-fixed, subtract f₀ on the left. This strengthens the two-simple ordinary dimension bound by e−1: enough relations must disconnect opposite extension directions, not merely cut dimension.

For T=V_n, S=1, n odd, e_n>0, the determinant-fixed inequality becomes
    2e_n + Σ_{j=1}^n e_{2j} − 1
        ≤ f₀ + Σ_{j=1}^n f_{2j} + 2 f_n.
Thus if all nontrivial f_j vanish, e_n≤(f₀+1)/2 (finite f₀). This isolates the obstruction needed even to have odd radical weights.

## 4. Stronger classical-group weight tests with no trivial H²

Take W direct sum of distinct V_a all of same parity. Each V_a has invariant nondegenerate bilinear form symmetric for a even and alternating for a odd. Their direct sum yields representation H→G=SO(W) or Sp(W), respectively. A field-valued representation into G with this semisimplification is necessarily completely reducible: choose simple submodule S. Restriction of invariant form either nondegenerate (split orthogonal complement) or zero. If zero, S isotropic, so quotient W/S⊥ identifies with S*≅S and would be second composition copy, contradict multiplicity1. Repeat. For split module any invariant form has scalar multiple on each distinct simple and no cross terms, so over algebraic closure all such representations G-conjugate to natural sum (for SO adjust determinant of isometry using scalar −1 on one odd-dimensional summand, which centralizes). G-centralizer finite.

Consequently reduced formal G-representation germ at W consists only of its conjugacy orbit, dimension dim G. To see generic field points have same semisimplification use fixed trace polynomial reasoning as above; because all now semisimple and equivalent W, coefficients factor through fixed semisimple matrix quotient, ensuring finite-type orbit dimension upper. Framed tangent dimension dim G+dim H¹(H,g_W), obstruction H²(H,g_W) since G smooth. Therefore
    dim H¹(H,g_W) ≤ dim H²(H,g_W)
for finite relevant dimensions. The Lie module is
    g_W= ⊕_a L_a ⊕ ⊕_{a<b} (V_a⊗V_b),
where L_a=Λ²V_a if a even, Sym²V_a if a odd. L_a has weights precisely 2 mod4: from 2a−2 (a even) or 2a (a odd) down to2. Cross terms same parity and distinct weights have no trivial constituent. Thus this inequality has no contamination from possibly enormous f₀.

Explicitly put Δ_j=e_j−f_j. For single V_(2m) in SO or V_(2m−1) in Sp, m≥1,
    Σ_{j=1}^m Δ_(4j−2)≤0.
For W=1⊕V_(2m) in SO,
    Δ_(2m)+Σ_{j=1}^m Δ_(4j−2)≤0.
For any finite distinct all-even or all-odd S, inequality given by the full direct-sum decomposition above. These test all even weights without f₀. They cannot place opposite parity simple types in same multiplicity-free invariant symmetric/alternating form, so odd weights are not captured by this method unless further structure is introduced.

## 5. Explicit opposite-arrow obstruction model and missing Euler information

Take abstract G=N⋊SL₂(Q) with N=Q² additive natural module. Every finite-dimensional simple rep kills N (finite set of weights invariant under SL₂Q with no finite quotients, commutator module full so weights trivial, normal unipotent image fixes common nonzero subspace). Hence all Springer simple counts hold, though faithful rank-two inclusion fails.

Consider W=1⊕V₁ with N acting trivially. Let ω determinant alternating form. Two opposite extension cocycles on N assemble as
    γ(v) = [[0, a ω(v,−)], [b v, 0]]
with a,b scalars; extend to G by the semidirect cocycle formula (equivariant in v). Each individual arrow integrates to genuine triangular extensions. But for x,y∈N commuting,
    [γ(x),γ(y)] = ab ω(x,y) diag(2,−I₂).
For ab≠0 the quadratic deformation obstruction restricts to nonzero alternating bilinear 2-cocycle on N with trivial action. Such class cannot be coboundary (coboundaries on abelian group with trivial action are symmetric). Thus simultaneous arrows are obstructed by a trivial coefficient H² class, exactly why odd e₁>0 does not force a new irreducible. There is explicit nonzero f₀: ω(x,g y) on pair (x,g),(y,h) gives 2-cocycle of G restricting to ω. More generally for additive S-module N and S-equivariant alternating B:Λ²N→V_k, B(x,g y) defines cocycle and injects the corresponding Hom space into H² by restriction. Nontrivial radical modules can therefore coexist with compensating quadratic obstruction spaces. This model refutes abstract Ext-arrow arguments, not actual rational H.

For actual H, finite-support tree Euler counts previously show (one complementary prime, finite residual rank) f_j−e_j=(q−1)dim H¹(A,V_j)>0 for j≥1 on that stage, opposite to what these inequalities would need to be violated. No uniform global upper bound on f_j or lower bound on e_j follows from those counts. In particular f₀ may be large from independent central classes, though those finite-characteristic lower bounds do not by themselves imply large rational f₀.

The missing result is now quantitatively explicit: force strict reverse of a classical same-parity weighted sum, or the two-simple connectedness inequality, or general quiver dimension inequality using actual subgroup arithmetic. No such rank estimate established.
