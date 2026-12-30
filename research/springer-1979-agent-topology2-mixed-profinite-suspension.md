# Mixed discrete quotient geometry and the full residual profinite kernel

This note isolates the additional inside-p discreteness information in the minimal-support NIU branch. It yields a large new simultaneous congruence-kernel obstruction, and explains why local properness and compact fibers alone do not force any outside class direction to collapse. It does not close the main Springer gap.

## 1. Exact suspension geometry of the mixed quotient

Keep the notation from the prior notes: G_p=PSL₂(Q_p) for an inside-S prime at which the residual A is discrete, G_A the complementary Schlichting completion, K_A its compact open base stabilizer, and for finite-index B≤A, let π:G_B→G_A have compact kernel N, with compact open base-block stabilizer \bar A and base-point stabilizer \bar B. Work projectively; the faithful rational group H embeds diagonally into G_p×G_A and G_p×G_B.

The diagonal H is discrete in either product: take a p-neighborhood U of 1 such that U∩A={1}, and observe that the preimage of the complementary compact open is exactly A. Thus U×\bar A intersects diagonal H only at 1. (A discrete subgroup of a Hausdorff topological group is closed.) This uses exactly the residual p-discreteness.

There is a canonical homeomorphism

    H \ (G_p × G_B)  ≅  A \ (G_p × \bar A).

Every complementary coordinate lies in h\bar A for some h∈H by density and openness of \bar A, so diagonal translation by h⁻¹ gives a representative in G_p×\bar A. Two such representatives are equivalent precisely by an element of A, because their complementary coordinates differ by an element of \bar A. This yields the bijection and homeomorphism: the quotient map is open, and the inclusion of the open G_p×\bar A component meets every orbit. Similarly

    H \ (G_p × G_B)  ≅  B \ (G_p × \bar B),

using the smaller open stabilizer. The same construction for G_A gives A\(G_p×K_A).

The map A\(G_p×\bar A)→A\G_p is a locally trivial bundle with compact fiber \bar A. Indeed A acts discretely and freely by left translations on G_p; each sufficiently small open neighborhood with disjoint A-translates gives a local chart U×\bar A. Right multiplication by N acts freely on the compact fiber, and the quotient by it is exactly A\(G_p×K_A). Thus adding the large compact kernel changes the compact fiber but does not change local properness in the p-direction; Haar covolume is finite exactly when A has finite Haar covolume in G_p (the fiber measure can be normalized). In the residual NIU branch A is infinite-covolume by the earlier tree-transience result.

The quotient by the right compact open in the complementary factor is A\G_p, or B\G_p in the smaller-base version; after the right p-vertex compact open it is the usual inside-p quotient graph. Noncompact complementary motions give genuine Hecke correspondences between finite covers of this graph, not honest single-valued self-maps of it. Any further argument must use those global correspondences; local properness of the compact bundle places no constraint on the size of the fiber kernel.

## 2. The simultaneous Schlichting completion has the full profinite A as a compact open

The preceding individual G_B completions are metrizable since each is a permutation closure on a countable coset set. But the residual infinite-rank structure forces a much larger simultaneous completion.

Let G_* be the closure of diagonal H acting on all sets H/B for all finite-index subgroups B≤A (include B=A), in the product of their permutation groups with pointwise convergence. The closure \bar A_* is compact: A has finite orbits on each H/B by commensuration, so its permutation closure embeds in a product of finite permutation groups. It is also open and closed: the base-coset stabilizer in the H/A coordinate is open and its intersection with H is A; density makes that open subgroup precisely \bar A_*.

The topology induced on A is exactly its full profinite topology. Every basic stabilizer restriction is a finite intersection of finite-index subgroups A∩hBh⁻¹, while every finite-index subgroup B≤A itself is obtained by requiring the base-coset stabilizer in the H/B coordinate. Since rational A with finitely many allowed denominators is residually finite (reduce a nonidentity matrix at a prime outside its denominators and outside scalar coincidence), the compact closure is faithfully

    \bar A_* ≅ \widehat A.

The projection G_*→G_A is continuous and onto by the same open-compact-stabilizer argument as for individual finite-index completions: its image contains the base compact open (image of a compact open is closed and contains dense A there), and dense H covers every coset of that compact open. Its kernel N_* is compact within \bar A_*, and on that compact open it is exactly the congruence kernel of the projective residual A,

    N_* = ker(\widehat A → K_A).

