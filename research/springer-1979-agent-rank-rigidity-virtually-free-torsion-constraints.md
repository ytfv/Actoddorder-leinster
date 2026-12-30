# Split rational NIU local rigidity: fixed-word flexibility of virtually free groups and torsion constraints

The task was to find a finitely generated Zariski-dense NIU subgroup of SL2(Q) with isolated natural complex character, or prove a genuine obstruction. No such counterexample is found. The following stronger fixed-word result is unconditional, and covers more than merely the dimension of a virtually free group's character variety.

## 1. Every infinite-order word varies in the natural component of a virtually free rational group

**Theorem.** Let H≤SL2(Q) be finitely generated, Zariski-dense and virtually free. For every infinite-order g∈H, there are arbitrarily small complex determinant-one deformations of the inclusion whose traces at g are not constant. Thus the natural character is not isolated, and even a fixed infinite-order element of a core cannot have its trace pinned on the natural component by enlarging to any virtually free rational stage.

**Projective free-product structure.** Put P=H/(H∩{±I}), viewed faithfully in PSL2(R). Finite subgroups of PSL2(R) are cyclic, and in P their nontrivial orders can only be 2 or 3 since rational SL2 matrices have noncentral finite orders 3,4,6. By the classical Karrass–Pietrowski–Solitar theorem, a finitely generated virtually free group is a finite graph of finite groups. All nontrivial vertex and edge groups here are C2 or C3. Any nontrivial edge inclusion must be an isomorphism onto both incident vertex groups (prime orders). Within every connected component of nontrivial edges, collapse a spanning tree of isomorphic edge groups. Each remaining loop stable letter normalizes the common finite cyclic group. But in PSL2(R) the normalizer of a nontrivial finite cyclic group equals its compact circle centralizer: such a rotation has a unique fixed point in H², and orientation-preserving isometries fixing that point are rotations. Therefore every loop stable letter commutes with the cyclic group. This component group is C_m × F_r, and r≤1 because the faithful image of the F_r factor lies in an abelian centralizer. The remaining trivial edges express P as a free product of finite cyclic groups C2,C3, groups C_m × Z, and infinite cyclic free factors (combine the latter into a free group if desired).

**Deform a single word.** If g-bar is conjugate into an infinite cyclic or C_m×Z factor, its infinite-order coordinate is a nonzero exponent of the infinite generator. Deform this generator in its complex centralizer torus when the factor has torsion, or directly as a matrix in the infinite cyclic case. For a noncentral semisimple generator, vary its nonzero eigenvalue; for a parabolic generator in the infinite cyclic case, a small perturbation changes its trace, and traces of nonzero powers change by the nonconstant Chebyshev polynomial. Thus tr²(g-bar) varies.

Otherwise g-bar has a cyclically reduced form involving ≥2 free factors. Select one factor F appearing in it and combine all other factors into G. Up to cyclic conjugation the word is

    a1 b1 ... ak bk,  a_i∈F−{1}, b_i∈G−{1}.

Choose SL2 lifts of the natural projective syllable matrices, none central. In a generic common basis all selected a_i upper offdiagonal and b_i lower offdiagonal entries are nonzero (each vanishing condition is proper algebraic). Conjugate the entire representation of F by diag(t,t^-1), leave G fixed. This defines a projective representation for every nonzero complex t. The trace of the lifted word is a Laurent polynomial in t whose coefficient at t^(2k) is

    product_i (a_i)12 (b_i)21 !=0.

Indeed the unique highest-power term uses the upper offdiagonal summand of every conjugated a_i, and E12 b E12 = b21 E12. Thus trace and trace² are nonconstant, including in any neighborhood of t=1.

**Lift back to H.** Choose lifts of a finite generating set of H continuously near its natural SL2 matrices along the projective deformation. A finitely generated virtually free group is finitely presented. For every relator the lifted matrix is ±I continuously, initially I, hence remains I on a sufficiently small connected parameter neighborhood. Consequently these are honest SL2 representations of H, and their squared traces agree with the varying projective squared traces.

This proof avoids relying on nonzero H¹ alone (which in general need not imply actual local character deformation), and shows variation of every chosen infinite-order g, not just some word.

