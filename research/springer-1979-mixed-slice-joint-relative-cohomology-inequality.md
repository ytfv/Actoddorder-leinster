# Joint relative restriction defect and global adjoint H¹/H² inequality

30 Dec 2026. Refinement of 25aa2b7f for actual mixed real/p discrete amalgams. **This does not prove a nonstandard representation without additional cohomological information.** It replaces the individually-large one-vertex restriction defect with a joint restriction defect and gives a genuine global sufficient criterion for a degree-three detector.

## Setting and finite pins

Let J=A*_C B be the projective form of an actual NIU rational subgroup with dense projections to PSL₂(R) and PSL₂(Q_p) but discrete joint projection. As in the previous note, A,B,C are free products of possibly infinitely many finite cyclic factors and free groups, C finite index in A and B, and each is Zariski dense (commensurated infinite compact slices). The following proof also applies to any actual group amalgam with these explicit structural properties, even if the geometric deductions are not assumed. Put V=sl₂(C) with the adjoint coefficient action of the natural rational representation. In particular V^C=0.

Let F be a finitely generated Zariski-dense free-product factor of A. Write D_F=3f+2t for f free generators and t finite cyclic factors. Its natural character is pinned locally up to dimension-3 simultaneous conjugacy by a finite panel of adjoint traces, via the local determinant-one lifts and Gram/triple-products argument in 25aa2b7f. If all representations of the full group have trace tuples on that panel among the finite allowed symmetric-power sums, algebraic compactness reduces this to a finite certificate on any sufficiently large finite edge window A₀*_{C₀}B₀. Here A₀,B₀,C₀ are finite free-product factors containing all certificate generator/edge words, and F is a free-product factor of A₀. Their local projective representation schemes at the natural tuples are smooth of dimension D_X=3f_X+2t_X.

## Joint finite-window obstruction

Consider the matching map for the natural tuples
  r_A(a)=r_B(b) in R(C₀),
where r_A,r_B restrict the local projective representation schemes of A₀,B₀. Its differential difference map on tangent cocycles is
  L₀: Z¹(A₀,V) ⊕ Z¹(B₀,V) -> Z¹(C₀,V).
This time restrict the domain to directions keeping the entire F tuple fixed, i.e.
  L₀^F : ker[Z¹(A₀,V)->Z¹(F,V)] ⊕ Z¹(B₀,V) -> Z¹(C₀,V).
Let r=rank L₀^F and δ₀^F=D_C₀−r.

**Claim: any natural trace pin on F in this window forces δ₀^F≥D_F−3.**