Here K_A is the complementary congruence closure modulo the ambient scalar action kernel. No claim that this group is metrizable is implicit in calling it compact.

Mixed discreteness persists unchanged: H is discrete in G_p×G_* by U×\bar A_*, and

    H\(G_p×G_*) ≅ A\(G_p×\widehat A),

the same compact-fiber suspension with full profinite fiber.

## 3. The congruence kernel has a quotient F^{continuum}, unlike the finitely generated modular case

By the inside-p graph-of-groups argument of 434549d, A is infinitely generated and decomposes projectively as a free product of infinitely many independent C₂/C₃/virtually cyclic factors or a free group of infinite rank (possibly both). For the fixed finite simple F=A₇ this gives continuum distinct surjections A→F: first assign finitely many factors or free generators to produce a surjection; then independently assign two possibilities to infinitely many remaining factors of a common suitable type (trivial and a chosen element of order two, three, or arbitrary via Z). Distinct surjections with the same kernel differ by one of the finitely many automorphisms of F, so there are continuum distinct kernels. This is specific to infinite rank; the finitely generated modular group has only finitely many maps to a fixed finite F.

Choose one map φ_i per distinct kernel, indexed by a set I of cardinality continuum. For any finite subcollection the simultaneous map A→F^m is onto: it is subdirect, every pair projection is onto because the two kernels differ (Goursat for nonabelian simple factors), and the standard induction on the number of factors used in 434549d gives full finite product. Every map extends continuously to \widehat A, so compactness and finite-coordinate surjectivity give

    Ψ: \widehat A → F^I

onto.

The restriction Ψ(N_*) is a closed normal subgroup of F^I. Every single coordinate of it is onto F: otherwise simplicity makes that coordinate trivial on N_*, so φ_i would factor through K_A, impossible because F is not a composition factor of any finite congruence quotient. A closed normal subgroup M of F^I surjective to every coordinate is the whole product. For each i, choose m∈M with nontrivial i-coordinate and choose an element supported at i whose commutator with m is nontrivial there (F centerless); that commutator belongs to M and is supported only at i. Simplicity and normality show the entire i-th factor lies in M. Finitely supported elements are dense, so closedness gives M=F^I. Thus

    **N_* surjects continuously onto A₇^I with |I|=2^{ℵ₀}.**

In particular the full residual congruence kernel is nonmetrizable, not just non-topologically-finitely-generated. Neither the compact-open completion nor its kernel can have countable neighborhood basis: the product of finite nontrivial groups over uncountably many coordinates has no countable neighborhood basis (a countable collection of product neighborhoods involves only countably many constrained coordinates). This is a substantially stronger necessary condition genuinely deriving from the inside-p infinite-rank structure, not from any single noncongruence modular quotient.

## 4. Why this large size is compatible with local properness and countability

A countable dense subgroup does not force a compact completion to be metrizable. In fact F^{2^{ℵ₀}} is separable. To see this concretely, identify its coordinate set with binary infinite sequences. For each n and each function from the finite set of length-n binary strings to F, give every coordinate the value of that function on its n-prefix. The resulting set of product elements is countable across all n. For any finite set of distinct coordinates their prefixes separate at sufficiently large n, so an arbitrary prescribed finite coordinate pattern is realized. This countable set is dense. Thus the uncountable simple-coordinate quotient is still compatible with a countable dense H.

There is also an explicit rational local model for the suspension geometry, independent of the global H problem. Choose two rational p-Schottky matrices inside SL₂(Z[1/p]) (density at p follows from elementary root groups with coefficients in Z[1/p]); their free group acts discretely on T_p with every nonidentity word hyperbolic, hence no projective unipotents. The kernel of a surjection of this rank-two free group onto Z is an infinite-rank free subgroup A_ex, still rational, p-discrete, NIU. Its faithful diagonal embedding into G_p×\widehat{A_ex} is closed discrete with dense compact projection, and the quotient is exactly the compact-fiber suspension A_ex\(G_p×\widehat{A_ex}). Its full profinite fiber is nonmetrizable by the preceding continuum-quotient argument. Thus neither the proper action of a rational inside-p discrete group nor the local triviality of the mixed quotient bundle forces metrizable fibers or finite congruence kernels.

This model does not have the full ambient H with dense p-projection, no finite quotients, or full Springer uniqueness; it addresses only local properness, as intended. The full rational compact-kernel model of bb3415f addresses the separate abstract/faithful-projection limitation with S empty.

