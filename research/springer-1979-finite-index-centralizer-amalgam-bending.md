# Relative finite-index abelian-incidence amalgam obstruction

30 Dec 2026. A rigorous extension of finite-stage maximal-abelian bending; it does not force a natural abelian splitting or unipotent membership.

Let H satisfy the rational Springer subgroup hypotheses and have no nonidentity unipotent. Fix M≥2 and finite S⊂H. There exists a finitely generated J⊂H containing S such that in every larger finitely generated stage Γ⊂H, the subgroup <S> fixes a vertex in every splitting
  Γ=A*_{C}B
where A is abelian, C is noncentral, and 1<[A:C]≤M. The result does not require C maximal abelian in A (indeed it is proper), nor vertex groups finitely generated.

## Algebraic facts and finite-stage pins

Every noncentral matrix has distinct eigenvalues. If two noncentral matrices share an eigenline over C, their commutator triangularizes to a unipotent hence is the identity. Diagonalize C in a common complex eigenbasis, using one noncentral c∈C. A consists of diagonal matrices. Choose x∈A\C. Any b∈B\C normalizing the eigenpair would conjugate x to x or x^-1, even if x is central. But b x b^-1 x^{±1}=1 contradicts reduced amalgam normal form, since both x and b outside C. Thus no such b exists. A matrix in Γ sharing a single eigenline with c must commute with it and is diagonal in this basis. If b∈B\C has a zero off-diagonal entry, it is therefore diagonal; if one diagonal entry vanishes, it sends one eigenline of c into the other. Then b c b^-1 shares that eigenline with c, hence commutes with c and preserves both lines, so b normalizes the eigenpair. Both are ruled out. Every b∈B\C has all four entries nonzero.

Use finite-stage algebraic trace pinning in every degree 1≤d≤2M on the finite subset R=S∪{st:s,t∈S}. This can pin characteristic polynomials, either directly via finite possibilities of symmetric-power constituent multisets or by pinning traces of first d powers. Also, finite-image pinning guarantees every hom from J to a finite group of order≤M kills each member of R: otherwise compactness of a finite target, and H having no nontrivial finite quotient, contradicts extension to H. There are only finitely many isomorphism classes of finite groups of bounded order. Choose one J for all constraints. Pins apply to every larger Γ by restriction.

## Finite-index kernel and bending

There is a quotient π:Γ→A/C (well-defined because A abelian), identity to quotient on A and trivial on B. Put L=ker π, m=[A:C]≤M. The quotient of the Bass–Serre tree by L is a star: one A-type vertex, m B-type vertices, one edge to each. A-type stabilizer is C, B-type stabilizers are B_i=a_i B a_i^-1 for left-coset representatives a_i of C in A. Edge stabilizers equal C, since A centralizes C. This follows directly from L-double cosets of the vertex and edge groups (Γ/L=A/C). Choosing star lifts gives the exact iterated amalgam L=*_{C,i=1}^m B_i (collapse the A vertex along one edge). All b_i∈B_i\C have four nonzero entries because conjugation by a_i diagonal preserves zero patterns.

Let h∈R act hyperbolically in the original tree. Finite pinning forces π(h)=1, so h∈L. In the star-amalgam h has a cyclically reduced word b_1...b_l, each b_j in its indicated copy B_{i_j}\C, with adjacent i_j different cyclically; l≥2. Indeed elements conjugate into one vertex group are elliptic in the original tree; standard reduced star normal form gives the stated cyclic form for other elements. Fix distinct integer weights k_i. On each B_i conjugate the given natural representation by D(z^{k_i})=diag(z^{k_i},z^{-k_i}), z∈C*. All copies agree on C, giving a representation σ_z:L→SL2(C).

Expand trace of σ_z(h) as a Laurent polynomial in z. In the sum indexed by cyclic signs ε_j∈{+1,-1}, the exponent is
  Σ_j k_{i_j}(ε_j−ε_{j+1}) = Σ_j ε_j (k_{i_j}−k_{i_{j-1}}).
Every cyclic difference in parentheses is nonzero, so the unique top-exponent contribution chooses ε_j=sign(k_{i_j}−k_{i_{j-1}}). Its exponent is Σ_j |k_{i_j}−k_{i_{j-1}}|>0. The coefficient is one product of entries of b_j, all nonzero by the matrix argument. Therefore trace σ_z(h) is genuinely nonconstant.

Induce σ_z to ρ_z=Ind_L^Γ σ_z (dimension 2m≤2M). Since L is normal, for h∈L the restriction on h contains σ_z(h) as a direct summand (Mackey restriction or explicit coset block matrices). Constancy up to a finite set of characteristic polynomials for ρ_z(h) implies all possible eigenvalues of σ_z(h) lie in a fixed finite set, hence its trace finite, contradiction. This avoids potential cancellation among summand traces in the induced representation. The finite-stage characteristic-polynomial pins give precisely the required finite set, regardless of whether the deformed representation is reducible. Thus no h∈R is hyperbolic.

As before, pairwise products of S elliptic imply the generator fixed subtrees intersect pairwise. Their finite Helly intersection yields a vertex fixed by <S>; it is unique when <S> nonabelian because edge stabilizers abelian.

## Scope

This extends the exact relative obstruction to bounded-index nonmaximal abelian vertices, where ordinary degree-two bending of the original amalgam is conjugation and cannot detect a hyperbolic element. The finite-index cover creates several vertex copies admitting independent bends. No uniform bound for general [A:C], no proof stages possess suitable splittings, and no general trace-two existence follows. The arbitrary-index and infinite-index cases remain unresolved.
