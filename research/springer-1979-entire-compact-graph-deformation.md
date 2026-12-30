# Entire compact deformation for graphs of virtually abelian groups

This extends springer-1979-abelian-graph-su2-detection.md and the earlier virtually-free result to countable graphs with arbitrary virtually abelian vertex groups (not necessarily finitely generated). It is a structural sufficient condition, not a proof every actual finite stage in Springer's problem has such a graph decomposition.

**Theorem.** Let Γ be countable and act, without inversions, on a tree with virtually abelian vertex stabilizers and countable quotient graph. Suppose Γ admits a faithful representation ρ:Γ→SL₂(C) such that every element is semisimple. Then Γ admits a faithful representation into SU₂, and indeed an entire one-complex-parameter family with ρ (up to conjugacy) at parameter z=1 and unitary images at every purely imaginary z.

**Proof.** Use the Bass–Serre graph of groups and a spanning tree. Choose bases P_v∈SL₂(C) for the vertex restrictions as follows. If vertex group finite, average a positive Hermitian form to conjugate it into SU₂; keep this vertex representation constant in z. If infinite virtually abelian, a finite-index abelian subgroup has an infinite normal abelian core. By simultaneous diagonalization of commuting semisimple matrices, its image lies in the diagonal torus T and is noncentral. Its algebraic centralizer is then T, so the vertex image normalizes T. Write the normalizer N(T)=T⊔nT, where D(t)=diag(t,t⁻¹), and n=[[0,1],[-1,0]], with n²=−I and nD(t)n⁻¹=D(t⁻¹).

For any nonzero t∈C and z∈C define
    f_z(t)=(t/|t|) exp(z log|t|).
This is multiplicative in t, entire in z, satisfies f_1(t)=t and f_z(−1)=−1, and has absolute value 1 for purely imaginary z. Thus
    d_z(D(t))=D(f_z(t)),   d_z(n)=n
defines a homomorphism N(T)→N(T), identity at z=1, with image in SU₂ on the imaginary axis. At infinite vertices use d_z of the original diagonalized representation, denoting all resulting vertex representations σ_v(z).

For each edge e choose an orientation, injections into origin/terminal vertex groups i_e,j_e, and the original transporter T_e^0, so T_e^0 σ_t(1)(j_e(a)) (T_e^0)⁻¹=σ_o(1)(i_e(a)) for every edge element a. On a tree edge T_e^0=P_o⁻¹P_t; on a nontree edge T_e^0=P_o⁻¹ρ(stable_e)P_t in the convention stable_e sends the terminal edge image to the origin.

If the edge group is infinite, both endpoint groups are infinite. The preimages in the edge group of each endpoint's diagonal subgroup have indices ≤2. Their intersection is infinite and contains an element whose faithful matrix image is noncentral at both endpoints. Its matching two distinct eigenspaces imply that T_e^0 normalizes the coordinate torus. Therefore T_e(z)=d_z(T_e^0) intertwines the deformed edge restrictions for all z.

If the edge group E is finite, each endpoint restriction has the form
    σ_v(z)|_E = R_v(z) C_v R_v(z)⁻¹
with C_v a constant compact representation of E, R_v(z) entire and determinant one, unitary for purely imaginary z. To see this at a finite vertex or if the original edge image is diagonal use R_v=I; finite diagonal scalar values are roots of unity so d_z leaves them constant. Otherwise at an infinite vertex choose an anti-diagonal element with original image nD(t). Its deformed image nD(f_z(t)) equals D(s(z)) n D(s(z))⁻¹ where s(z)²=f_z(t)⁻¹; an entire choice s(z) is obtained by choosing one square root of (t/|t|)⁻¹ and multiplying by exp(−z log|t|/2). This choice is of unit modulus on the imaginary axis. All remaining anti-diagonal elements differ from the chosen one by a diagonal torsion element, and D(s) commutes with all diagonal elements. Thus R_v=D(s(z)) works simultaneously for the whole finite E.

Since σ_o(1)|_E and σ_t(1)|_E are conjugate and C_o,C_t are unitary, there exists k∈SU₂ intertwining C_t and C_o: take the unitary polar factor of a complex intertwiner and multiply it by a unit scalar to have determinant one. Then
    W = k⁻¹ R_o(1)⁻¹ T_e^0 R_t(1)
centralizes C_t(E) and has determinant one. In its polar decomposition W=u exp(A), u∈SU₂ and A Hermitian traceless, both factors centralize C_t(E) (positive factor is a function of W*W and C_t(E) is unitary). Consequently
    T_e(z)=R_o(z) k u exp(z A) R_t(z)⁻¹
is an entire SL₂(C) intertwiner of the deformed edge restrictions, equal to T_e^0 at 1 and unitary on the imaginary axis.

Root the spanning tree. Define Q_root(z)=I and Q_t(z)=Q_o(z) T_e(z) along each tree edge oriented toward its child. At each vertex assign Q_v(z) σ_v(z) Q_v(z)⁻¹; to each nontree stable letter assign Q_o(z) T_e(z) Q_t(z)⁻¹. Every tree path is finite even for an infinite graph, all these matrices are entire, and all defining graph-of-groups relations hold. At z=1 this family is the original representation conjugated by P_root⁻¹; for purely imaginary z each matrix belongs to SU₂.

For g≠1 pick an entry of ρ_z(g)−I nonzero at z=1. This entire function is not identically zero. Its zeros on the imaginary axis are discrete and countable. Since Γ is countable, the union of these bad sets over all g≠1 is countable. Choose a purely imaginary z outside the union. Then ρ_z into SU₂ is faithful. ∎

**Virtually solvable variant.** If each vertex group is virtually solvable instead, the same conclusion holds under the elementwise semisimplicity hypothesis: take a finite-index solvable subgroup, whose complex Zariski closure is solvable; the preimage of its identity component is finite index. Lie–Kolchin triangularizes this connected solvable algebraic group. Commutators of triangular determinant-one 2×2 matrices have trace 2; in a faithful elementwise-semismiple representation they must be identity. Thus the finite-index subgroup is abelian, and the theorem applies.

**Relevance.** For subgroups of SL₂(Q), no nonidentity unipotents implies every matrix semisimple (the noncentral Jordan block at −1 squares to a nonidentity unipotent). Any finitely generated stage with a graph-of-virtually-solvable decomposition as above therefore provides a faithful unitary representation of dimension 2. Springer trace pinning of a hyperbolic h, in some finitely generated Γ₂, already forces every U(2) representation of Γ₂ to kill h, so such a stage cannot have this decomposition. This does not supply the decomposition for actual H or its arbitrary finitely generated subgroups; local tree vertex stabilizers may be Zariski-dense, nonvirtually-solvable groups. It also does not contradict known trace pinning in the full SL₂(Q).

The one-parameter argument avoids finite-generation constraints on character lattices, does not use a compact-limit lower bound and does not rely on finite-image unitary representations. It is not a proof/disproof of 19.79.
