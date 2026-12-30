# Exterior projection of p-open L and invariant-measure constraints

Actual branch: H rational hypothetical NIU Springer, finite integral section, S minimal denominator support, p∈S, A=H_S p-discrete and full complementary density in G_out=G^S with A=H∩K, K=∏_{q∉S}K_q. H_p dense. Deep compact open U_p with A∩U_p=1, L=H∩U_p dense in U_p. Let E be the canonical compact pro-end G_out-space and Φ the visual p-boundary map constructed earlier, η=Φ_*ν_p. In the essentially injective case Φ is a measure-class isomorphism with visual p-boundary. L preserves η because it preserves p visual measure.

## 1. L is exterior-discrete, not full exterior dense

The diagonal image of H in G_p×G_out is discrete because its intersection with U_p×K is trivial. L has compact p projection. Any sequence of distinct elements with exterior images converging in G_out would admit a convergent p-subsequence; their differences would contradict the mixed discreteness. Thus L_out is closed discrete (locally compact second countable groups; rational projective projection injective). In particular L cannot be dense in the full non-discrete restricted product.

Finite-coordinate density is a separate issue. For any finite Q outside S, H has full G_Q projection density. The closure of its projection to G_p×G_Q is either the whole product or splits off some whole factors and has a nonempty discrete residual subproduct, as in the compact-open CRT/isolation lemma for distinct local primes (any nondiscrete closed subdirect subgroup contains a whole factor; iterate). Any discrete residual must include p because outside-Q projections are jointly dense. Therefore, if there is no finite projection-discrete support containing p in p+outside, the p+Q projection is full for every finite Q. In this case projecting H∩U_p shows L is jointly dense on EVERY finite outside Q. This remains consistent with exterior discreteness: it is density for cylinders in the unrestricted product topology, not for restricted-product opens imposing integrality at all unspecified primes.

## 2. Normal width five using conjugators inside exterior K

For every deeper congruence-open L_n=H∩U_n choose a fixed p-hyperbolic a∈A. In its local eigenbasis, each full upper/lower p-root element lies in some a^k U_n a^-k (shrink root parameter by the expanding diagonal conjugation). Every SL2(Q_p) matrix is a product of at most four opposite-root elements: if lower-left entry c≠0 use E((a_11−1)/c) F(c) E((a_22−1)/c), and if c=0 first left multiply by F(1) then use the three-factor formula and undo. Hence every rational h is locally a product of ≤4 such conjugated compact factors. Approximate their U_n letters by dense L_n, and absorb the final rational residual into L_n using openness. This gives
```
H = (union_{k∈Z} a^k L_n a^-k)^{≤5}.
```
So every L_n normally generates H with width at most five, and all conjugators here are powers of a whose exterior projections lie in compact K. In particular the exterior normal closure of L is dense G_out.

However invariance of η under L does not imply its invariance under the conjugates: a^k_*η need not equal η. Compactness of these exterior powers gives weak continuity/recurrence of measures, not total variation. Since half-infinite intersections of conjugated L_n are just centralizer intersections under NIU, there is also no general eventual normalization of a noncentral element along those powers. Thus normal width, even with compact exterior conjugators, supplies no measure-invariance shortcut.

## 3. Haar-conditional singularity in the injective case

Average over the compact exterior group:
```
ηbar = ∫_K k_*η dk .
```
Then ηbar is K-invariant. Crucially **if Φ is essentially injective, η is singular to ηbar**, not merely potentially different.

Proof: η is quasi-invariant under A because A⊂H and visual measure class is preserved. ηbar is A-invariant since A⊂K. If the AC component of η relative to ηbar is nonzero, the support of its positive Radon–Nikodym density is A-invariant modulo ηbar (nonsingular translations preserve the Lebesgue decomposition and equivalence classes). Restrict ηbar to this support, obtaining a nonzero finite A-invariant measure absolutely continuous with respect to η. Pull back by the visual measurable isomorphism Φ, giving a nonzero finite A-invariant measure absolutely continuous with respect to ν_p. Impossible: any p-hyperbolic a∈A has north-south action on P¹(Q_p), and an invariant finite probability is supported on its two fixed points by recurrence, while ν_p is nonatomic.

