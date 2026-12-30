# Ergodic residual marginal, compact orbit classification, and boundary factorization

This note continues the joint conformal measure construction, especially the conditional rigidity discussion. It gives a new criterion based on **ergodicity of the inside-p marginal under residual A** and a precise compact-orbit classification, rather than assuming finite tensor rank, regular conditional densities, or finite-coordinate dependence. It also describes the limits of conservative/dissipative arguments.

Write μ on B_p×B_A for a joint critical multiconformal probability, with exponents s_i∈[t_i/2,t_i], t_i=log q_i. Let m=μ_p, and disintegrate in the opposite direction from the previous note:

    μ(dx,dy)=m(dx) β_x(dy).

The multiconformal law gives the equivariance of conditional measures

    β_{h_p x} = R_A(h_A) β_x  for m-a.e. x,

where R_A is the normalized weighted action on complementary probabilities: multiply h_*β by the inverse complementary Busemann kernel and normalize. This follows by comparing the two conditional measures of h_*μ exactly as in 2bb34fe. For a∈A its complementary component lies in K_A, all complementary kernel factors are one, so this is the **ordinary** equivariance

    β_{a_p x} = (a_A)_* β_x.

This elementary identity is the basis of the new criteria.

## 1. Total ergodicity or proximal stationarity suffices for factorization

If every congruence-open finite-index subgroup B(M)≤A acts ergodically on (B_p,m), then β_x is constant a.e. In fact for each clopen cylinder C in the complementary boundary, its indicator is invariant under a sufficiently small open subgroup of K_A. The scalar function x↦β_x(C) is therefore invariant under the corresponding deep B(M), and must be constant. There is a countable determining family of cylinders, so β_x is a constant measure β. The dense A→K_A action makes β K_A-invariant, hence the visual product. Now μ factors, and the full-factor density argument of the previous joint-measure note forces μ itself to be visual product and all local radii one.

Thus if any radius is <1, there exists an actual **congruence-open** finite-index B(M), not merely an arbitrary finite-index subgroup, whose nonsingular action on m is nonergodic. This sharpens the virtual critical cone splitting criterion.

The same factorization holds if m is stationary for any semigroup-generating probability on A. Indeed A is non-elementary on the inside tree; Maher–Tiozzo (arXiv:1410.4173) gives the unique stationary hitting measure and boundary convergence, with no moment assumption. This boundary is measure-proximal: along almost every A-walk the translates of m tend weakly to a point mass (equivalently it is a stationary μ-boundary). Its measurable factor x↦β_x in Prob(B_A) is therefore also measure-proximal, by the usual boundary-factor property. But A acts on Prob(B_A) through the compact K_A, preserving a compatible metric (take a K_A-invariant metric on the compact boundary and its Wasserstein metric). A probability on an isometric space whose random translates concentrate to a point must itself be a point mass: the distribution of distance of two independent samples is invariant under all translates and must concentrate at zero. Hence β_x is constant and product factorization follows.

