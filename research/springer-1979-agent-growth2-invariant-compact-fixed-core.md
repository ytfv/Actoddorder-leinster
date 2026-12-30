# Fixed-core compactness criterion and infinite-free Nielsen countermodel

2026-12-30. This follows c007fa5 (strongly irreducible invariant virtual unitary representation ⇒ projective extension and nontrivial genuine adjoint unitary representation of H). It makes the fixed-point construction problem exact, and gives a countable **infinite-rank** free-group countermodel in which every finite list of moving-tail compatibility constraints has dense SU₂ solutions but no global one. The model also supports perfectness/no finite quotients/full abstract Springer uniqueness. It lacks faithful rational embedding and the actual local support relations.

## 1. Projective virtual compatibility is closed on a fixed dense-image cylinder

Work projectively with SO₃≅PU₂ to avoid lift ambiguity. Let A₀ be a torsionfree finite-index free subgroup of the residual virtually free A; it is commensurated by H. We seek τ:A₀→SO₃ with dense image, invariant virtual isomorphism class under H.

For dense τ, every finite-index subgroup of A₀ still has dense image (finite-index closure in a connected compact group). For h∈H put J_h=A₀∩h⁻¹A₀h. Suppose an intertwiner U_h∈SO₃ satisfies

τ(h a h⁻¹)=U_h τ(a) U_h⁻¹

on a finite-index subgroup of J_h. It then satisfies this equality on all of J_h: take the normal core L of that subgroup in J_h. For j∈J_h, compare the two conjugation formulas on L, using its normality and dense image. The discrepancy between the two images of j centralizes SO₃, so is identity. Likewise the intertwiner is unique, since it centralizes a dense overlap if compared to another choice.

Thus on the dense-image locus we need not take a nonclosed union over deeper finite-index restrictions. Virtual projective equivalence is exactly the full set of closed overlap equations displayed above.

One can enforce dense image by a **fixed compact cylinder** involving only two chosen free basis generators a,b of A₀. Choose a nonempty closed interval I⊂(0,π) avoiding all possible nonzero rotation angles of the finite tetrahedral, octahedral, and icosahedral groups (orders 2,3,4,5), and require τ(a),τ(b) to have angles in I and projective axes separated, say acute angle ≥π/4. Any pair in this cylinder generates dense SO₃: a proper closed positive-dimensional subgroup is conjugate to a circle or its normalizer, and all non-π rotations in those have a common axis; finite cyclic/dihedral groups have the same property apart from half-turns, and the remaining finite polyhedral groups are excluded by the angles. These are standard elementary classifications of closed subgroups of SO₃. The cylinder is closed and nonempty because a,b can be assigned any such rotations and the remaining free generators arbitrary. If desired choose trace intervals with rational endpoints and express axis separation using the rank-one projectors onto fixed axes, so the cylinder is semialgebraic.

Consider the compact space

C × ∏_(h∈H) SO₃,

where C is that fixed cylinder in Hom(A₀,SO₃) (product topology). Impose the displayed overlap equations for all indicated (h,a). Each is closed. Therefore if **every finite subset of these equations is feasible in the same fixed cylinder C**, there is a simultaneous solution by compactness, hence a dense invariant virtual compact representation. By composing the unique intertwiners on common finite-index overlaps, U_(gh)=U_g U_h and U_a=τ(a), so this extends to SO₃ representation of H. Its adjoint is already an ordinary nontrivial complex unitary representation, contradiction to full Springer.

Equivalently, for a finite list h₁,...,h_r, simultaneous satisfaction of *all* its overlap equations is exactly the existence of a projective representation of K=⟨A₀,h₁,...,h_r⟩ whose restriction lies in C. Indeed define intertwiners for products by multiplication; uniqueness on a common finite-index overlap says every actual relation of K maps to identity, and the generator maps therefore descend. Conversely a representation gives the intertwiners. This does not reduce K to a finitely generated group (A₀ is infinite rank).

In particular, under the hypothetical Springer conclusion of no nontrivial unitary reps, **each fixed cylinder C of this kind has a finite infeasibility certificate**: finitely many overlap equations already obstruct it. All the A₀ words appearing in that certificate use only finitely many free basis generators. The obstruction is therefore a finite compact algebraic equation system on those variables and the finitely many intertwiners. If the free basis/overlap words are given, it can in principle be decided by real closed field quantifier elimination (SO₃ matrix equations and semialgebraic cylinder). But infinite unused free generators do not repair an infeasible fixed core.

This is the precise gap in a naive compactness argument: showing finite constraints are satisfiable somewhere with dense image, while the density-witness pair moves farther out in the basis, gives no nontrivial fixed point.