## Status and precise remaining bridge

The NIU minimal-support candidate must simultaneously have:
- an inside-p discrete, infinite-rank residual A;
- a mixed discrete, complementary-dense H;
- a full profinite Schlichting compact-open fiber with congruence kernel surjecting onto A₇^{continuum};
- individual finite-simple-quotient completions whose class directions collapse exactly when the quotient extends to the corresponding enlarged-denominator subgroup (bb3415f).

Any theorem forcing countable metrizability of the simultaneous compact kernel, or finite generation/CSP of the residual A from the *global* mixed Hecke correspondences, would contradict this. But neither local properness, compact-fiber suspension geometry, countability of H, nor finite scalar representation uniqueness by itself provides that theorem. No collapse of an outside direction has yet been forced.


## 5. NIU-specific trace costs for deep-congruence normal generation

This is a separate arithmetic strengthening of growth2's width≤5 result. Return to the original SL₂ lifts. For an integer M supported on complementary primes let B(M)=A∩{b≡I modulo M outside S}. Under NIU, every b∈B(M) with b≠I has tr(b)−2≠0. Moreover

    tr(b)−2 = −det(b−I),

because det(b)=1. Hence at q|M, with n=v_q(M), one has v_q(tr(b)−2)≥2n, a quadratic trace-congruence improvement over the entrywise bound.

Write ℓ∞ for the real hyperbolic stable translation length (zero for elliptic/parabolic), and ℓ_p for the Bruhat–Tits tree translation length in edges. For real SL₂, |tr(b)−2|≤4 exp(ℓ∞(b)/2), since hyperbolic trace magnitude is 2cosh(ℓ∞/2) and other traces lie in [−2,2]. For p-adic SL₂, |tr(b)−2|_p≤max(1,|tr b|_p)=p^{ℓ_p(b)/2}, by the local eigenvalue/Cartan translation-length formula. The product formula on the nonzero rational tr(b)−2, integral outside S and divisible there by M², therefore gives

    M² ≤ |tr(b)−2|∞ ∏_{p∈S}|tr(b)−2|_p
       ≤ 4 exp((ℓ∞(b)+Σ_{p∈S}(log p)ℓ_p(b))/2).

Thus every nonidentity deep-congruence element has the conjugacy-invariant mixed lower cost

    **ℓ∞(b)+Σ_{p∈S}(log p)ℓ_p(b) ≥ 4 log M − 2 log 4.**

In particular the uniform ordinary normal width in §3 of growth2's note means any fixed h is a product of at most five conjugates whose nonidentity factors all have this growing mixed stable length. This is stronger than a bound on displacement or on conjugator denominators, because conjugation does not change translation lengths. But stable translation length is not subadditive and axes can cancel; this alone is not an exclusion.

We can also sharpen the complementary *conjugator* denominator lower bound. Fix h≠I and take M supported outside S and outside the finite denominator support of h, as before. Suppose

    h = ∏_{j=1}^r g_j b_j g_j⁻¹,  b_j∈B(M), r≤5.

Fix q|M, put n=v_q(M), k_j=log_q||g_j||_q≥0, and e=v_q(tr(h)−2)≥0. This e is finite by NIU. Write X_j=g_j(b_j−I)g_j⁻¹. Then each entry of X_j has valuation≥n−2k_j, while tr X_j=tr(b_j)−2 has valuation≥2n regardless of conjugator. Expanding the trace gives the finite sum

    tr(h)−2 = Σ_{∅≠I⊆{1,…,r}} tr(∏_{i∈I}^{increasing} X_i).

If n>e/2, no one-factor term has valuation ≤e, so at least one term involving ≥2 factors must have valuation ≤e by the ultrametric inequality. For such a term,

    e ≥ |I|n−2Σ_{i∈I} k_i,

whence Σ_j k_j≥n−e/2. The same inequality is trivial if n≤e/2. Summing over the primes in M produces

    **∏_{j=1}^r D_out(g_j) ≥ M / sqrt(C_h),**

where C_h is the fixed finite product ∏_{q∉S,h integral at q} q^{v_q(tr h−2)}. In particular some one of the ≤5 conjugators has complementary denominator at least (M/sqrt(C_h))^(1/5). This improves the previous entry-based product lower bound of order sqrt(M) to order M. The known constructive upper bounds of order sqrt(M) per conjugator remain compatible with it. No upper inside-p translation-length control or prohibition on cancellations follows.
