# Length multiplicity: finite simultaneous pairs and cyclic limits

Partial geometric consequences in the proper dense-adelic branch of Springer 19.79.

Let H≤SL₂(Q) be the rational image, Γ=H∩SL₂(Z), and assume H remains a prospective proper unipotent-free counterexample with dense finite-adelic closure. The norm-one-torus extraction note proves that every integral hyperbolic g∈Γ has infinitely many Γ-conjugacy classes inside its simultaneous H- and SL₂(Z)-conjugacy class. We sharpen the contrast between individual lengths and simultaneous noncommuting tuples.

## 1. Fixed noncommuting integral pairs have finite multiplicity

**Proposition.** If a,b∈Γ do not commute, then the set of pairs

    { (h⁻¹ a h, h⁻¹ b h) ∈ Γ² : h∈H }

has only finitely many simultaneous Γ-conjugacy classes.

Proof. The pair a,b has no common invariant complex line. Otherwise both would be triangular in the corresponding basis, and their nontrivial commutator would be unipotent. By Burnside's theorem their rational word matrices span M₂(Q): select four word matrices P₁,…,P₄ independent over C, hence a Q-basis of M₂(Q). There is a positive integer D such that D E_ij is an integral linear combination of these word matrices for each matrix unit E_ij.

If h⁻¹ a h and h⁻¹ b h are integral, then h⁻¹P_i h are integral (all words use determinant-one matrices and their integral inverses). Consequently

    D h⁻¹ E_ij h ∈ M₂(Z)   for all i,j.

At each prime p write the Cartan decomposition h=k₁diag(pⁿ,p⁻ⁿ)k₂ with n≥0 and k₁,k₂∈SL₂(Z_p). The displayed containment means D h⁻¹ M₂(Z_p) h ⊂ M₂(Z_p) since the matrix units span. Integral conjugation does not affect that condition; for the diagonal matrix it implies 2n≤v_p(D), by testing the appropriate off-diagonal unit. Thus the set of such h is contained in a compact subset of SL₂(A_f): n=0 at all primes not dividing D and only finitely many Cartan double cosets are possible at the remaining primes.

Since K_f=∏ SL₂(Z_p) is open compact, that compact subset meets finitely many right cosets hK_f. Any two h in H in the same right coset differ on the right by an element of Γ, which simultaneously conjugates the resulting pair. This proves the proposition. ∎

The proposition remains valid for any finite integral tuple generating an absolutely irreducible subgroup. It does not bound the Γ-conjugacy multiplicity of a single element (its matrix span is only two-dimensional).

## 2. Unbounded powers of companions and finite covers approaching a cylinder

Fix integral hyperbolic g∈Γ. Choose h_i∈H such that g_i=h_i⁻¹ g h_i∈Γ are pairwise nonconjugate in Γ and simultaneously integral-conjugate to g, using the norm-one-torus extraction. Set

    C_i=Γ∩h_i Γ h_i⁻¹.

These are finite-index congruence subgroups of Γ in the sense of intersections with rationally conjugate SL₂(Z); the congruence property follows by clearing denominators of h_i. For any b∈Γ not commuting with g, only finitely many i have b∈C_i. Otherwise both h_i⁻¹ g h_i and h_i⁻¹ b h_i would be integral for infinitely many i, contradicting Section 1 because their first components are pairwise nonconjugate.

Equivalently, for every b not commuting with g, the least positive integer n_i(b) for which h_i⁻¹ b^{n_i(b)} h_i∈Γ tends to infinity. Existence follows from finite index; boundedness along an infinite subsequence would give one fixed n for which the pair g,bⁿ is integral there. Here g and bⁿ do not commute whenever g and b do not, provided b has infinite order: in a unipotent-free group such a b is semisimple, and its nonzero powers retain distinct eigenlines. For finite-order b one should instead restrict to a torsion-free finite-index subgroup, or simply state the first (n=1) conclusion.

There is an exact cyclic limit after choosing h_i in the form h_i=t_i ℓ_i with t_i∈T=C_SL₂(Q)(g), ℓ_i∈SL₂(Z), as in the torus extraction bijection. If b∈C_Γ(g), then h_i⁻¹ b h_i=ℓ_i⁻¹ b ℓ_i is integral and belongs to H. Therefore C_Γ(g)⊂C_i for every i. Combining this with the preceding avoidance proves

    C_i → C_Γ(g)

in the Chabauty topology of subgroups of the discrete group Γ (pointwise eventual membership). The centralizer is virtually cyclic, and modulo the possible central sign its action on the hyperbolic plane is cyclic.

In particular the pointed hyperbolic covers C_i\H² converge locally to the annular cover C_Γ(g)\H²: for a fixed ball about a point on the axis of g, only finitely many Γ elements can cause identifications in that ball, and their membership eventually agrees with the centralizer. Each C_i cover also identifies isometrically with the cover (h_i⁻¹ C_i h_i)\H². These common finite covers are compatible with the geodesic represented by g being transported to the geodesic represented by g_i.

## 3. Why angle multiplicity is not the missing contradiction

Greg McShane's *Geodesic intersections and isoxial Fuchsian groups* (Annales de la Faculté des sciences de Toulouse 28 (2019), 471–489), Lemma 2.4 and Corollary 2.5, give the elementary phenomenon that a dense commensurator makes every represented angle occur infinitely many times. The proof only uses dense commensuration and so applies here: conjugate a pair of intersecting axes by commensurating elements and take powers to restore membership in the discrete group. https://www.numdam.org/article/AFST_2019_6_28_3_471_0.pdf

Our proposition explains precisely why this argument cannot ensure infinite multiplicity of a pair with both lengths fixed within its simultaneous H-conjugacy class. Along the infinitely many lifts of a fixed length, companions may require powers whose exponents tend to infinity. The geometry supplies no bound on those translated lengths. A proof of the missing implication would need to exploit Springer-specific constraints to rule out the cyclic pointed-cover degeneration, or otherwise force a finite multiplicity for at least one integral hyperbolic class. Neither is established here.
