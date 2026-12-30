# Partner-geodesic occupation, critical measure, and recurrent-cover obstruction

This note treats the finite-adelic dense branch where Γ=H∩PSL2(Z) is infinite. Work projectively. The standing Springer reduction gives real density, perfectness, commensuration of Γ by H, and Zariski density of Γ. Under NIU, Γ has infinite index in PSL2(Z): a finite-index subgroup contains a nonidentity power of the standard cusp unipotent.

## 1. Finite Bowen–Margulis measure is an exact sufficient criterion

**Proposition.** Suppose Γ is a non-elementary discrete Fuchsian subgroup commensurated by a perfect dense subgroup H of PSL2(R). If Γ is divergent at its critical exponent δ, its Patterson–Sullivan conformal density is the standard Lebesgue visual density up to a positive scalar, so δ=1 and its Bowen–Margulis–Sullivan (BMS) measure is proportional to Haar on Γ\PSL2(R). In particular finite BMS measure forces Γ to be a lattice. Under NIU, a divergent Γ must instead have infinite BMS mass.

Proof. The standard rank-one Hopf–Tsuji–Sullivan theorem gives uniqueness up to scalar of the critical conformal density of a divergent group. Passing to a finite-index subgroup preserves the critical exponent and divergence: orbit displacement differs by bounded amounts on finitely many cosets, so the corresponding Poincaré sums converge or diverge together. For h∈H, let D=Γ∩hΓh⁻¹. The original density (ν_x) is D-equivariant, and so is the transported density (h_*ν_{h⁻¹x}); both have dimension δ and are nonzero. By uniqueness for D, there is c(h)>0 with h_*ν_{h⁻¹x}=c(h)ν_x for every x. Transport is an action, so c is a homomorphism to the abelian group R_{>0}. Perfectness makes c=1.

For a fixed basepoint o, the conformal rule expresses ν_x as ν_o with a continuous Busemann exponential density. Thus x↦ν_x is weak-* continuous. Transport also varies continuously under real isometries. Density now extends the exact H-equivariance identity to every g∈PSL2(R). In particular the stabilizer of o preserves ν_o, forcing it to be proportional to the rotationally invariant visual probability. Its translates are the usual dimension-one Lebesgue visual measures. Comparing their Busemann transformation law with the original δ-conformal law gives δ=1 (evaluate at x≠o, where the Busemann function is not identically zero). The BMS construction in Hopf coordinates then equals Haar up to normalization.

If the BMS measure has finite positive mass, its flow is conservative by Poincaré recurrence, hence Γ is divergent by Hopf–Tsuji–Sullivan. Apply the previous paragraph to conclude finite Haar covolume. Since Γ is contained in the modular lattice, this forces finite index and therefore a unipotent, as desired.

Primary reference for the rank-one dichotomy and conformal uniqueness: Burger–Landesberg–Lee–Oh, *The Hopf–Tsuji–Sullivan dichotomy in higher rank and applications to Anosov subgroups*, J. Modern Dynamics 19 (2023), section discussing classical rank one and the conformal-measure theorem: https://people.math.ethz.ch/~burger/pub/2023_Hopf_Tsuji_Sullivan.pdf . This is an application of standard critical-measure theory, not an unconditional proof of finite BMS from representation uniqueness.

## 2. Ford horoball truncation and quantitative escape of flow-almost-invariant probabilities

Use the balanced coset theorem proved in growth2 commit 9aa4840: in this branch the family of distinct Γ-projected ordered partner geodesics indexed by balanced denominator d≤T has cardinality

    N(T)=Σ_{d≤T} d φ(d) ∼ T³/(3ζ(2)),

with primitive endpoint determinant D=d²; at most O(T² e^r) of these cosets have projected geodesic meeting the projection of a radius-r ball about the fixed basepoint in H². We use this prior count, not reprove it.

For rational x=[a:c], define its height-Y Ford horoball by g_x{Im z≥Y}, where g_x∈PSL2(Z) carries ∞ to x. This is independent of the representative because the cusp stabilizer consists of translations. For Y≥1 the interiors of all such horoballs are disjoint. The oriented geodesic from distinct rational endpoints x,y with primitive determinant D enters the two endpoint horoballs at the two ends; the segment between their boundary crossings has *exact* length

    ℓ(D,Y)=2 log(DY).

Indeed by an integral Möbius transformation take x to ∞ and y=a/c with |c|=D. The line is vertical above a/c. Its upper horoball begins at height Y; the top of the lower horoball is height 1/(c²Y). Integrating ds=dy/y gives the claimed length. Consequently, with fixed Y>1, each balanced geodesic has a natural finite central segment of length ℓ_d=4 log d+2 log Y. The entire geodesic is proper in Γ\H², since its two ends go out the corresponding cusps of the *base* modular surface. No recurrence statement can change this individual rational-geodesic fact.

Lift the central segments with their unit tangent orientation to Γ\PSL2(R), and define a probability ν_T by summing their arc-length measures and normalizing by

    L(T)=Σ_{d≤T} dφ(d) ℓ_d ≍ T³ log T.

The comparability follows at once from N(T)≍T³ and N(√T)=o(N(T)). For every fixed geodesic-flow time s, the difference of an arc-length segment measure and its translate has total variation at most 2|s|, including if the translated segment overlaps it several times (pushforward does not enlarge variation). Therefore

    ||(g^s)_*ν_T−ν_T||_TV ≤ 2|s| N(T)/L(T) = O_s(1/log T).

These probabilities are asymptotically flow-invariant.

