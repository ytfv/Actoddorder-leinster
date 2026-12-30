# Commensurator-invariant virtual irreducibles of one local vertex group
30 Dec 2026. New obstruction using uniqueness in higher dimensions; no unipotent witness obtained.

Let H be the rational image, dense locally, with no finite quotient and with the original irreducible-spectrum condition. Fix a prime p and let A=H∩SL₂(Z_p). This is commensurated by H: A∩hAh⁻¹ has finite index in A and hAh⁻¹, since the corresponding compact-open groups do.

A virtual representation class of A means a representation of a finite-index subgroup, taken up to equivalence on a further finite-index subgroup. H acts on such classes by conjugation using the finite-index intersections. Let τ:A→GL(W) be irreducible with connected reductive Zariski closure. Then its restriction to any finite-index subgroup remains irreducible. The same arguments work if τ is initially defined only on a finite-index subgroup.

**Theorem.** If the H-orbit of the virtual class of τ is finite, then τ is projectively algebraic: on its domain, its projection to PGL(W) is conjugate to the projection of a standard symmetric power of the rational natural representation. In particular a connected-reductive, irreducible, non-projectively-algebraic local representation whose virtual class has finite H-orbit would contradict Springer's hypothesis. Finite orbit, not existence of a global representation a priori, is enough.

**Proof.** H has no nontrivial finite quotient, so every finite orbit of any H-action is pointwise fixed. Thus for each h∈H there are a finite-index subgroup L_h≤A∩h⁻¹Ah and an invertible operator T_h on W satisfying

    T_h τ(x) T_h⁻¹ = τ(hxh⁻¹)   for x∈L_h.

Any two choices of T_h differ by scalar: intersect their finite-index domains and apply Schur's lemma, since τ remains irreducible there by connectedness of its closure. For g,h, work on the common finite-index subgroup L_h ∩ L_gh ∩ h⁻¹ L_g h (intersect with A where needed). Both T_g T_h and T_gh intertwine the same action, so differ by scalar. Thus h↦[T_h] gives a genuine homomorphism π:H→PGL(W). It agrees with the projectivization of τ on A (take T_a=τ(a)).

Take the ordinary representation α of H on End(W) by conjugation through π. Its restriction to A has connected reductive algebraic closure: this closure is the image of the connected reductive closure of τ(A) under the algebraic conjugation map. By the local-to-global algebraic closure theorem (springer-1979-amalgam-irreducible-restriction.md), the full closure α(H) is this same connected reductive group. In particular α is completely reducible over C.

Now all-dimensional uniqueness for H implies α is a direct sum of symmetric-power representations of the rational natural representation, after a single conjugation. Therefore it extends to an algebraic representation of SL₂(C). Its image lies in the closed algebraic subgroup of GL(End(W)) given by conjugation by PGL(W), by Zariski density of H and the fact that α(H) lies there. This subgroup is isomorphic to PGL(W). Inverting that isomorphism supplies an algebraic homomorphism SL₂(C)→PGL(W) extending π. Such an algebraic projective representation lifts to an ordinary algebraic representation SL₂(C)→SL(W) (the simply connected semisimple group SL₂ lifts through the central isogeny SL(W)→PGL(W); equivalently lift the Lie algebra homomorphism and integrate the resulting finite-dimensional sl₂-module). Since π(A) acts irreducibly on W in the projective sense, the lift must be irreducible: an invariant subspace for the lift would be invariant under τ(A), whose matrices differ from those lift matrices only by scalars. Thus the lift is Sym^(dim W−1), proving the claim.

## Scope and concrete target

This narrows the search to an abstract representation τ of a single commensurated vertex group (or a finite-index subgroup), with irreducible connected reductive closure, finite orbit under rational commensurations coming from H, and not projectively a symmetric power. Constructing a global nonstandard H-representation then follows automatically even if τ does not linearly extend; its projective extension and conjugation representation suffice.

Finite-image representations of A give only trivial virtual classes. Continuous representations of its p-adic compact closure into GL_d(C) have finite image and likewise do not work. Embedding the p-adic coefficient field into C fixes every rational matrix entry and recovers the natural representation, so that route is projectively algebraic. A genuinely new invariant virtual class remains to be found.