## 2. Exact infinite-free abstract obstruction

Let F be the countably generated free group with basis x₁,x₂,... . Let E≤Aut(F) be generated by all right Nielsen transvections R_ij (i≠j), defined by x_i→x_i x_j and fixing all other basis generators. Set

P=F⋊E.

This is countable and F is an infinite-rank free normal/commensurated subgroup. We prove P is perfect, has no nontrivial finite-dimensional complex representations, and nonetheless has dense SU₂ solutions for every finite list of virtual-conjugation constraints on F, while no global dense invariant virtual compact representation exists.

For distinct i,j,k, with composition left map after right,

R_jk R_ij R_jk⁻¹ = R_ij R_ik,

as seen by the image of x_i (x_i x_j x_k) and all other x_l. Consequently [R_jk,R_ij] is conjugate to R_ik. Every transvection therefore lies in the commutator subgroup and E is perfect.

In fact every finite-dimensional complex representation ρ:E→GL_d(C) is trivial. Fix i≠k, and choose a finite spanning subfamily of the matrices ρ(R_lk), l distinct from i,k, in the d²-dimensional matrix space. Pick j outside that finite index set and i,k. For every spanning l, R_lk commutes with R_ij because the four indices are distinct. Thus ρ(R_ij) commutes with the entire linear span, in particular ρ(R_jk). Their commutator relation just displayed gives ρ(R_ik)=I. Since i,k arbitrary, ρ trivial.

In P, commutators of E with F normally generate F: R_ij(x_i)x_i⁻¹=x_i x_j x_i⁻¹, a conjugate of x_j. Together with perfectness of E this gives perfectness of P. Any finite-dimensional representation of P first kills E and then x_i x_j=R_ij(x_i) implies it kills each x_j. It is therefore trivial. In particular P has no finite quotient (compose a finite quotient with its regular representation).

Thus **P has no nontrivial finite-dimensional unitary or projective SO₃ representation** (projective SO₃ is already a matrix group). The virtual extension criterion of §1 therefore precludes any dense invariant virtual compact rep of F.

Nevertheless every finite list of elements of P specifying conjugation compatibility has a dense SU₂ solution on F. Each of their automorphisms in E is a finite word in transvections, involving finitely many basis indices. Send all those touched basis generators to identity; send two untouched generators to a freely chosen dense generating pair of SU₂ (or choose a countable free dense tuple; existence follows by the usual generic free subgroup argument), and send the rest arbitrarily. The homomorphism is unchanged by each written transvection word on the touched block, since both involved generators map to identity, and every untouched generator is fixed. Inner factors coming from F act simply by unitary conjugation, which is permitted in compatibility. Thus all those finite-list constraints hold even as exact conjugacy identities on F. Dense-image witness generators can always be chosen in the untouched tail.

This exhibits explicitly that finite-list satisfiability with a moving dense-image witness does not imply global satisfiability, even for an infinite-rank free normal subgroup of a countable perfect group with no finite quotients.

## 3. Finite obstruction in that model is visible in concrete compact trace equations

There is an elementary finite blocking argument, independent of the representation-killing theorem for E. Suppose a projective SU₂ representation τ of F is invariant up to conjugacy under all R_ij and inverses on a fixed block of at least five basis elements. Lift each τ(x_i) in SU₂ with trace t_i≥0 (choice of sign); then 0≤t_i≤2. Since the trace absolute value is a projective conjugacy invariant, the constraints say

|tr(A_i A_j)|=|tr(A_i A_j⁻¹)|=t_i.

The determinant-one trace identity tr(A_i A_j)+tr(A_i A_j⁻¹)=t_i t_j implies: if t_i>0, then t_j is 0 or 2 (the sum on the left is 0 or ±2 t_i, and t_j≥0).

If some t_i=2, its projective matrix is identity, and R_ij invariance forces every τ(x_j) in the block to be identity. Otherwise if any t_i>0, all other t_j are zero; with ≥5 indices there are at least four trace-zero lifts. If all trace zero, likewise at least four. Trace-zero SU₂ matrices correspond to unit pure imaginary quaternions, and tr(A_j A_l)=0 for distinct such indices says their three-dimensional imaginary vectors are orthogonal. Four pairwise orthogonal nonzero vectors in R³ are impossible. Hence the entire block must be projectively trivial.

These finite constraints directly destroy any fixed nontrivial witness in their block, while leaving all unused basis generators free. They give a literal finite-dimensional character-equation illustration of the nonuniformity in §1, not just an abstract simplicity obstruction.

## 4. Add full abstract Springer uniqueness, and alternatively unbounded index patterns

By the elementary classification of SL₂(Q) representations in 14b48ea, the group

G_abs=SL₂(Q)×P