But every compact C in Γ\PSL2(R) has basepoint projection in the image of some fixed ball of radius r in H². This follows by lifting finitely many relatively compact neighborhoods covering C through the quotient map. Only O(T² e^r) of the balanced geodesics can intersect that projection, by growth2's count. Each contributes at most ℓ_d=O(log T) of central arc length. Hence

    ν_T(C)=O_C(T² log T / (T³ log T))=O_C(1/T).

Even the less normalized measure formed by dividing the sum of arc-length measures by N(T) instead of L(T) has local mass O_C(log T/T). Thus the canonical central-segment probability sequence escapes completely on every compact, notwithstanding its asymptotic geodesic-flow invariance.

**A possible decisive target is tightness/non-escape of these specific probabilities from Springer uniqueness.** It would directly contradict the quantitative bound, but cannot be inferred from approximate flow invariance or recurrence alone.

## 3. Why conservative flow does not supply the missing positive fraction

If Γ has infinite covolume and its geodesic flow is conservative ergodic for Haar, the infinite-measure ergodic theorem gives time average zero for the indicator of each compact, almost everywhere. One way to see this is that the Birkhoff limit for an L¹ function is invariant, nonnegative for an indicator, and integrable by Fatou; ergodicity on an infinite total measure space then forces the constant limit to be zero. (Use a unit-time integrated indicator to pass from discrete to continuous averages.) Thus infinitely many visits do not imply any positive limiting fraction of time in a compact. Moreover all the rational endpoint geodesics above lie in an exceptional null set for visual/Liouville measure, so a recurrence conclusion for almost every geodesic cannot directly control them.

A concrete NIU integral model makes the distinction sharp. Let Λ be the projective principal congruence group Γ(2), the free rank-two fundamental group of the three-cusped sphere, with peripheral generators a,b,c and abc=1. Define φ:Λ→Z by φ(a)=φ(b)=1 and φ(c)=−2, and put Δ=ker φ. Every nontrivial parabolic of Λ is conjugate to a nontrivial power of a,b,c; its φ-value is nonzero. Hence Δ has no parabolics. It is infinite, normal and infinite-index in the modular subgroup Λ, and its surface is the Z-cover of a finite-area three-cusped sphere with every cusp unfolded.

Bénard's recurrence theorem (Theorem 3.6 in *Drift of random walks on abelian covers of finite volume homogeneous spaces*, Bull. SMF 151 (2023), https://smf.emath.fr/system/files/filepdf/BENARD.pdf) says these Z-covers are recurrent ergodic for the suitable homogeneous random walks, even with unfolded cusps. His rank-one equivalence theorem in *Some asymptotic properties of random walks on homogeneous spaces*, https://arxiv.org/abs/2104.13181, transfers this to conservative ergodic geodesic flow. So this NIU subgroup is an explicit infinite-covolume recurrent example.

Nevertheless choose rational endpoint geodesics of determinant D_n→∞, truncate at fixed height Y, and translate each by a sufficiently far power of a generator of the deck group Z. The truncated segments are compact and the deck action is properly discontinuous, so they can be made disjoint from an arbitrary increasing compact exhaustion. Their lengths 2log(D_nY)→∞ are unchanged. The normalized arc measures on these escape every compact yet become flow-invariant up to O_s(1/log D_n). One can even have the entire translated geodesics miss a fixed compact: their projection to the base surface spends only a finite segment in the compact's base projection, and deck translates of that segment eventually miss the compact upstairs. This constructs exactly the failure of tightness for long rational-geodesic segments on a conservative NIU cover.

The example lacks the dense commensurator and full Springer property, so is not a counterexample to the desired theorem. (Indeed normal-subgroup commensurator rigidity prohibits that feature.) It refutes only the general inference from conservativity plus approximate flow invariance to tightness, including in the NIU integral setting.

## 4. Hecke recurrence does not automatically extend Γ-boundary amenability

For each prime p, the coset action H/Γ projects equivariantly onto H/A_p, where A_p=H∩PSL2(Z_p). By local density the latter is the appropriate vertex type of the Bruhat–Tits tree. A nonabelian free subgroup of H acting freely on its vertices exists by choosing two p-adic Schottky elements: local density meets open ping-pong configurations, in which every nonidentity word is hyperbolic and hence fixes no vertex. Its action on the vertex-type set is thus a disjoint union of regular free-group orbits, admitting no invariant mean (the identical paradoxical decomposition on each orbit). Hence H/A_p and H/Γ admit no H-invariant mean; Γ is not coamenable in H. This prevents the standard passage from Γ-amenability of a boundary action to H-amenability via coamenability.

Likewise normalized radial Hecke stationarity on a compact boundary is much weaker than invariance under the ambient local group. Even for PSL2(Q_p) acting on P^1(Q_p), the K_p-invariant visual probability is stationary for every K_p-bi-invariant probability step: the output remains K_p-invariant, and there is a unique such probability since K_p is transitive. Yet it is not invariant under PSL2(Q_p). Consequently stationarity under spherical Hecke averages by itself cannot upgrade the local-boundary data to the H-equivariant probability kernels excluded in the earlier topology note.

## Status

Two exact new targets for the finite-adelic dense branch: finite critical BMS mass, or non-escape/tightness of the canonical balanced partner central-segment probabilities. Either is enough to contradict NIU given the prior reductions. The results here show why mere critical divergence, conservativity, radial Hecke stationarity, or approximate flow invariance do not provide the missing implication. No use of full Springer uniqueness has yet forced either target.
