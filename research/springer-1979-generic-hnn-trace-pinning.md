# A generic unipotent-free coupled trace-pinning extension

Partial construction for Springer 19.79. Unlike independent single-word adjunctions, genuinely coupled conjugacy equations can force a fixed core trace. We give a faithful unipotent-free realization over a rational function field contained in C, with finite-pattern rational specializations. We do not prove that a rational specialization remains unipotent-free or faithful on the whole group, nor do we construct Springer uniqueness.

## 1. Generic HNN lemma

Let K≤SL₂(L) for a countable subfield L of C be torsion-free and unipotent-free, with cyclic centralizers of every nonidentity element. Suppose a,b∈K generate maximal cyclic subgroups, are conjugate by an invertible matrix h over L (h a h⁻¹=b), and are not conjugate to each other or each other's inverses inside K.

Their maximal cyclic subgroups are malnormal and nonconjugate, by the argument in the cyclic-amalgam note: an intersection after conjugation forces the corresponding eigenline pairs equal; a group element inverting a torus would have order four and is forbidden. Both a,b have two distinct eigenlines.

Choose a split eigenbasis P for a over a finite extension of L, with a's eigenvalues denoted λ,λ⁻¹. Put Q=hP, so Q is the corresponding ordered eigenbasis of b. Define

    s = h (I+z a)

with independent transcendental z. First suppose h has determinant 1. The matrix (I+za) need not have determinant 1; for a stable letter in SL₂, use instead the rational norm-one centralizer matrix

    D_a(z) = (I+z a)(I+z a⁻¹)⁻¹,
    s = h D_a(z).

Its determinant is 1 because tr(a)=tr(a⁻¹). In the P-basis its eigenvalues are R(z),R(z)⁻¹ where

    R(z)=(1+z λ)/(1+z λ⁻¹).

This is nonconstant since λ≠λ⁻¹; write r=R(z), which is transcendental over the coefficient field enlarged by P,Q,λ. If h∈SL₂(L), then s∈SL₂(L(z)). All uses below involve actual rational determinant-one transporters. A GL₂ transporter can also be scalar-normalized over a finite extension if needed over C.

The defining HNN relation is s a s⁻¹=b. We claim the natural homomorphism

    K*_{s a s⁻¹=b} → <K,s> ≤ SL₂(L(z))

is faithful and its image unipotent-free.

Use the HNN normal form theorem. Every element is conjugate into K or has a cyclically reduced representative

    s^{ε₁} k₁ ⋯ s^{ε_d} k_d,   ε_i∈{+1,−1},  d>0.

In the indicated eigenbases s=Q diag(r,r⁻¹)P⁻¹ and s⁻¹=P diag(r⁻¹,r)Q⁻¹. For each occurrence of s^{+1}, select the leading r coordinate 1; for s^{−1}, select coordinate 2. The coefficient of r^d in the trace is a cyclic product of precisely one indicated entry of the matrix for each k_i between the incoming and outgoing eigenbases.

There are four cases:
* (+,+) gives (P⁻¹ k_i Q)₁₁. If zero, k_i maps one b-eigenline to an a-eigenline;
* (−,−) gives (Q⁻¹ k_i P)₂₂. If zero, k_i maps one a-eigenline to a b-eigenline;
* (+,−) gives (P⁻¹ k_i P)₁₂. If zero, k_i preserves an a-eigenline;
* (−,+) gives (Q⁻¹ k_i Q)₂₁. If zero, k_i preserves a b-eigenline.

The first two cases are impossible: mapping such a line makes the conjugate of one generator share an eigenline with the other; since K has no nonidentity unipotents they commute, and their maximal cyclic condition forces conjugacy to the other generator or its inverse. The last two cases mean k_i centralizes a or b respectively, since otherwise the triangular commutator would be a nonidentity unipotent. They are precisely the forbidden Britton pinches. Cyclic reduction excludes them also at the cyclic wraparound. Thus every factor is nonzero. The trace is a nonconstant Laurent polynomial in r, transcendental over the coefficient field, and especially not ±2. This proves faithfulness and unipotent-freeness; conjugates into K retain the original traces.

The Bass–Serre action has trivial stabilizer of every path of two distinct edges: at a vertex both associated cyclic subgroups are maximal cyclic and malnormal, and the two types are nonconjugate. The same is true of distinct cosets of a single edge type. Thus the HNN extension is torsion-free (finite-order elements are elliptic and conjugate into K) and all nontrivial centralizers are cyclic, by the same axis/fixed-edge argument as for cyclic amalgams. Centralizers of old elements are unchanged: their fixed sets are single vertices or a single edge, with centralizer contained in the old vertex group or its maximal cyclic edge subgroup. In particular no old primitive root is enlarged.