## 2. Real-discrete rational NIU groups: no rigid orbifold and uniform torsionfree cover

Let H≤SL2(Q) be finitely generated, Zariski-dense and discrete in SL2(R), with no nonidentity unipotents. Its projective Fuchsian group has finite-type orientable orbifold core. All cone orders are 2,3 as above; there are no cusps by NIU. The real hyperbolic deformation space has dimension 6g−6+3b+2n for genus g, geodesic boundary count b, cone count n, in the nonelementary hyperbolic case. A rigid compact genus-zero signature would require exactly three cones, but three cone orders each ≤3 have reciprocal sum ≥1, not hyperbolic. All other nonelementary signatures give positive dimension. The standard marked Fricke deformations lift locally to SL2H as before, so its natural complex character is nonisolated. See Goldman on Fricke coordinates (https://arxiv.org/abs/0901.1404) and standard Fuchsian orbifold Teichmüller theory.

There is a useful uniform index bound, avoiding any appeal to an arithmetic congruence prime shared by all stages:

**Lemma.** Such an H has a subgroup of index at most 120 isomorphic to a finitely generated free group or a closed orientable surface group (in particular residually free).

For an orbifold with boundary the projective group is a free product of finite cyclic groups C2,C3 and a free group; choose images of exact orders in A5, yielding torsionfree kernel index≤60. For a closed orbifold of genus ≥1, choose exact-order images for cone generators in A5 and choose the first handle commutator to cancel their product, because every A5 element is a commutator. This last fact is elementary here: 3- and 5-cycles are commutators of two double transpositions using dihedral normalizers and the bijectivity of squaring in the odd-order cycle; double transpositions are commutators of a 3-cycle and an involution in A4.

For genus zero, one needs exact-order cone images with product identity in A5. Counts of each order can be paired using inverse pairs; odd counts ≥3 can be handled by a triple of equal 3-cycles or by the three distinct involutions of a Klein four, with remaining inverse pairs. If exactly one order-2 cone remains and at least two order-3 cones, express its involution as a product of two order-3 elements in A4, or three by replacing one order-3 factor by two copies of its square. Use two or three depending on parity of the count and pair the rest. If exactly one order-3 cone remains and at least two order-2 cones, express its 3-cycle as a product of two involutions in A5 (dihedral order-6 normalizer), or three by splitting one involution in a Klein four; pair the rest. The impossible small counts do not give a hyperbolic signature. Thus a torsionfree kernel of index≤60 always exists, since every finite-order element in a Fuchsian orbifold group is conjugate into a cone cyclic group.

Lift this projective kernel to H. The central double extension of a free group splits automatically. For a closed orientable surface holonomy in PSL2(R), its obstruction to lifting to SL2(R) is the Euler class mod 2, zero because the Euler number is ±(2g−2). If H contains −I, its preimage is the full central extension and one can take the splitting subgroup with extra index 2; otherwise projection is already an isomorphism. This proves 120.

The indexed subgroup is residually free (closed orientable surface groups are classical limit groups). This enables the earlier bounded-index induced-trace variation argument for a chosen infinite-order word, even without proving it varies on the natural component.

## 3. Obstructions to finite-order-relator rigidity constructions

### 3a. Torsion pairs in actual SL2(Q)

Two noncentral finite-order rational matrices X,Y whose product also has finite order must commute. If their product is central, this is immediate. Otherwise all three traces x,y,z belong to {0,±1}; the Fricke quantity

    Delta=x²+y²+z²−xyz−4

is ≤0. But two real elliptic matrices with distinct fixed points in H² have

    Delta=4 sin²(alpha) sin²(beta) sinh²(d)>0,

where alpha,beta are their rotation half-angles and d the distance of the fixed points (direct calculation in a basis centered at one point, conjugating the other along a geodesic). Thus their fixed points coincide, so the rotations commute. The same conclusion applies to finite-order products X^r Y^s of noncentral powers, since these have the same respective fixed points.

Consequently any proposed dense rigid construction from torsion generators with pairwise torsion-product constraints along a connected graph collapses to one torus. If the graph is disconnected and these are the only relations, free-product bending is available. This does not handle arbitrary longer-word relators.

### 3b. Rational split reflection triangles in PGL2(Q) are impossible

One might enlarge the torsion angle repertoire by using orientation-reversing projective rational involutions, then take the finite-index determinant-square kernel to get SL2(Q). Nevertheless, three distinct such involutions with all three pair products finite order must have concurrent mirror lines.

Otherwise their three pairwise-intersecting geodesic mirrors bound a compact hyperbolic triangle. For a finite-order rational projective matrix the rational number tr²/det=4 cos²(pi k/n) forces projective order n∈{2,3,4,6} (apart from identity), by the degree of a primitive n-th root of unity. For these orders the two possible geometric interior angles are pi/n and its supplement. No obtuse supplement can occur in a hyperbolic triangle all of whose remaining angles are at least pi/6: the smallest possible obtuse supplement is 2pi/3, already yielding sum≥pi. Thus this triangle is a compact Coxeter triangle.

Its orientation-preserving triangle subgroup is a cocompact Fuchsian lattice. Choose SL2 lifts of its standard two elliptic generators; their product is also finite-order projectively, and their three traces are algebraic integers (sums of roots of unity). Every word trace is an integer polynomial in these three traces. The determinant squareclass image of the finitely generated rational projective triangle group is finite (generated by finitely many squareclasses), so its orientation-preserving determinant-square kernel has finite index. Its SL2(Q) lifts have rational traces, which by the polynomial identity are algebraic integers and hence integers.

A Zariski-dense rational subgroup with all traces integers is conjugate into SL2(Z). Proof: choose four group matrices forming a Q-basis of M2(Q). Pairing against these by tr(XY) is nondegenerate, and all group matrices pair integrally. Their Z-span therefore lies in a fixed rank-four lattice, and is a finitely generated additive ring. Its action on Z² gives an invariant full lattice in Q², on which the matrices act invertibly. A real cocompact lattice contained in SL2(Z) must have finite index by covolume multiplicativity, but such a finite-index subgroup contains parabolics, contradiction.

Thus no nonconcurrent triangle clique of finite-angle rational reflections exists. In a constraint graph built as a 2-tree (starting with intersecting mirrors and repeatedly adding a mirror making finite angles with both endpoints of an existing edge), concurrency propagates at each step, giving no dense representation. A triangle-free or nonchordal overconstrained angle graph is not excluded; all-word NIU for any putative dense rational rigid example would still require proof. The obstruction here is precisely why the familiar compact triangle arithmetic constructions over a rational trace field may live in a quaternion division algebra rather than the split matrix algebra.

## 4. Consequence conditional on Greenberg–Shalom, and actual remaining gap

Source: Brody–Fisher–Mj–van Limbeek, *Greenberg–Shalom's commensurator hypothesis and applications*, https://mathweb.tifr.res.in/~mahan/gscomm.pdf , Proposition 4.1 and proof of Theorem 6.2. Assuming GS, a finitely generated rational Zariski-dense group has a singleton discrete projection or, on a minimal multi-factor discrete projection, is an irreducible lattice. In the split rational case the latter is arithmetic of split type over Q by product arithmeticity and the rational adjoint trace field, hence contains nontrivial unipotents (equivalently the same arithmetic reduction as their Theorem 4.8). Thus a split rational NIU group would have singleton discrete projection and fall into the virtually free or real-discrete cases above.

In particular, a rigid natural split NIU example would already be a counterexample to this consequence of GS. Conversely, under GS every finitely generated stage of a hypothetical Springer NIU image would be uniformly virtually residually free (index≤120 by the preceding lemma, and the analogous finite-graph finite-cyclic argument in the virtually free case). The previously proved bounded-index trace-variation criterion would then contradict uniqueness of irreducibles. Even unconditionally, any cofinal family of virtually free stages is now ruled out directly in degree 2 via Section 1.

The literature search located no unconditional theorem excluding all rigid split rational NIU groups and no explicit such example. Known rigid rational-trace arithmetic examples using quaternion division algebras do not embed faithfully in SL2(Q) with that character; known split arithmetic rigid examples have unipotents. The genuinely new unresolved class is a finitely generated rational NIU group nondiscrete in every active local factor, with nonabelian commensurated vertex stabilizers and no established natural trace deformation. No proof of rigidity or nonrigidity for this whole class is claimed.