Indeed the matching locus is cut out locally by D_C₀ scalar equations between smooth coordinate spaces, so every local component at the natural tuple has dimension at least D_A₀+D_B₀−D_C₀. Since F a free-product factor, R(A₀)=R(F)×R(A₀') locally. Choose r independent derivative equations in the A₀' and B₀ directions, and solve r of these coordinates holomorphically using the implicit function theorem, keeping the F tuple as a parameter. For each F tuple all matching points lie in a space of dimension at most D_A₀−D_F+D_B₀−r. Under pinning F itself varies within its dimension-3 natural orbit, so the matching locus has dimension at most D_A₀+D_B₀−D_F+3−r. Comparing proves the inequality. No assumption of smoothness of the entire matching locus or integrability of an arbitrary tangent vector.

This strengthens the old single-vertex condition because A complement directions also participate in gluing. The latter can have immense individual cokernel even when the joint map has small cokernel.

## Global estimate

On unrestricted cocycles define
  X=Z¹(A,V)⊕Z¹(B,V), Y=Z¹(C,V), Z=Z¹(F,V),
  L:X->Y the difference of restriction to C,
  M:X->Z restriction of the A cocycle to F.
The map M is onto because F is a free-product factor of A (extend cocycles by zero on the other factors). The kernel of L consists of the global cocycles Z¹(J,V) by the amalgam universal property (equivalently homomorphisms into the affine semidirect module group).

Let δ_F=dim Y/L(ker M). There is an exact sequence of vector spaces
  0 -> Z/M(ker L) -> Y/L(ker M) -> Y/L(X) -> 0.
The first map is z↦L(x) mod L(ker M) for any x with Mx=z. It is well-defined, and its kernel is exactly M(ker L).

Every coboundary on C is the restriction of one on A, so Y/L(X) is the cokernel of the ordinary cohomology restriction-difference map H¹(A,V)⊕H¹(B,V)→H¹(C,V). The amalgam Mayer–Vietoris sequence identifies this cokernel with H²(J,V), because H²(A,V)=H²(B,V)=0 for a free product of free and finite cyclic factors in characteristic zero (the same holds for infinitely many factors by the tree resolution over C). Similarly M(ker L) contains the entire coboundary subspace of Z¹(F,V), so
  dim Z/M(ker L)=dim coker[H¹(J,V)->H¹(F,V)].
Since F Zariski dense, dim V^F=0 and dim H¹(F,V)=D_F−3. Consequently, when H²(J,V) finite,
  δ_F=dim H²(J,V) + D_F−3 − rank[H¹(J,V)->H¹(F,V)].

For any finite window C₀→A₀,B₀ as above, restriction Y→Z¹(C₀,V) is onto (extend from a free-product factor by zero on others). The image L(ker M) restricts into the image of L₀^F, so δ₀^F≤δ_F. Thus the finite-window pin inequality implies
  rank[H¹(J,V)->H¹(F,V)] ≤ dim H²(J,V).

In fact restriction H¹(J,V)→H¹(A,V) is injective: Mayer–Vietoris starts with H⁰(C,V)=0, so H¹(J,V) injects into H¹(A,V)⊕H¹(B,V). If A restriction vanishes, B restriction vanishes on C by compatibility. Finite-index restriction H¹(B,V)→H¹(C,V) is injective in characteristic zero: subtract coboundary to make a cocycle zero on C, then the associated affine action of B has C fixing the origin, hence finite orbit of origin, whose average is a B-fixed point. Thus B cocycle also coboundary.

Finally, any finite-dimensional subspace E⊂H¹(A,V) injects under restriction to some sufficiently large finite free-product factor F with Zariski-dense natural image. Fix one such factor F_start (exists by Zariski density). Exhaust A by finite factors containing F_start. The kernels of restriction on E decrease and have trivial intersection: if every restriction of a cocycle is coboundary, the vector witnessing the coboundary on F_start is unique since V^F_start=0; subtracting it makes all larger restrictions zero, hence the full cocycle zero. Finite-dimensionality then gives a window with kernel zero.

**Conclusion.** For a full group J of the stated form whose degree-three adjoint trace tuples are pinned among the standard symmetric-power sums, finite-dimensionality of H²(J,V) forces
  **dim H¹(J,V) ≤ dim H²(J,V).**
In particular H¹(J,V) nonzero and H²(J,V)=0 would contradict rigidity. More generally h¹>h² with h² finite suffices; no finite-index induction or dimension varying with a window is required. The contradiction gives an actual nonstandard projective degree-two adjoint degree-three character, by the finite-window local dimension argument plus algebraic compactness.

An alternative direct formulation is that when δ_F<D_F−3 for just one old Zariski-dense factor, every finite subset of relations has an actual nearby projective representation changing at least one pinned trace, yielding a global exotic character by compactness.

## Limits

This concerns ordinary group cohomology of the actual full amalgam and is distinct from the known L² harmonic vanishing on infinite-volume mixed quotient spaces. Neither H² finite/zero nor h¹>h² is proved by density, NIU or infinite rank of the slices. In particular infinite-dimensional edge cohomology alone gives no inequality on these finite-dimensional global groups. The mixed GS branch still lacks a theorem supplying these ordinary cohomology hypotheses, or any other actual nonstandard character.


## Addendum: the individual restriction-defect bound is impossible in the actual finite-index, infinite-rank case

This explains why the joint upgrade is necessary, rather than merely an optional stronger estimate. Let B be an infinite-rank free product of free and cyclic order 2/3 factors and C≤B have finite index m>1. Keep the natural adjoint coefficient V, with B Zariski dense. Choose growing finite free-product factors B₁ of B containing a Zariski-dense core and a full finite set of coset representatives for C in B. Then C₁=C∩B₁ has index m in B₁ and is a free-product factor of C by the Kurosh subgroup theorem applied to B=B₁*B_rest. It is Zariski dense (finite index in B₁).

Write f,t₂,t₃ for the numbers of free, order-two, and order-three factors of B₁, t=t₂+t₃. Ordinary H¹(B₁,V) has dimension 3f+2t−3. Let W be the m-dimensional permutation module on B₁/C₁. Shapiro plus the tensor identity identify H¹(C₁,V) with H¹(B₁,V⊗W). The invariants of V⊗W under B₁ are zero by Shapiro in degree zero since V^{C₁}=0. For a finite cyclic factor generator of order n=2 or 3, its permutation on cosets consists of s fixed points and (m−s)/n cycles of length n. Each fixed point contributes dim V^{C_n}=1 to the invariant dimension of V⊗W; each n-cycle contributes dim V=3 because the twist around the cycle is the identity. Thus the invariant dimension for that cyclic factor is I_n=s+3(m−s)/n. For order two this is ≤3m/2; for order three it equals m.

A free generator's cocycle value is arbitrary in the 3m-dimensional module; a cyclic factor's cocycles are its coboundaries (finite group char0), dimension 3m−I_n. Subtract the 3m-dimensional global coboundary space. Therefore
  dim H¹(C₁,V)−dim H¹(B₁,V)
  =3(m−1)(f−1)+Σ_t(3m−I_n−2)
  ≥(m−1)(3f+t−3),
since for order two 3m−I_2−2≥(3/2)m−2≥m−1 for m≥2, and for order three the term is 2(m−1).

Finite-index restriction on H¹ is injective by affine orbit averaging. Hence the right side is a lower bound for dim coker[H¹(B₁,V)→H¹(C₁,V)] and grows without bound with the rank of B₁.

Now any finite free-product factor windows C₀≤C and B₀≤B containing C₁ and B₁, respectively, and C₀⊂B₀, have defect at least the same lower bound. Indeed C₁ is a free-product factor of C₀ (again Kurosh), so H¹(C₀,V)→H¹(C₁,V) onto; the image of H¹(B₀,V) restricts into the image from H¹(B₁,V) by the commuting restriction square. This gives a surjection on the respective individual cokernels. The identical argument gives an infinite-dimensional global individual cokernel.

Thus no cofinal-window bound on the one-vertex restriction defect of 25aa2b7f can hold in these genuine proper finite-index infinite-rank slices. This is NOT a disproof of the tower obstruction; only the **joint** relative defect (or genuinely different deformation construction) can plausibly stay bounded. The joint inequality above takes precisely this large common-edge rank into account.
