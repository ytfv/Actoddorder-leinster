# The finite-adelically discrete branch of Springer 19.79

This is a partial reduction, not a proof of the conjecture.

Retain the established rational image H ≤ SL₂(Q), with no nontrivial finite quotients, Zariski dense, and dense in SL₂(R) and in SL₂(Q_p) for every p. A companion note proves the dichotomy for its finite-adelic closure. Here we study the discrete branch.

## 1. Equivalent formulations of discreteness

Write K_f = ∏ₚ SL₂(Z_p), a compact open subgroup of SL₂(A_f). Then the following conditions are equivalent:

* H ∩ SL₂(Z) is finite;
* H is discrete in SL₂(A_f);
* every h in H whose trace is integral has finite order.

For the first implication, H∩K_f is finite. An identity neighborhood in K_f omitting its nonidentity elements intersects H trivially. A discrete subgroup of a Hausdorff topological group is closed: choose an identity neighborhood U with U⁻¹U meeting the subgroup only in 1, so each translate of U contains at most one element of the subgroup. Its intersection with a compact set is finite. This establishes the second condition.

For the next, suppose tr(h)=t∈Z. Cayley–Hamilton gives h²−t h+I=0 and h⁻¹=tI−h. Every integer power of h belongs to Z I + Z h. Choose a positive integer D clearing the entries of h. All powers lie in the compact set of matrices in D⁻¹∏ₚ M₂(Z_p) of determinant 1, viewed in the restricted product. Thus the powers form a finite set by discreteness, and h is torsion.

Finally, if every integral-trace element has finite order, every element of H∩SL₂(Z) has finite order. The kernel of reduction modulo 3 in SL₂(Z) is torsion-free (Minkowski's lemma), so reduction modulo 3 embeds H∩SL₂(Z) into the finite group SL₂(F₃). This returns to the first condition.

A finite-order rational determinant-one matrix has trace in {−2,−1,0,1,2}. Trace 2 occurs for torsion only at I. Consequently the discrete branch has no nonidentity unipotents, and every infinite-order element is hyperbolic on at least one Bruhat–Tits tree.

In particular, producing **any** infinite-order element of integral trace, for example one with |tr(h)|>2 an integer, would rule out the entire discrete branch. This is strictly weaker than the final unipotent target.

## 2. Geometry of finite stages

Let L≤H be finitely generated. Its generators have denominators supported in a finite set S, so L⊂SL₂(Z[1/S]). The action of L on ∏_{p∈S} T_p, where T_p is the Bruhat–Tits tree of SL₂(Q_p), is proper: the stabilizer of each product vertex is contained in a compact subgroup of the finite adeles, and hence finite. Since every finite subgroup of SL₂(Q) preserves an integral lattice (take the sum of its translates of Z²), reduction modulo 3 after conjugacy embeds it in SL₂(F₃). Vertex stabilizers have order uniformly bounded by 24. Selberg's lemma also gives a finite index torsion-free subgroup of each L, acting freely on product vertices.

Thus all finite stages of a discrete-branch counterexample are groups acting properly on finite products of locally finite trees (with possibly unbounded number of factors). No cocompactness of these actions is established. A minimal nonempty finite S with H∩SL₂(Z[1/S]) infinite gives a commensurated subgroup discrete in every factor p∈S, since its intersection with SL₂(Z_p) is the finite group H∩SL₂(Z[1/(S\{p})]). This subgroup is virtually free, by its proper action on a single tree with uniformly bounded finite vertex stabilizers and residual finiteness of the localized-integral group: choose an odd prime q outside S, reduce modulo q and use torsion-free congruence kernel. This does *not* say the larger finite stages are virtually free.

## 3. Why this does not yet contradict finite-stage rigidity

A product-of-trees action alone is insufficient to construct a fixed-dimensional exotic representation. Even irreducible lattices in products of trees can be representation-rigid, and discreteness in each factor separately must not be confused with discreteness of the joint product action. A finite stage may act properly on the product while every relevant individual projection is indiscrete. No argument that all such rational groups are virtually free, locally limit groups, or virtually special follows from the proper action.

The representation-theoretic finite-stage contraction established in the other notes excludes all exhaustions by virtually free groups and many other geometric classes. To eliminate this branch it would suffice to prove that any H as above, discrete in A_f, admits some fixed finite set F such that for every sufficiently large finitely generated L≥F there is a finite-dimensional representation (dimension bounded independently of L) whose restriction to F is not among the permitted symmetric-power sums. This is precisely where the geometric argument stops.

Relevant literature checked: Fisher–Mj–van Limbeek, *Commensurators of normal subgroups of lattices*, Theorem 1.3 (requires normality in a lattice); Brody–Fisher–Mj–van Limbeek, *Greenberg–Shalom's commensurator hypothesis and applications* (general infinitely generated rank-one case remains conditional); Fisher–Larsen–Spatzier–Stover, *Character varieties and actions on products of trees*, arXiv:1605.05163 (investigates the difficulty of proper actions of surface groups on finite products of locally finite trees). None supplies the missing bounded-dimensional representation.

The finite adelic distinction is useful: forcing an infinite-order integral trace rules out this branch; if that can be proved, the remaining problem is the adelically-dense branch with infinite integral section and exact factorization H SL₂(Z)=SL₂(Q).
