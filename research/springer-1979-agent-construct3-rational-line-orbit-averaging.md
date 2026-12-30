# Finite rational-line orbit obstruction via invariant averaging

This is an actual local-density consequence about the projective orbit structure of a hypothetical NIU H. It does not show a short moving stabilizer word or force a unipotent by itself.

## 1. Averaging over a commensurated subgroup

Let H act on a set X, and let A≤H be commensurated. Assume A acts freely on X and has finitely many orbits. For every finite-index subgroup A'≤A, every A-orbit splits into [A:A'] many A'-orbits. Thus for any real-valued function f on X invariant under A', the uniform average of its values over A'\X is well-defined. Refining to a further finite-index subgroup does not change this average because every orbit splits equally.

More generally one may permit f invariant under any subgroup commensurable with A, since a common finite-index refinement compares averages. This defines a positive normalized linear functional I on the space of all such virtually invariant functions.

The functional is H-invariant: if f is invariant under A', then x↦f(hx) is invariant under h⁻¹A'h, and h identifies its orbit set bijectively with the orbit set of A'. A common finite-index refinement justifies using the same I. No amenability of H or finite generation of A is assumed.

The same construction works if stabilizers are finite and total weighted orbit mass is finite: weight each orbit by 1/|A_x|. For a finite-index refinement A', the total weight of the refined orbits within A/S is [A:A']/|S|, by counting the double cosets A'\A/S, so normalized averaging remains unchanged. In the rational projective application below free stabilizers suffice.

## 2. Local projective action rules out the finite-orbit case

Suppose H≤SL₂(Q) has dense image in G_p=SL₂(Q_p), and A is commensurated and bounded in G_p. Let X⊂P¹(Q) be nonempty and H-invariant, on which projective A acts freely. Then A has infinitely many orbits on X.

Otherwise construct I as in §1 (projectivize the groups to remove central signs). Every locally constant function on P¹(Q_p), restricted to X, belongs to its domain. Indeed the compact closure of A acts continuously on the compact projective line; the stabilizer of any finite clopen partition is open in this compact closure. Its intersection with A has finite index and preserves the function.

Thus I defines a positive normalized functional on the locally constant functions of P¹(Q_p). Including constants and using the sup-norm bound given by positivity, extend by density to all continuous functions, giving a probability measure. H-invariance of I gives H-invariance of this measure, hence G_p-invariance by the density of H and continuity of its action.

But G_p has no invariant probability measure on its projective line. A p-hyperbolic element has north-south dynamics and any invariant probability must be supported on its two fixed points: compact neighborhoods away from these points can be split into finitely many sets with disjoint infinite forward/backward translates (or use recurrence under the element). Two hyperbolic elements with disjoint fixed-point pairs then exclude any common invariant probability. Contradiction.

Nonempty H-invariant X is dense in the p-adic projective line because H is dense and G_p is transitive, but the extension of I above only needs the sup-norm bound and constants.

## 3. Application to the integral section of actual H

Let Λ=H∩SL₂(Z). It is commensurated by H: rational conjugation preserves integrality on a principal congruence subgroup after clearing denominators in both directions. It is bounded at every finite prime.

If H is NIU, projective Λ acts freely on P¹(Q). Indeed an integral determinant-one matrix with rational eigenline has a rational algebraic-integer eigenvalue whose inverse is also integral, hence eigenvalue ±1. Its trace is ±2. Unless the matrix is scalar, either it or its square gives a nonidentity trace-two unipotent, excluded. Thus every rational line stabilizer of projective Λ is trivial.

Applying §2 with X=P¹(Q) and any prime where H is locally dense gives:

  [actual consequence] Λ has infinitely many orbits on the rational projective line.

In particular the hypothetical NIU integral section cannot have finitely many rational cusp-orbits, even if it is infinitely generated. This uses only commensuration/local density/NIU, not the full irreducible-character uniqueness. It cannot by itself settle the Springer question because no theorem forces that section to have finitely many orbits.

One can also recover a numerical cocycle obstruction in the finite-orbit hypothetical: for primitive integer representatives v_x write h v_x=λ_h(x) v_{hx} up to sign. The functions v_p(λ_h(x)) are invariant under Λ∩h⁻¹Λh and form a cocycle. I would yield an additive homomorphism H→R, hence zero by perfectness. At a prime of full Λ compact density (available outside finitely many exceptions if Λ contains a finitely generated Zariski-dense subgroup), the average of this cocycle for h=k₁diag(p^m,p^{-m})k₂, m>0, is strictly negative: for uniform primitive p-directions the second coordinate is a unit with probability p/(p+1), yielding valuation −m, and otherwise the valuation is at most m. This is another contradiction, but the invariant-measure argument above is stronger and does not need full compact density or perfectness.

## 4. Remaining gap

The finite-orbit averaging argument does not extend automatically when Λ has infinitely many rational-line orbits. Uniform normalized averaging then does not exist; counting on finitely supported functions is not a probability on the full space. An invariant mean on an appropriate full virtual-orbit function space would suffice, but neither no finite quotients nor full complex representation uniqueness has been shown to force such a mean or any finite-orbit condition.

This gives a restriction on the actual projective orbit structure, not a construction of projective collisions among short moving-shear cosets. The main unipotent/word-length target remains unresolved.
