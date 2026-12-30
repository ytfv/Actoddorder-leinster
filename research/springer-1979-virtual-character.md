# Virtual conjugation and the free integral subgroup

Partial reduction for the dense finite-adelic branch of Springer 19.79, not a proof of existence of an exotic representation.

Let H be the faithful rational image, with the established uniqueness properties and no nontrivial finite quotients, and suppose H is dense in SL₂(A_f). Set Γ=H∩SL₂(Z). This is a commensurated Zariski-dense subgroup. Under the counterexample assumption it is virtually free of infinite rank and contains no nonidentity unipotent. We work with the free torsion-free finite-index subgroup F=Γ∩ker(SL₂(Z)→SL₂(F₃)), which is also commensurated by H and Zariski dense.

## 1. Extension of virtual-invariant characters

**Theorem.** Let F be any Zariski-dense commensurated subgroup of H. Suppose σ:F→SL₂(C) has Zariski-dense image and satisfies

    tr σ(h x h⁻¹) = tr σ(x)
    for h∈H and x∈F∩h⁻¹Fh.                      (VC)

Then the projectivization of σ extends uniquely to a representation H→PGL₂(C).

Proof. For h∈H, F_h=F∩h⁻¹Fh has finite index in F. Its image under σ is Zariski dense: a connected algebraic group cannot be a finite union of cosets of a proper closed subgroup. The same holds for the image of hF_hh⁻¹. Thus the two representations x↦σ(x) and x↦σ(hxh⁻¹) on F_h are irreducible. Equality of characters gives a conjugating matrix, unique modulo scalar by irreducibility; write A_h∈PGL₂(C) for its projective class.

For h,k∈H, restrict to the intersection of the finite-index subgroups F_k, F_hk and k⁻¹F_hk (where the last expression means k⁻¹ F_h k). More explicitly use F∩k⁻¹Fk∩k⁻¹h⁻¹Fhk. It is finite index in F by commensuration. On this subgroup the implementations of conjugation by hk and by h after k agree. Its σ-image remains Zariski dense, so uniqueness of the projective intertwiner gives A_hk=A_h A_k. Also A_f=[σ(f)] for f∈F. This proves extension and uniqueness. ∎

By uniqueness in dimension three, every Zariski-dense projective representation of H is conjugate to the projective rational inclusion (apply the adjoint representation). Consequently every σ as in the theorem has the same squared traces as inclusion on F.

Thus an exotic Zariski-dense σ of the free group F satisfying (VC) and differing in squared trace on just one fixed element would prove the desired contradiction in this branch.

A stronger sufficient condition on σ is that its trace depend only on the integral matrix trace of x∈F. Rational conjugation preserves the latter. This is a trace-algebra construction problem on the infinite-rank free group.

The test (VC) can be restricted to any generating family of H together with their inverses: implementation for products then follows exactly by restricting to triple finite-index intersections. In the prime-local generation of the dense branch, each H_p is an amalgam of adjacent vertex stabilizers; each vertex stabilizer is finitely many cosets of the corresponding edge stabilizer. One may therefore use Γ and finitely many extra coset representatives per prime (plus their inverses) as generating family.

## 2. A finite obstruction on free generators

Fix two noncommuting elements a,b∈F at which a candidate σ will be required to be irreducible and not monomial or finite, and fix x∈F at which the desired projective trace differs. More directly, one can enforce Zariski density by requiring σ to contain an infinite-order semisimple element with a generic eigenline configuration; this uses a countable family of polynomial inequations for absence of torsion, plus irreducibility and non-monomiality.

On a free basis of F, (VC) is a countable system of equalities of trace polynomials in independent determinant-one matrix variables. Require in addition that tr²σ(x)≠tr²(x) and that the image be Zariski dense. By the theorem and Springer uniqueness, this polynomial system with inequations is inconsistent over C. As before the countable Nullstellensatz gives a finite inconsistent subsystem (each inequation is represented with an auxiliary inverse variable). All the group words in that subsystem involve only finitely many free generators.

This gives a finite, unconstrained-free-group version of the missing rigidity phenomenon, in which the equations are only trace equalities of pairs of words virtually conjugate by rational matrices. Unlike a presentation of H, the ambient free group F has no relators. The needed fact is that such finite virtual trace constraints cannot enforce a fixed squared trace for a cusp-free infinite-index integral F. That fact is not proved. The existence of many unrelated free generators is not sufficient by itself, because the finite witness could constrain a fixed finite core.

Ordinary congruence reduction of F modulo p satisfies equality of traces for every virtual conjugation relation, but its restriction to a finite-index F_h can become reducible or trivial when h has a p-denominator. The extension theorem then fails: equality of traces need not give conjugacy of nonsemisimple representations and the projective intertwiner need not be unique. This is why simple reduction is not a solution.

## 3. An additional cusp-orbit obstruction

Adelic density gives SL₂(Q)=H SL₂(Z), hence the right coset action identifies X=H\SL₂(Q) with Γ\SL₂(Z) as an SL₂(Z)-set.

Write U(Q) for the additive upper unipotent group, U(Z) its integral subgroup. Unipotent-freeness of H implies that the right action of U(Q) on X is free: a stabilizing nonidentity unipotent would be conjugate into H. Consequently each U(Q)-orbit decomposes into U(Z)-orbits indexed by Q/Z, and more generally into U(Z[1/S])-orbits indexed by Q/Z[1/S].

The identification X/U(Z)=Γ\SL₂(Z)/U(Z) identifies integral-unipotent orbits with Γ-orbits of primitive integer column vectors. Similarly X/U(Q) identifies full-unipotent orbits with H-orbits of nonzero rational column vectors. Thus every H-orbit on nonzero rational vectors meets primitive integer vectors in infinitely many distinct Γ-orbits (indeed one for each element of Q/Z after choosing a base coset). In particular a finite number of cusp orbits for Γ cannot occur in a unipotent-free counterexample.

These results sharpen the dense-branch obstruction but do not settle the construction of an alternative character, or the existence of a nonidentity unipotent.
