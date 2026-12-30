# Rational root depth as a torsion-independent exact witness
30 December 2026, 10:09 GMT. Partial result; no proof of the full Springer assertion.

Let S=SL₂(Q). A new exact alternative to the trace-two test is to find an infinite-order h∈H with roots of infinitely many distinct orders in H, even without any compatibility between the roots. This cannot be achieved by semisimple rational matrices.

## 1. A bound for roots of every infinite-order semisimple rational matrix

**Proposition.** If h∈S has infinite order and tr(h)≠±2, there exists a finite positive integer D_h such that x^n=h, x∈S, n≥1 implies n divides D_h.

Proof: every such x commutes with h. Since h has a separable quadratic characteristic polynomial, its rational commutant is E=Q[h], either Q×Q or a quadratic field K. The determinant-one units of E are its norm-one torus T(Q). Thus roots can be tested inside a single abelian group.

If h is split, write its eigenvalue λ∈Q×. Infinite order implies at least one valuation v_p(λ)≠0. Every root x has eigenvalue μ∈Q× with μ^n=λ and n divides v_p(λ). One can take D_h=gcd of the nonzero absolute valuations.

If E=K and λ is not an algebraic unit, some finite prime ideal P has nonzero normalized integer valuation v_P(λ); hence n divides |v_P(λ)|. Again take the gcd of all nonzero finite valuations if desired.

Otherwise λ is an algebraic unit. If μ^n=λ in K×, then μ is a unit: n v_P(μ)=0 for every finite prime ideal P. The unit group of an imaginary quadratic field is finite (Dirichlet's unit theorem), impossible because λ has infinite order. For real quadratic K the unit group is {±1}×〈ε〉 with fundamental unit ε (or one may use the full Dirichlet decomposition). Write λ=± ε^m, m≠0. A root μ=±ε^k requires nk=m. Take D_h=|m|. We have not assumed that every such exponent gives a root; divisibility is a necessary bound. QED.

An elementary variant for every nonintegral trace t=tr h: if v_p(t)<0 and x^n=h, the trace recurrence P_0=2, P_1=s, P_{k+1}=sP_k−P_{k−1} (s=tr x) forces v_p(s)<0 and v_p(t)=n v_p(s). In particular n divides −v_p(t), giving a directly computable D_h without algebraic number theory. When v_p(s)<0, the recurrence's leading term always has strictly smaller valuation than the other term.

## 2. Every nontrivial divisible subgroup supplies the unipotent

**Corollary.** A nontrivial subgroup D≤S in which every element has roots of every positive integer order (no compatibility or commutativity required) contains a nonidentity unipotent.

Proof: If D has an infinite-order element h, its unbounded root orders exclude tr h≠±2 by the proposition. If tr h=2, h itself is a nonidentity unipotent. If tr h=−2, h² is one because h has infinite order. If all elements of D are torsion, each rational 2×2 determinant-one torsion matrix has order in {1,2,3,4,6}: its eigenvalues are roots of unity of degree at most two, and its characteristic-zero minimal polynomial is squarefree. Then every x∈D satisfies x^12=I. Surjectivity of the twelfth-power map on D gives D={I}, contradiction. This does not invoke a structure theorem for infinite torsion groups.

More generally suppose there is a nonidentity h₀∈H and a sequence h_{j+1}^{m_j}=h_j with integers m_j≥2. If h₀ has infinite order, it has roots h_j of powers m₀⋯m_{j−1} tending to infinity, so a unipotent occurs. If h₀ is torsion, all h_j are torsion (their powers have finite order). Such a chain alone need not force any unipotent, e.g. powers coprime to an element's finite order, so the infinite-order qualification cannot be dropped. But if m_j is divisible by 12 infinitely often, a nonidentity torsion h₀ is impossible. Consequently a chain with exponents all 12 (or all 36) and h₀≠I suffices.

For the Springer candidate, any nontrivial genuine divisible subgroup, or any infinite-order element with unbounded exact rational root orders in H, gives the required U and hence the previously verified arithmeticity conclusion. This criterion uses exact equations, not local approximations. It does not follow merely from no finite quotients: absence of finite quotients directly excludes proper finite-index subgroups, not failure of surjectivity of a power map. No construction of such roots in H has been established.

## 3. Root chains are not guaranteed even by local density

In a local factor SL₂(Q_p), a noncentral h whose eigenvalues lie in a sufficiently small compact neighborhood of 1 admits all prime-to-p roots in its local torus by Hensel's lemma (the derivative n is a unit). This contrasts with the global divisibility bound above. Thus allowing the root order and p to vary gives local rootability without any rational global solution and gives no new conclusion from local density.

The remaining task is still to force the exact witness in H; the new bound only specifies a different way an exact witness could be obtained or a candidate construction audited.