is countable, perfect, has no nontrivial finite quotients, and has exactly one irreducible complex representation in each positive dimension. Indeed every finite-dimensional representation kills P. It contains F as an infinite-rank free normal subgroup, and the same finite-constraint moving-tail phenomenon occurs on F; all elements of the SL₂(Q) factor commute with F and impose no new constraint. There is no global dense invariant virtual compact representation of F since its restriction to the P-conjugators would extend to P and be impossible.

This model does **not** faithfully embed in SL₂(Q), nor does it have the actual complementary local index patterns (F is normal). It refutes the assertion that infinite-rank free residual structure plus abstract full Springer uniqueness, perfectness, and absence of finite quotients automatically produces a compact fixed point.

Independently, one can add unbounded balanced commensuration indices to a model without rescuing the fixed point: for each integer m≥2 choose two index-m subgroups of F and an isomorphism between them (both free of countably infinite rank). Adjoin stable letters to P by the corresponding HNN identifications (Britton's lemma preserves the embedded P and F). F remains commensurated since the new letters identify finite-index subgroups; using distinct subgroup pairs if desired, the actual intersections in an HNN extension are exactly the associated subgroups by normal form, so indices m occur. Any invariant dense compact rep of F would still be invariant under the Nielsen subgroup and therefore impossible. This latter index-enlarged model is **not** claimed perfect or without finite quotients (stable letters give abelian quotients), and it does not reproduce the actual product-tree local relations. It only shows that unbounded equal index patterns alongside infinite rank are not enough to offset the obstruction.

## 5. Why averaging/compactness do not yet produce the desired representation

A Hecke transfer of a compact character is not a self-map of the fixed-dimensional strongly irreducible character variety. Restricting to a finite-index overlap preserves a dense compact image but extension back is an additional condition; induction changes dimension. Averaging normalized characters produces positive-definite class functions, not generally characters of fixed dimension or irreducible representations. For example on an infinite cyclic subgroup average the normalized SU₂ characters sending its generator to I and −I. The average is 0 at that generator and 1 at its square; any normalized SU₂ character with value 0 there has eigenvalues ±i and value −1 at the square. Thus even a two-point convex average leaves the SU₂ character space.

A fixed point in a convex compact state space is not the fixed point of §1; it may be trivial or infinite-dimensional. Relative amenability of the complementary coset action is also unavailable (see the earlier coset-walk transience/Haagerup notes, and the usual nonamenable restricted-product quotient). No general compact averaging argument supplies an exact dense unitary representation.

The actual target is now concrete: establish simultaneous finite satisfiability of the **full overlap-conjugacy equations on one fixed nontrivial closed cylinder**, for the particular rational commensurations of A. This would contradict Springer by §1. The infinite-free examples show why one must exploit rational faithful action and its specific Hecke/local relations to prove that satisfiability; one cannot rely on the infinite number of free generators or on mere finite-list satisfiability with escaping witnesses. No such proof or invariant compact representation has been constructed.


## 6. A sharp reason the Nielsen obstruction is not a rational commensuration model

The preceding finite-block obstruction relies on transvections that need not preserve any natural trace/length. They cannot be imported literally into a faithful rational NIU group with a torsionfree domain.

Let a,b be nonidentity elements of a torsionfree rational NIU subgroup, with a real hyperbolic. Suppose there were rational conjugations identifying some positive power of a with the same power of ab, and likewise (possibly a different power) of a with the same power of ab⁻¹. This is precisely what virtual realization of both opposite Nielsen transvections on a would imply. Then ab and ab⁻¹ are real hyperbolic as well, and equality of power traces of real hyperbolic determinant-one matrices implies equality of absolute original traces: their expanding eigenvalues are real, have absolute value >1, and the absolute power trace strictly determines that absolute eigenvalue. Therefore

|tr(ab)|=|tr(ab⁻¹)|=|tr(a)|>2.

The exact Fricke identity tr(ab)+tr(ab⁻¹)=tr(a)tr(b) now forces tr(b)∈{0,2,−2}. Trace zero means b²=−I; trace ±2 means b is central or its square is a nonidentity unipotent. All are forbidden for nonidentity b under torsionfree NIU. Contradiction.

Thus the abstract finite-block Nielsen obstruction in §3 cannot be copied using actual rational conjugations on a real-hyperbolic core, even if one only demands the prescribed effect on finite-index powers. This isolates a genuine advantage of the faithful rational setting: virtual commensurations preserve actual trace/translation-length data, not merely the abstract free-group class. The missing step is to prove that such restricted geometrically length-preserving correspondences necessarily leave some *other* fixed dense compact cylinder feasible; the finite-block calculation alone does not establish that.
