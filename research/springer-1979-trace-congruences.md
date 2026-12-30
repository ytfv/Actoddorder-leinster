# Exact integral-trace congruences in every fractional lattice coset

Partial arithmetic progress for Springer 19.79. This does not prove existence of an integral hyperbolic when the integral intersection is finite, nor a unipotent.

Let S=SL₂(Q), L=SL₂(Z), H≤S finite-adelically dense. Let Γ=H∩L, which is dense in K_f=∏_p SL₂(Z_p).

**Proposition.** For every h∈H, every t∈Z, and every positive integer M, the coset hΓ contains infinitely many elements of integral trace congruent to t modulo M, with trace unbounded in absolute value.

Proof. At each prime p dividing M or occurring in the denominators of h, choose a Cartan decomposition

    h=k₁ diag(p^(−n),p^n) k₂,     k₁,k₂∈SL₂(Z_p), n≥0.

Define

    γ_p = k₂⁻¹ [[p^n t,1],[-1,0]] k₁⁻¹ ∈ SL₂(Z_p).

Then by cyclic invariance of trace, tr(hγ_p)=t exactly. The condition

    tr(hγ)−t∈M Z_p

is open in γ and satisfied by this γ_p. Hence density of Γ in K_f supplies a single γ∈Γ satisfying it simultaneously at these finitely many primes. At every other prime h and γ are integral and M is a unit there. Thus tr(hγ)−t∈ MZ globally.

Moreover choose a principal congruence subgroup Γ(N)=Γ∩ker(SL₂(Z)→SL₂(Z/NZ)) so that the entire right coset γΓ(N) satisfies these same finite local conditions.

The group Γ(N) is Zariski dense: Γ is congruence-dense and therefore Zariski dense, and passage to finite index preserves this in the connected group SL₂. For completeness the density of Γ in K_f implies its projection dense in SL₂(Z_p), an open p-adic subgroup; a rational polynomial vanishing there must vanish on SL₂, proving rational and then complex Zariski density. Γ(N) contains an integral hyperbolic g₀. Indeed a subgroup of SL₂(Z) with no hyperbolic elements is elementary (if two nonidentity parabolics have distinct fixed points, suitable products of powers are hyperbolic; if a non-elementary discrete group contains an infinite-order nonparabolic, it is hyperbolic). Alternatively use classification of discrete subgroups of SL₂(R). Such an elementary group cannot be Zariski dense.

Write A=hγ. If tr(A)≠0, then for any hyperbolic g∈Γ(N), diagonalizing it over R gives

    tr(A g^r) = c₁ λ^r + c₂ λ^(−r),    |λ|>1,

with c₁+c₂=tr(A)≠0. Hence it is unbounded as r tends to one of ±∞.

If tr(A)=0, take a conjugate g of g₀ by Γ(N) with tr(Ag)≠0. Such g exists: the adjoint orbit of the nonzero traceless part of g₀ under Zariski-dense Γ(N) spans sl₂, since the adjoint representation of SL₂ is irreducible. The trace pairing on sl₂ is nondegenerate, so the nonzero traceless matrix A cannot annihilate that orbit. Now the same exponential formula has at least one nonzero coefficient and yields unbounded traces.

Every A g^r still lies in hγΓ(N), so all these traces satisfy the required integral congruence. ∎

## Limitation

This result does give individual integral hyperbolic elements in every fractional lattice coset, and arbitrary finite trace congruences even when the original coset representative is nonintegral. It cannot be used to claim that any specified integer t is actually attained: the integer multiple of M in the trace is unbounded and may be nonzero for every M.

A sufficient further estimate in the unipotent-free branch would be: infinitely many distinct q∈Q∩[0,1) admit h_q∈H∩U(q)L with uniformly bounded real matrix norm. Then writing h_q=U(q)ℓ_q, ℓ_q∈L, the ℓ_q belong to a finite set of bounded integral matrices; two coincide and h_q h_r⁻¹=U(q−r) is a nonidentity unipotent. Finite-adelic density guarantees the representatives but does not control their real norms.

There is also a useful exact local condition without the integral-intersection hypothesis. If a has Cartan form k₁ diag(p^(−n),p^n) k₂ and b∈SL₂(Z_p), then

    tr(ab)∈Z_p ⇔ (k₂ b k₁)₁₁ ∈ p^n Z_p.

Thus when two rational elements have disjoint denominator prime supports, finding a product of integral trace amounts to matching one projective-line congruence at each bad prime. Its precision is n, half the corresponding tree distance 2n. This is weaker than trying to make the commutator integral, but simultaneously meeting those congruences with controlled denominators at the opposite primes remains unproved.
