# Deep residual congruence subgroups have a growing conjugacy-invariant systole

2026-12-30. This partial theorem addresses the precise missing cancellation issue in the independently derived width-five normal generation argument (quotient branch ad74be697b12f17b146623609df5f0cd8ccf8861). It does not prove unipotent existence.

Assume an NIU rational subgroup H, the minimal residual finite support S in the finite-adelically discrete branch, A = H ∩ SL₂(Z[1/S]), and complementary adelic density. Let M be a positive integer supported outside S. Write B(M) for the subgroup of A congruent to I at depth n_q = v_q(M) at every q dividing M. Every h in H is a product of at most five conjugates of elements of B(M), by the previous bounded normal generation theorem.

For b in B(M) other than I, let Δ = tr(b)−2. Since H is NIU, Δ≠0. The determinant-one identity Δ=−det(b−I) implies v_q(Δ)≥2n_q for every q|M. At q outside S and not dividing M, Δ is integral as well. By the rational product formula,

    |Δ|∞ · ∏_{p∈S}|Δ|_p = ∏_{q∉S}|Δ|_q⁻¹ ≥ M².

Write ℓ∞(b) for its translation length on H² (zero for elliptic and parabolic elements) and ℓ_p(b) for the Bruhat–Tits tree translation length in edge units. The trace formulas give

    |Δ|∞ ≤ 4 exp(ℓ∞(b)/2),
    |Δ|_p ≤ max(1,|tr(b)|_p) = p^(ℓ_p(b)/2).

For the first inequality, when |tr b|≤2 use |Δ|≤4; otherwise |tr b|=2cosh(ℓ∞/2). For the second, ultrametricity and |2|_p≤1 apply, together with the usual tree length formula for SL₂(Q_p). Thus every nonidentity element of B(M) satisfies

    Λ(b) := ℓ∞(b) + ∑_{p∈S} ℓ_p(b) log p ≥ 4 log M − 2 log 4.

This is a joint systole bound in **conjugacy-invariant** lengths; unlike matrix height it cannot be circumvented by arbitrary choices of conjugators.

In particular, fix a nonidentity h in H, let X be the metric product of H² and the finitely many trees T_p, endowed with the weighted sum metric using weights 1 and log p, respectively, and fix x in X. For any width-five decomposition h=c₁⋯c_r, with c_i=g_i b_i g_i⁻¹ and all b_i∈B(M) nonidentity (omit factors equal to I), the polygonal path through successive partial products applied to x has length at least r(4 log M−2 log 4), since each step is the displacement of c_i and bounded below by Λ(c_i)=Λ(b_i). The direct distance is d_X(x,hx), independent of M. Consequently the excess path length is at least r(4 log M−2 log4)−d_X(x,hx). Also r≥2 for all sufficiently large M, since r=1 would give Λ(h)≥4 log M−2 log4, impossible.

The remaining issue is not obtaining large lengths of the normal generators: this theorem obtains them uniformly and conjugacy-invariantly. The missing geometric claim would be a prohibition on unbounded weighted cancellation in such bounded products of conjugates, under the full Springer hypotheses. Long-factor cancellation in ordinary tree or hyperbolic geometry is possible; no such prohibition has been derived. This is a quantitative necessary condition rather than a solution.