So for a branch with any subunit radius, its inside marginal cannot be stationary for any adapted probability on A. One cannot simply invoke the Connell–Muchnik construction to obtain such a law: its radial full-measure hypothesis (primary paper https://arxiv.org/abs/math/0408355) is absent at the critical residual convergence established earlier. This is a sufficient criterion, not an existence proof of a stationary law.

## 2. If the A-action on m is ergodic, the conditional laws form one compact invariant orbit

Assume only nonsingular ergodicity of A acting on (B_p,m). The quotient of Prob(B_A) by its continuous compact K_A-action is compact metrizable. The K_A-orbit of β_x is A-invariant, so by ergodicity it is a single orbit O a.e. The law of β_x is quasi-invariant under dense A⊂K_A; its support is closed, nonempty and K_A-invariant, hence is exactly O. From the full H-equivariance of the conditional law and quasi-invariance of m under H_p, the support O is invariant under every R_A(h_A), and density of the complementary projection plus continuity extends this to the full weighted G_A action.

Thus O is **one compact K_A-orbit invariant under the full weighted complementary action**. For any outside prime q, its q-marginal image O_q is a single compact K_q-orbit in Prob(B_q), invariant under the full weighted local action R_{s_q}(G_q): for a transformation supported at q, taking q-marginals commutes with weighted normalization because the weight depends on that coordinate only. We next classify such local orbits.

## 3. Local classification of compact K-orbits invariant under the weighted action

Let G=PSL₂(Q_q), K its base type-zero vertex stabilizer, t=log q, s∈[t/2,t], and

    R_s(g)η = normalize[K_s(g o,·)^(-1)g_*η],
    K_s(v,ξ)=exp(s b_ξ(v)).

Suppose the K-orbit of a local probability η is invariant under all R_s(G). Then exactly one of the following forms occurs:

1. the Dirac orbit {δ_ξ : ξ∈P¹(Q_q)}, for any s;
2. the singleton visual probability, which requires s=t;
3. for t/2<s<t, a boundary-indexed orbit {η_{s,ξ}}, where η_{s,∞} in the affine coordinate x∈Q_q has density proportional to max(1,|x|_q)^(-2s/t) dx, with no atom at infinity, and η_{s,ξ} is its K-translate. The distinguished point ξ is unique, and the family is G-equivariant for the weighted action.

Here is a proof of the classification. Let L=Stab_{R_s(G)}(η), a closed subgroup. Equality of the G and K orbits gives G=K L and hence G=L K. Thus L acts transitively on the type-zero vertices of T_q. Let

    f(v)=∫ K_s(v,ξ)dη(ξ).

This is positive λ-harmonic for nearest-neighbor tree walk, λ=(q exp(−s)+exp(s))/(q+1)≤1. Projective weighted invariance under L implies f(l v)=χ(l) f(v) for a continuous positive scalar character χ of L (by the Busemann cocycle and the unnormalized scalar action on η).

### Unimodular case

If L is unimodular, normalize its Haar measure so L∩K has volume one. Its action is transitive on the chosen vertex type. Lift the ordinary two-step tree transition probabilities at o to a probability μ_L on L by the density P²(o,l o), constant on right cosets of L∩K. This measure is inversion-symmetric: distance, hence two-step transition probability, is unchanged by inversion, and Haar is inversion-invariant by unimodularity. It follows that

    λ² = ∫ χ(l) dμ_L(l)
        = (1/2)∫(χ(l)+χ(l)^(-1)) dμ_L(l) ≥ 1.

Since λ≤1, equality holds and χ=1 on the support. That support generates L: it contains the compact stabilizer (the walk has positive return probability) and representatives of all two-step neighbors, hence reaches every vertex by connectedness. Therefore χ=1 and f is constant on type-zero vertices. The local eigenvalue formula and s∈[t/2,t] force s=t; extension to the other type is constant too and the unique tree Martin representation makes η visual.

### Nonunimodular case

L is nondiscrete because discrete groups are unimodular. A closed nondiscrete Zariski-dense subgroup of PSL₂(Q_q) is open: its nonzero p-adic Lie algebra (closed subgroup theorem) is preserved by the adjoint action, hence by Zariski density is an ideal of sl₂, and so is the whole algebra. An open unbounded subgroup of PSL₂(Q_q) is the full group. One elementary argument: it contains a principal compact congruence K(n); use unbounded Cartan decompositions g_j=k_j a^{m_j}l_j and pass to a limit of k_j in K, adjusting by K(n). Conjugating K(n) by the diagonal powers gives a full root group in the subgroup. Together with a small opposite root group from K(n), elementary Weyl words give the full opposite root group and generate G. This would make L unimodular, contrary to assumption.

Hence L lies in a proper algebraic subgroup. The finite and torus-normalizer cases cannot act transitively on the tree (compact in the anisotropic case, or preserve an axis in the split case). The remaining possibility lies in a rational Borel, fixing a boundary point, which we take to be infinity. Its transitivity forces an affine dilation of nonzero valuation, and it is not abelian (an abelian group containing such a hyperbolic preserves its axis). A nontrivial commutator lies in the additive upper root U. Conjugating by powers of the dilation and taking the closed additive subgroup generated by those translates gives all U≅Q_q. Multiplying by U removes the translation part of the dilation, so L also contains a non-unit pure dilation.

The scalar character on U is trivial since Q_q is a union of compact additive subgroups. Thus the restriction of η to the finite affine line is exactly s-conformal for translations. In this coordinate visual probability has density proportional to max(1,|x|)^(-2) dx (additive Haar); the translation Busemann kernel K_s(b o,x) is the ratio of max(1,|x|)^(2s/t) to max(1,|x−b|)^(2s/t). Consequently multiplying the affine η by max(1,|x|)^(2s/t) gives a translation-invariant Radon measure on Q_q, hence a scalar multiple of additive Haar. Therefore the affine part is

    c max(1,|x|)^(-2s/t) dx.

At s=t/2 its mass would be infinite unless c=0; at t/2<s≤t it is integrable. The remaining possible mass is the atom at infinity. A non-unit pure dilation x↦a²x has conformal scalar on the affine part |a|^(−2+2s/t), and on the atom at infinity |a|^(−2s/t). If both parts were nonzero these scalars would have to coincide, forcing s=t/2, where the affine part is not finite. Thus there is no mixture. We obtain either Dirac, or the diffuse affine probability above. At s=t this last probability is visual; otherwise its K-translates are indexed by the distinguished point ξ with density relative to visual proportional to

    δ(x,ξ)^(−2(1−s/t)),

where δ is the local chordal metric. Distinct distinguished points give densities with unbounded ratios near them; therefore the indexing is unique. The Borel stabilizes the infinity member under weighted action and G=K·Borel, establishing the claimed equivariance of the family. This completes the classification.

## 4. Nonvisual local conditional orbit gives an ordinary cross-local boundary map

Return to the compact O from §2. If some O_q is nonvisual, its classification in §3 supplies a continuous endpoint pointer F_q:O→B_q (the atom for the Dirac orbit, or the distinguished point for the diffuse family). It is G_q-equivariant for the weighted action and K_A-equivariant with the obvious q-projection.

It is in fact invariant under all other complementary factors. Such a transformation acts trivially on the q-coordinate and multiplies the probability by a positive bounded weight on the remaining compact end product, then normalizes. Therefore its resulting q-marginal is uniformly comparable, above and below, to the original q-marginal. If that marginal is a Dirac mass, its point cannot change. In the distinguished diffuse family, different points give unbounded density ratios as observed above, so comparison also forces the point to stay unchanged. Every complementary element is a product of its q-factor and the remaining factors, proving full weighted equivariance of F_q.

Consequently x↦F_q(β_x) is an **ordinary H-equivariant map from the inside boundary B_p to the outside boundary B_q**.

If m has any nonzero absolutely continuous component relative to visual ν_p, this is impossible by the cross-local kernel argument (now finite pair density suffices). Restrict to its normalized AC component, which is H-quasi-invariant. Choose a sequence h_n with h_{n,p}→1 and h_{n,q} unbounded by joint density in the pair. Lusin on visual source and absolute continuity of the chosen marginal show F_q(β_{h_{n,p}x})→F_q(β_x) in marginal probability. Equivariance gives asymptotic invariance of its barycenter under the unbounded q-Cartan sequence. As in 80c6ce, attractor/repeller collapse forces combined atomic mass at least one, and conjugation by all H plus dense q-projection contradicts it. (A real or nonarchimedean projective Cartan sequence has the same contraction property off its repeller.) Hence the existence of a nonvisual local orbit forces m singular to visual.

## 5. If all local conditional marginals are visual, the compact orbit must itself be product

Suppose instead every O_q is the visual singleton. The classification forces s_q=t_q for each outside q. Fix any β∈O and any q, disintegrating

    β(dx_q,dy_rest)=ν_q(dx_q) τ_x(dy_rest).

For g supported at q, weighted action with s_q=t_q is particularly simple: it cancels the visual Radon–Nikodym derivative in the marginal, giving

    R_{t_q}(g)β(dx,dy)=ν_q(dx) τ_{g⁻¹ x}(dy).

Its normalization is one because the q-marginal is visual.

Choose a visual Lebesgue point ξ of the measurable conditional map τ (use a countable separating family of continuous tests on the compact remaining boundary and differentiation by nested clopen cylinders). Choose g_n∈G_q with g_n⁻¹ o exactly on the ray to ξ at even distance d_n→∞. Then the pushforward (g_n⁻¹)_*ν_q has density K_{t_q}(g_n⁻¹ o,x), bounded by q^{d_n}. Its mass outside the cylinder of depth d_n−L about ξ is O(q^(−L)), uniformly in n (sum the visual prefix weights q^{2k−d_n} times probabilities ≲q^{−k} for k<d_n−L). Inside that cylinder, the integral of any bounded scalar test difference |u(x)−u(ξ)| against this pushforward is at most

    q^{d_n} ∫_{C_{d_n−L}(ξ)} |u(x)−u(ξ)| dν_q
      ≤ C q^L · average_{C_{d_n−L}(ξ)} |u−u(ξ)|,

which tends to zero for fixed L by differentiation. Let L→∞ to control the outside tail. Hence τ_{g_n⁻¹ x}→τ_ξ in ν_q-probability (weak topology on probability measures). It follows, testing products of continuous functions, that

    R_{t_q}(g_n)β → ν_q × τ_ξ.

But O is compact closed and weighted G_A-invariant, so this product measure belongs to O. Coordinatewise K_A action preserves independence of the q-coordinate from the rest; since O is one K_A-orbit, β itself has q independent of all remaining coordinates. Repeat for each q. Every finite-dimensional marginal is then the product of its visual coordinate marginals, by iterating independence. Thus β=ν_A. The orbit O is a singleton, so the conditional β_x is constant ν_A a.e.

Now μ=m×ν_A factors across inside p and complement. The general product-normalized covariance and dense p-projection imply m=ν_p and s_p=t_p (as in 2806961); all local radii equal one.

Combining §§2–5 gives the new criterion:

**Theorem.** If the inside critical conformal marginal m is A-ergodic, then either μ is full visual product with every local spectral radius one, or m is singular to inside visual probability and there exists an ordinary H-equivariant map from the inside-p boundary to some outside-q boundary. In particular **A-ergodicity plus mere absolute continuity of m** (not of joint μ, and without continuous conditional densities or finite tensor rank) forces full visual factorization.

The new theorem uses actual dense local projections and finite pair density, not joint density of the entire mixed locally compact product. It does not assert A-ergodicity of m: joint H-ergodicity of μ does not imply this for the commensurated infinite-index residual A. Nor does it assert that m has an AC component. The residual critical convergence theorem does not currently provide either.

## 6. Positive-definite kernel and joint Hopf dichotomy: precise limitation

For any joint conformal μ, its canonical nonsingular Koopman representation on L²(μ) is

    U(h)f(ξ)=W_s(h,ξ)^(1/2) f(h⁻¹ξ),

with normalized positive-definite coefficient φ(h)=∫ W_s(h,ξ)^(1/2)dμ. This representation has no nonzero finite-dimensional subrepresentation under full Springer uniqueness: any finite-dimensional unitary subrepresentation would be trivial, while an invariant L² function f would give a finite nonzero H-invariant measure |f|² μ. Its local marginals would be invariant under dense local projections, impossible for a full projective-line action. Thus the coefficient Gram kernel φ(h⁻¹k) has infinite rank (its cyclic space contains the nonzero vector 1), uniformly bounded but not a finite-rank representation. This is an exact obstruction to trying to get a new finite-dimensional rep merely by taking square roots of the positive conformal covariance.

The compact convex space of joint conformal probabilities has extreme points; an extreme measure is H-ergodic since restrictions to a nontrivial invariant measurable set give distinct normalized conformal probabilities. For an ergodic quasi-invariant action of a countable group, the conservative/dissipative Hopf decomposition is all one part; in the dissipative case an ergodic standard probability is supported on one countable orbit (a measurable fundamental domain, whose invariant quotient must be one atom). This gives atomic joint measures, not product factorization. In the conservative case the above finite-dimensional-unitary obstruction still holds, but conservativity of the joint action does not imply total ergodicity of its inside marginal under A. The earlier exact atomic sparse model illustrates the dissipative possibility, and an AC assertion alone lacks the additional residual ergodicity used in the theorem here.

Primary background for the Hopf characterization and horospheric boundary distinctions: Kaimanovich, *Hopf decomposition and horospheric limit sets*, https://arxiv.org/abs/0807.0995 . We do not equate convergence of the critical tree Green series with dissipativity of the single-boundary or joint H action.

## Remaining gap

The strongest new sufficient conditions are total ergodicity of the residual marginal (already at congruence-open levels), adapted stationarity of that marginal, or its ordinary A-ergodicity plus an AC visual component. Each forces full visual product/all local radii one. In the A-ergodic nonvisual case we obtain an exact ordinary cross-local boundary map and singularity, not an exotic finite-dimensional representation. No implication from Springer uniqueness to these marginal ergodicity/regularity properties or exclusion of the singular-ergodic alternative has been proved.