K fixes the base end space E_K and acts transitively on each fiber K/K_e (previous pro-end theorem). Let λ be the common base marginal of η and ηbar. Disintegrating over base ends, ηbar_e is the unique K-Haar probability on the fiber, and mutual singularity implies
```
η_e ⟂ Haar(K/K_e)   for λ-almost every e .
```
Indeed disintegrate a global η-full, ηbar-null measurable set. This clarifies the exact missing measure regularity: any nonzero absolutely continuous component of the visual end-lift conditionals relative to these Haar laws would exclude injectivity. Finite congruence-deck connectivity or uniformity at a single level says nothing about this infinite-level condition.

Quantitative version: fix e with singular conditional. On increasing finite fiber partitions (coherent tail-component/coset refinements cofinal in its profinite fiber), Haar has uniform weights 1/N_r. The likelihood ratios N_r η_e(cell_r(x)) tend to infinity for η_e-a.e. x: the reverse finite-level Radon–Nikodym derivatives converge to the AC density of Haar relative to η_e, which is zero (nonnegative conditional-density supermartingale, allowing zero η cells). In particular the relative entropy of the finite conditional distribution compared to uniform,
```
log N_r − Entropy(η_e restricted to partition_r),
```
tends to infinity (monotone finite-partition relative entropies converge to full relative entropy, infinite for singular measures). Thus a uniform entropy-deficit bound, or other uniform density estimate ensuring an AC component, would suffice. No such estimate is obtained by qualitative strong approximation.

Related phenomenon: choose a_j∈A tending to identity in exterior congruence levels with p displacement tending to infinity. Such choices exist since each congruence level is finite-index in p-discrete infinite A and hence has elements of arbitrarily large p norm. Compact topology of E gives (a_j)_*η→η weakly and all sufficiently early level projections are exactly unchanged. Yet in the injective case total variation distance tends to its maximum along a p-Cartan contracting subsequence, because source visual translates converge weakly to a Dirac and the factor is a measurable isomorphism. The failure of invariance can be invisible at every fixed finite level.

Compactness of A_out lets us conjugate exterior-small sequences by arbitrary elements of A without losing convergence (uniform conjugation on compact K). If one could arrange g_j∈A, g_j,out→1, with g_j o approaching a visual-typical ξ non-tangentially in T_p, visual differentiation of Φ would force the pushed Poisson probabilities toward δ_{Φ(ξ)} while exterior continuity forces η. However critical convergence precisely rules out conical A-orbit approach at visual-a.e. ξ. Tangential approaches can concentrate in exceptional tiny subballs; arbitrary conjugation does not control that scale. Thus no visual local continuity follows from compactness of A_out.

## 4. Exact product-topology obstruction for each informative clopen

Suppose the extra hypothesis that L has dense projection to every finite outside subset holds (e.g. no finite projection-discrete support containing p in p+outside).

Let O⊂E be clopen. If its G_out stabilizer is open for the unrestricted product topology (i.e. contains full G_q at all but finitely many q, with open conditions in the remaining factors), then for every g∈G_out approximate its finitely many relevant coordinates by l∈L so that g^-1 l stabilizes O. Hence η(gO)=η(lO)=η(O). By H-equivariance of Φ, putting F=Φ^-1(O),
```
ν_p(h_p F)=ν_p(F)   for all h∈H .
```
Since H_p dense and Möbius action continuous in visual measure on measurable sets, this holds for all G_p. The Poisson transform of the boundary indicator 1_F is therefore constant on every vertex of the basepoint's type (and opposite vertices by averaging); uniqueness of bounded harmonic boundary realization forces 1_F constant a.e. Thus η(O) is 0 or 1.

Consequently in the injective case EVERY clopen O of intermediate measure must have stabilizer which is NOT product-open: there are infinitely many exterior q for which full G_q does not stabilize O. Its ordinary restricted-product stabilizer is open by continuity on compact E, so contains K_q for all but finitely many q; at the infinitely many failing coordinates the intersection with G_q is exactly maximal compact K_q (any larger open subgroup is unbounded hence full). This is why approximating finitely many exterior coordinates cannot prove η invariance by itself. It is not known that the actual pro-end action has product-open clopen stabilizers, and the earlier fiber/tail description permits dependence on infinitely many q.

If all clopen stabilizers were product-open, η would be G_out-invariant, which rules out the injective visual factor (alternatively the preceding indicator argument rules out all intermediate-measure clopens). The constant case remains possible even under that condition.

No finite-dimensional representation, invariant twisted section, or exclusion of the constant case is obtained. This note gives exact necessary source-measure singularity and product-topology constraints, rather than assuming a large normal closure preserves a measure.
