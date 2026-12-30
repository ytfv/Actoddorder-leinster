# Faithful compact representations of graphs of pants groups

**Theorem.** Suppose Γ is the fundamental group of a finite connected graph of groups in which every vertex is free of rank two, with a specified basis a_v,b_v, and each edge group is infinite cyclic or trivial. Every infinite cyclic edge incidence sends its generator to a conjugate of one of

  a_v, b_v, (a_v b_v)⁻¹

or its inverse. Repeated incidences at a single boundary are permitted; this need not be a surface group. Assume Γ admits a faithful representation ρ:Γ→SL₂(C) in which every element is semisimple. Then Γ admits a faithful representation into SU₂.

This handles a class of nonabelian vertex groups, beyond the abelian graph parameterization. It is a partial compact-detection theorem, not an assertion that arbitrary unipotent-free groups have such a decomposition.

## Shared trace base and pants fibers

Assign independent coordinates x_v,y_v,z_v to the traces of a_v,b_v,(a_v b_v)⁻¹ respectively (trace is unchanged by inversion). Each infinite cyclic edge imposes equality of its two incident boundary trace coordinates; conjugating words do not affect traces. Thus the shared trace base B₀ is an affine coordinate linear subspace, parametrized by one trace per equivalence class of boundary incidences. Work on the open subvariety B defined by deleting boundary values ±2 and the vanishing locus, for each vertex, of

  Δ_v = x_v²+y_v²+z_v²−x_v y_v z_v−4.

This is nonempty: the all-zero trace tuple belongs to it. Hence B is smooth irreducible. The original trace tuple is also in B. In fact the vertex group is faithfully represented; each designated boundary element has infinite order and is semisimple, so trace ±2 would mean central ±I, impossible. If Δ_v=0, the pair of basis images is reducible: to see this, diagonalize A=diag(λ,λ⁻¹), λ≠±1, and write B=(b_ij). Solving the two linear equations on diagonal entries tr B=y, tr AB=z and using determinant one gives

  b₁₂ b₂₁=−Δ_v/(x²−4).

Zero means upper or lower triangular simultaneous representation, so the commutator is unipotent, necessarily identity by elementwise semisimplicity. This contradicts faithfulness on the free group.

For a single trace triple in B, determinant-one pairs (A,B) with the specified traces form one PGL₂(C)-conjugacy orbit with trivial PGL₂ stabilizer. Indeed, after choosing λ as above, the diagonal entries of B must be

  a=(z−λ⁻¹ y)/(λ−λ⁻¹), d=(λ y−z)/(λ−λ⁻¹).

The off-diagonal entries are nonzero, with product ad−1 determined, so diagonal conjugacy by GL₂(C) makes the upper-right entry 1; the resulting representative is unique. The stabilizer of this pair in GL₂(C) consists precisely of scalars. This also gives a smooth algebraic family over B: after the étale base change adjoining λ, a root of λ²−xλ+1, the representative A=diag(λ,λ⁻¹), B=[[a,1],[ad−1,d]] varies regularly. Its PGL₂ orbit trivializes the family. Explicitly, the inverse orbit coordinate is the projective frame with first vector v in the λ-eigenline of A and second vector the projection of Bv to the λ⁻¹-eigenline, scaled by (ad−1)⁻¹; the frame is independent of the choice of nonzero v up to common scalar, and all denominators are nonzero on B. Here projection is given by (A−λ I)/(λ⁻¹−λ), regular on the étale cover.

Take the fiber product of these pants families over B, obtaining a smooth surjective morphism with geometrically irreducible fibers (products of PGL₂). Denote the resulting vertex matrix parameter space V. It is irreducible: every irreducible component of a smooth variety is open, and smoothness makes its image open in B; two different components would then both meet a common fiber, contradicting its irreducibility.

## Edge transporters and the graph representation

