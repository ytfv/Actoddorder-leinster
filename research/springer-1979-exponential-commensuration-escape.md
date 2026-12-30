# Exponential complementary escape from residual p-smallness

This improves the previous linear-index bound on commensurator depth in the finite-adelically discrete Springer branch (quotient note 3c7bd91), using many short residual words rather than just powers of two fixed axes. It is a rigorous necessary condition, **not** the unipotent-existence conclusion.

Let H≤SL₂(Q) be NIU (no nonidentity unipotent) with full complementary adelic density outside a nonempty finite minimal support S, and let A=H∩SL₂(Z[1/S]) be infinite, Zariski dense, commensurated and discrete at p∈S. These are the reductions already proved in the finite-adelically discrete branch. Choose r≥1 with A∩K_p(r)={I}; here K_p(r) consists of determinant-one integral matrices congruent to I modulo p^r. Use entry maximum p-norm, and put

A_n={a∈A : ||a||_p≤p^n},   F(n)=|A_n|,   n≥0.

F(n) is finite since A is discrete in the local group.

**Proposition.** For every noncentral g∈H∩K_p(N) and integer n≥0 with N≥r+4n, one has

    [A:A∩g⁻¹Ag] ≥ F(n)/(6(4n+1)).

In particular the commensuration index grows at least exponentially with N, for sufficiently large N, and so does the complementary denominator D_out(g). More quantitatively, for the fixed free pair below, there are constants c>0,C>0 depending only on A,p such that

    D_out(g) ≥ C exp(cN).

### Proof

Write L=A∩g⁻¹Ag and I=[A:L]. Partition A_n into its I possible left L-cosets. If w,w₀ belong to one such coset, set x=ww₀⁻¹∈L. Since inverses in SL₂ have the same entry max norm, ||x||_p=||x⁻¹||_p≤p^(2n). The commutator x g x⁻¹ g⁻¹ belongs to A because x∈L. Moreover g∈K_p(N) implies

    ||x g x⁻¹ g⁻¹−I||_p
      = ||[x(g−I)x⁻¹−(g−I)] g⁻¹||_p
      ≤ p^(4n−N) ≤ p^(−r).

Hence this commutator equals I and x centralizes g.

We bound the number of possible differences x in the same coset. Noncentral g is regular semisimple: trace 2 would be a prohibited unipotent, and a noncentral trace −2 element squares to a prohibited nonidentity unipotent. Thus its centralizer over Q_p is a one-dimensional torus. If nonsplit, the torus is compact and its intersection with the discrete A is finite. If split, write its elements in a local eigenbasis as diag(λ,λ⁻¹). The map λ↦v_p(λ) is an additive homomorphism with compact kernel, whose intersection with A is finite. Any finite subgroup of rational SL₂ has at most 6 elements (conjugate over R into the rotation circle; rational finite-order eigenvalues have degree ≤2). The same bound applies in the nonsplit case and to the kernel in the split case. Since the eigenvalues satisfy |λ|_p,|λ⁻¹|_p≤||x||_p≤p^(2n), the split case has at most 4n+1 possible integer valuations and at most 6 elements in each fiber. Thus the number of differences is ≤6(4n+1), uniformly in g, with no basis-condition estimate necessary. Mapping w to ww₀⁻¹ is injective. Sum over at most I cosets to obtain the inequality.

Choose a fixed free rank-two subgroup of A with free generators a,b, possible by Zariski density and the Tits alternative (or independent local axes ping-pong). Let M=max(log_p||a||_p,log_p||b||_p)>0. Every positive word of length floor(n/M) belongs to A_n and the words are pairwise distinct. Consequently F(n)≥2^floor(n/M). Taking n=floor((N−r)/4) gives

    log₂ I(g) ≥ floor(n/M) − log₂(6(4n+1))
              ≥ N/(4M) − O(log(N+2)).

For complementary denominator D=D_out(g), the exact adelic index formula in quotient note 3c7bd91 is

    I(g)=D² ∏_{q|D}(1+1/q) ≤ D²(1+log D).

Combining yields log D≥cN for sufficiently large N, reducing c if necessary to absorb the lower-order terms. For instance the elementary weaker I≤D³ (since each 1+1/q≤q) suffices. This is exponential in depth, replacing the prior square-root-in-depth lower bound. Equivalently a p-adic congruence error p^(−N) forces polynomially large complementary denominators in p^N.

### Consequences

1. Uniform local separation: noncentral h₁⁻¹ h₂∈K_p(N) with D_out(h₁),D_out(h₂)≤T has D_out(h₁⁻¹h₂)≤T² by norm submultiplicativity. Thus N≤O_A(log(2+T)); distinct projective elements of bounded complementary denominator cannot be arbitrarily p-close, with an explicit inverse-power separation in T on local compact sets.
2. The orbital counting version retains potentially stronger information than the free-pair bound. For N≥r+4n, I(g)≥F(n)/(24n+6). Any established lower bound on actual residual orbit growth immediately improves the lower bound on the allowed complementary cost.
3. Unlike a mere one-place discreteness estimate for the entire H, this uses precisely the discrete **commensurated** A and the dense complementary action. It holds even when H is p-dense and the index necessarily unbounded.

### Remaining gap

No inequality in the other direction is proved: full Springer uniqueness has not supplied p-small approximants with complementary cost below this exponential threshold. In particular bounded normal generation by deep B and its exact cancellation identities impose no such bound on the conjugator costs at the inside-S places. Hence this refinement does not force a nonidentity unipotent, nor contradict the fixed p-discrete free countermodels in the quotient branch.
