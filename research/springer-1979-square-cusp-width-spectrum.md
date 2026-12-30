# Square cusp-width spectrum in the cyclic-root alternative

30 December 2026. This is an exact necessary condition on a proper rational-image candidate containing one nonidentity unipotent, not a proof of its impossibility.

Let H≤SL₂(Q) satisfy the previously established local density and no-finite-quotient conditions. Assume H is proper and contains a nonidentity unipotent. By the noncyclic-root criterion normalize by rational conjugation so H∩U(Q)=U(Z), where U(t)=[[1,t],[0,1]]. Put Γ=H∩SL₂(Z). The integral section is infinite, so the finite-adelic density lemma gives density of H in SL₂(A_f), and density of Γ in the compact subgroup ∏ SL₂(Z_p) (the latter is open).

For a primitive integral column v=(a,c)^T, define N_v=v(-c,a), a rank-one square-zero integer matrix. Its entries have gcd 1, because gcd(a,c)=1. The rational unipotent root at the cusp [v] consists of I+t N_v, t∈Q. For any g∈H with g∞=[v], write g e₁=λv, λ=m/n in lowest nonzero rational terms. Since gU(t)g⁻¹=I+t λ²N_v, exact conjugation of H∩U(Q) gives

    H∩{I+t N_v : t∈Q} = {I+k (m/n)² N_v : k∈Z}.

Integrality of I+tN_v is equivalent to t∈Z by gcd of entries. Thus the positive unipotent width in Γ at [v] is exactly m². This refers to the positive trace-two generator, not the shortest possible projective width in presence of negative lifts; it is invariant under Γ-conjugation because integral unimodular matrices carry primitive columns to primitive columns. Consequently all widths on the H-cusp orbit are squares.

**Claim. Every square occurs in this orbit.**

Fix D≥1. By finite-adelic density choose g∈H with exact common denominator D: impose local Cartan double coset of diag(p^{v_p(D)},p^{-v_p(D)}) at each divisor p, and integrality elsewhere. This is a nonempty open set in the restricted product. Then M=Dg is an integral primitive matrix with determinant D²; primitive means entries have gcd 1 by minimality of D (if all entries shared a prime, that prime divides D since it divides determinant, contradicting minimality). Smith normal form gives integral unimodular matrices P,Q with PMQ=diag(1,D²), up to sign. Hence a primitive column w=Qe₂ satisfies Mw≡0 mod D². Choose an integer determinant-one matrix with first column w (Bezout) and use compact congruence density of Γ to choose h∈Γ congruent to it modulo D². Then Mhe₁ is divisible by D². Its component gcd divides determinant D²: adj(M)Mhe₁=D²he₁ and he₁ is primitive. Therefore Mhe₁=D²v for primitive integer v up to sign, and ghe₁=Dv. The formula above gives Γ-cusp width exactly D².

Similarly take w=Qe₁, whose image under M is primitive modulo each prime dividing D, and choose h∈Γ matching that column modulo D². The gcd of Mhe₁ is 1 (it divides D² and avoids all its prime factors), so ghe₁=v/D gives width 1 and H root parameter 1/D² at this *varying* cusp.

Distinct square widths give Γ-inequivalent cusps, since the width is invariant under Γ. Thus Γ is congruence-dense but has infinitely many cusp classes, including exact every positive square among the positive trace-two widths, all in one H-orbit. This excludes any uniform upper bound on Γ cusp widths in this branch. It is important that widths 1/D² arise in root groups at different cusps; that is NOT a noncyclic root subgroup at a fixed cusp. Nothing here proves that this infinite cusp-width pattern is impossible.

The precise remaining challenge is to force a collision of two such rational scalings at the same cusp in the H-orbit (which would contradict cyclicity), or find an independent inconsistency between the square-width spectrum and representation uniqueness. No Wang theorem is used.

## Strengthening: every rational scale, infinitely many cusps of each square width

For any coprime positive integers m,n choose D=mn and M=Dg as above. In Smith coordinates choose primitive w=Q(m²,1)^T. Then PMw=(m²,D²)^T, whose component gcd is m². Matching this column modulo D² with h∈Γ leaves gcd(Mhe₁) exactly m², since it divides D² and its gcd with D² is fixed by these congruences. Thus ghe₁=(m/n)v for a primitive integer vector. All positive rational scales m/n occur.

Furthermore the absolute scale |λ| of an H-orbit cusp is independent of the representative g∈H. If g₁∞=g₂∞, then g₂⁻¹g₁ is in the upper triangular cusp stabilizer, whose diagonal entries are ±1 by cyclicity. Hence g₁e₁=±g₂e₁, and the primitive scaling agrees in absolute value. This scale is also invariant under Γ-equivalence, because integral unimodular multiplication preserves primitivity. Fix m and vary n coprime to m. This yields infinitely many Γ-inequivalent cusps of the SAME width m². Consequently the proper cyclic alternative has infinitely many distinct cusps of every square width. No contradiction with an infinitely generated Γ follows merely from this fact.