## 2. Enforcing finitely many equal-trace constraints without adjoining parabolics

Use the cusp-free trace-rigidity test of springer-1979-cusp-free-trace-rigidity-test.md. Let A=U(2), B=L(2), C=AB⁻¹, F₀=⟨A,B⟩ and F=[F₀,F₀]≤SL₂(Z). This is torsion-free free of infinite rank and contains no parabolic or unipotent elements. The previous proof showed that a Zariski-dense representation σ:F→SL₂(C) with trace invariant under F₀-conjugation and the six prescribed commutator trace equalities is projectively the rational inclusion.

Fix a hyperbolic element x∈F, for instance [A,B], and choose specific density witnesses for the inclusion: nonreducibility of a pair, noncommuting squares, and infinite order of a specified element. These are polynomial inequations as in the virtual-character note. The system consisting of F₀-invariance trace equalities, the six extra trace equalities, density inequations, and the condition that tr² σ(x) differs from the natural tr²(x) is inconsistent. As F is countable and free, the countable Nullstellensatz gives a FINITE inconsistent subsystem in finitely many free generator matrices. Include all words occurring in these finite conditions. Consequently, a finite family of equal-trace constraints on a finite-rank free subgroup suffices to pin tr²(x) on the neighborhood where the finitely many selected inequations stay nonzero.

For every F₀-conjugacy equality selected, compare y and k y k⁻¹ for y∈F, k∈F₀. If y=1 it is automatic; otherwise write y=a^m with a generating the maximal cyclic centralizer of y in F. Then k a k⁻¹=b generates that of the conjugate, because k normalizes F. Both roots are in F and have the same trace; enforcing conjugacy a~b implies the selected equal-trace equation on their powers. For any of the selected six extra equalities from the preceding note, the compared commutator words are not proper powers (their cyclic syllable pattern in a free basis has length four with opposite nonzero exponents). Thus they generate maximal cyclic centralizers in F. That note exhibited actual rational determinant-one transporters for all six. Include all these roots in the finite word list and take a finite-rank free FACTOR K of F containing the list (choose a finite subset of its free basis supporting all words); cyclic maximality is unchanged.

Starting with this rational cusp-free K, impose each trace equality not as an abstract scalar equation, nor by adjoining the parabolic A,B, but by a separate HNN conjugator identifying the corresponding two maximal cyclic generators. At any step, if the generators are already conjugate to each other or each other's inverses in the current abstract group, the trace equality is automatic in every representation and no relation needs to be added. Otherwise they are nonconjugate maximal cyclics (old centralizers are preserved) and the lemma applies with a fresh transcendental variable. Their specified natural matrices are unchanged rational matrices from K; the transporters used in the lemma are exactly the rational matrices described above, but the new stable letters are generic twists by D_a(z), not those untwisted parabolics.

The resulting finite HNN chain G is faithfully realized over a rational function field, torsion-free and unipotent-free, and contains the original rational K. Every representation of G satisfies the finite family of trace equalities on K, since HNN conjugation preserves trace and powers. In a neighborhood of the generic natural representation, the finitely many density inequations in the finite obstruction are still nonzero. Hence tr²(x) must be its natural value throughout that neighborhood. Since the natural tr(x) is nonzero, tr(x) itself is locally pinned. On the unrestricted free K-representation space, this trace is nonconstant in every neighborhood (the word x is nontrivial, and identity versus Schottky tuples give distinct trace values). The restriction map of G-representations to K-representations is therefore not locally open. This explicitly illustrates the genuinely coupled/singular phenomenon that independent word adjunctions cannot supply.

The stable letters are typically transcendental, and mixed words involving them have transcendental traces by the leading coefficient computation. Thus G is not itself the rational image required by Springer. But for any finite list of nonidentity/nonunipotence inequalities, and the finite density inequations, all these rational-function inequalities can be specialized simultaneously to rational parameter values outside a finite algebraic bad locus. The exact HNN conjugation equations and the trace-pinning implication survive this finite-pattern rational specialization. The infinitely many other inequalities/relations need not survive, and we do not claim a faithful unipotent-free rational specialization.

## 3. Remaining limitations

This construction avoids the earlier obstruction that the actual parabolic A,B cannot lie in an unipotent-free group: we replace a finite list of their induced trace equalities by independent generic stable letters, not the parabolics themselves. It also avoids claiming that the corresponding untwisted rational transporters commensurate the full infinite-rank subgroup F.

It establishes a critical coupled extension in the generic complex setting, rather than just a nonconstant word-image relation. What is still missing for Springer is preserving all word inequalities in an actual rational representation and rigidifying every subsequently adjoined element and all irreducible degrees. Finite-pattern rational feasibility by itself does not guarantee such specialization.