For each infinite cyclic edge, write C_o and C_t for the images of its chosen generator in the two vertex representations (which may involve conjugating words and inversions), and introduce T_e∈SL₂(C) with T_e C_t T_e⁻¹=C_o. Equal traces not equal to ±2 guarantee existence of such a transporter. Each fiber of transporters is a translate of a diagonalizable one-dimensional torus, thus smooth irreducible. The transporter family over V is smooth: étale-locally choose one common eigenvalue, then locally choose nonzero sections of each eigenline of C_o and C_t to diagonalize them; rescale one vector in each frame to obtain determinant one. In these coordinates every transporter is the product of the origin frame, arbitrary D(s), and inverse terminal frame. This is a local trivialization with fiber C×. For a trivial edge introduce T_e with no constraint, with smooth irreducible fiber SL₂(C).

Taking all these families together gives a smooth irreducible algebraic parameter space X surjecting onto V, by the same argument from smoothness and geometrically irreducible fibers. It contains every compatible tuple of pants vertex representations with trace tuple in B and their edge transporters. In particular the faithful original representation occurs: take its vertex restrictions and initial tree-edge transporters equal to I, and its stable-letter matrices for non-tree edges.

Using a spanning tree and root, assign P_root=I and recursively P_child=P_parent T_e for tree edges oriented toward the child. Conjugate each vertex representation by P_v and represent each non-tree stable letter by P_origin T_e P_terminal⁻¹ (orient its relation accordingly). This gives an algebraic family of genuine representations of Γ, containing the original faithful one.

## A compact real point gives faithful compact representations

The antiholomorphic involution M↦(M*)⁻¹ on SL₂(C) is a group automorphism with fixed real form SU₂, and sends trace to its complex conjugate. Applied to all vertex matrices and transporters it preserves X. There is a fixed point of this involution: use shared trace tuple zero, choose at every vertex A=i and B=j as unit imaginary quaternion matrices in SU₂ (so A,B,(AB)⁻¹ all have trace zero), and choose a unitary transporter at each edge. Such a transporter exists because the two generator images are unitary of the same trace, hence conjugate in SU₂ (diagonalize unitarily and adjust determinant of the conjugator). Trivial edge transporters can be I.

At a fixed point of an antiholomorphic involution on a smooth complex variety, the fixed real locus is locally a real-analytic totally real manifold of real dimension equal to the complex dimension. For clarity, the derivative of the involution is an antilinear involution, so choose complex coordinates with derivative equal to coordinate conjugation. If the initial holomorphic coordinate map is z, replace it by (z + conjugate(z∘involution))/2. Its derivative is invertible at the fixed point; this holomorphic chart intertwines the involution with coordinate conjugation and identifies the fixed locus with an open real ball. This proves the local real dimension and the totally real assertion.

No proper algebraic subset of X contains this real ball: a holomorphic function vanishing identically on an open ball in R^n vanishes in a complex neighborhood by its power series, then on the irreducible X. In particular, for each g≠1 in Γ, the proper algebraic condition that the associated representation kills g (proper since the original faithful point belongs to X) restricts to a closed nowhere dense set in the ball. By countability and Baire there is a point in the ball killing no nonidentity element. All vertex images and edge transporters there are in SU₂, hence so are their recursively conjugated vertex images and stable letters. This is the asserted faithful compact representation.

## Application and limitations

Under the putative unipotent-free rational-image hypotheses, the finite-stage trace pinning for a fixed h with tr(h)>2 gives some f.g. Γ₂ on which every U(2)-representation kills h. This theorem prevents Γ₂ (and any larger stage containing that trace-forcing core) from admitting a graph decomposition of the indicated pants type. The proof works for any number of branched gluings, provided the edge injections are into designated boundary classes without proper powers. No theorem has been supplied forcing such a decomposition for arbitrary rational subgroups; actual local tree stabilizers with nonabelian infinite-rank groups remain outside the construction.

The theorem is not a proof of Springer's 19.79 or of the missing unipotent-existence statement.
