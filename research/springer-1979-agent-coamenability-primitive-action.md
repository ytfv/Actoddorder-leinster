# Coamenability and invariant means in the maximal primitive NIU action

**Status:** rigorous consequences of hypothetical coamenability and countermodels to proposed shortcuts. No contradiction to NIU obtained.

Setup: G=SL₂(Q), H globally maximal full-Springer NIU, M=N_G(H) maximal proper NIU, X=G/M infinite primitive, o=M. Original Λ≤H is ZD and commensurated by all G, so has finite Λ-orbits on X. The only finite H-orbit is {o}. Each rational root group acts freely; every split torus orbit on the corresponding root-orbit space is infinite.

## 1. Literature guard: discrete rank-two Property FM′ unavailable

Property FM′ means every transitive amenable action has finite orbit, equivalently every coamenable subgroup has finite index. [Cornulier, Irreducible lattices, invariant means, and commensurating actions](https://www.normalesup.org/~cornulier/FWFM.pdf), Proposition 6.16, proves topological FM′ for SL_n(A_I), n≥2. But Corollary 6.17 transfers to **discrete** rational/S-integral groups only n≥3 via property T of SL_n(R). Remark 6.18 explicitly leaves rank two with nonempty localization plausible/open. The current Kourovka Notebook 20.24 still asks about faithful transitive amenable action of SL₂(Z[√2]). Cannot use the adelic theorem for discrete SL₂(Q) or assume property T.

A simple **NIU coamenable subgroup in a rational integral group**: in Γ=PSL₂(Z), let N=Γ(2)/{±I}, finite-index free rank 2 with 3 cusps. C=[N,N] is normal in Γ. Γ/C virtually abelian, amenable. For standard cusp translation c, c² represents a nonzero class in N_ab: peripheral loops in three-punctured sphere have single sum relation and each nonzero. Thus c infinite in Γ/C, no nontrivial power of any conjugate belongs to C. Every projective parabolic is such a power. C is NIU and coamenable in Γ. This does not make it coamenable in G, where Γ is not coamenable.

## 2. Character rigidity forces local freeness in mean

Assume m G-invariant mean on X. Maximal NIU M contains center by maximality (if adjoining −I produced trace-two nonidentity, its square would already do so in M). Pass PSL₂(Q). Function
\[
\chi(g)=m(\mathrm{Fix}(g))
\]
is normalized conjugation-invariant positive-definite (mean of quasi-regular diagonal coefficients). By [Peterson–Thom, Character rigidity for special linear groups](https://math.vanderbilt.edu/peters10/petersonthom2013.pdf), Theorem 3.5, normalized traces of PSL₂(Q) are convex combinations of regular and trivial traces. Nonidentity unipotents have empty fixed sets, so trivial weight zero. Thus m(Fix(g))=0 for every noncentral g. Pushforward mean through stabilizer map to compact Chabauty space (restricting to continuous functions) gives measure concentrated on trivial projective subgroup. For every finite subset of distinct projective elements, their images of x are distinct on a conull set (finite union of fixed-set nulls).

Every bounded-size Λ-orbit stratum is null: if |Λx|≤n then any fixed infinite-order λ∈Λ has λ^{lcm(1,…,n)} fixing x, noncentral.

Stronger: for every d, set of points whose finite permutation Λ-orbit module has all irreducible constituents of degree ≤d is null. Jordan finite linear group theorem gives uniform N such that Nth powers commute in every finite image of degree ≤d. Choose λ,μ∈Λ infinite order in distinct tori. [λ^N,μ^N] noncentral (central commutator would imply commute by nonzero traces). It fixes all points in such finite orbit, so entire bounded-degree stratum null.

This is not a contradiction: locally free in mean is much weaker than free. A residually finite nonamenable free group acting on disjoint finite quotient sets along a residual chain admits an ultralimit of uniform invariant means with every nonidentity fixed set null. Amenable Schreier actions need not supply countably additive mass on any one stabilizer.

## 3. Schlichting completion and exact Λ-averaged Følner vectors

Let G̃ be completion of (G,Λ), modulo core if necessary, K₀=closure Λ compact open, and closure M open. G̃/closure M identifies with X (dense rational G, open stabilizer).

If M coamenable in discrete G, closure M coamenable in G̃: conditional affine fixed-point characterization transfers by density (a continuous affine action with closure-M-fixed point has M-fixed point, hence G-fixed point, hence closure-G-fixed). Compare [Anantharaman-Delaroche, Approximation properties for coset spaces](https://idpoisson.fr/anantharaman/Almost_normal_v1.pdf), Proposition 3.4; here closure M need not be compact.

Thus quasi-regular ℓ²(X) admits almost invariant unit vectors uniformly on compact subsets of G̃. Averaging over K₀ changes any vector uniformly almost invariant on K₀ by arbitrarily small norm, yields exactly Λ-invariant vector and preserves almost invariance. Can choose finite support before averaging by density and after averaging since finite Λ-orbits. Normalize to obtain finite-support Λ-invariant almost invariant unit vectors, equivalently finite-support probabilities approaching G-invariance in total variation. Earlier c₀-Hecke obstruction forbids finite-dimensional invariant spaces, not escaping sequences of almost invariant vectors.

Every almost invariant unit net in ℓ²(X) converges coordinatewise to zero: any fixed finite collection of coordinates becomes equal asymptotically, and the norm bounds that common value by inverse sqrt of arbitrary collection size. Thus its projection to H- or M-invariant line Cδ_o tends to zero. Removing this coordinate gives almost invariant vectors for H-action on X∖{o}. Any weak-* limit of the associated probabilities is invariant mean, hence by §2 all bounded-degree Λ strata have limiting mass zero.

In particular coamenability implies amenable H-action on complement of its unique finite orbit, not uniform almost invariance on all H. Full finite-dimensional representation uniqueness by itself does not provide spectral gap there.

## 4. Integral subgroup noncoamenability and kernel reduction

SL₂(Z) not coamenable in G: rational action maps cosets to local vertex quotient with compact open stabilizer; coamenability transfers to local completion, would imply amenability of local group. Also [Approximation properties for coset spaces](https://idpoisson.fr/anantharaman/Almost_normal_v1.pdf), Example 3.3. Similarly A=H∩SL₂(Z) not coamenable in H, since H finite-adelically dense and H/A maps to local vertex quotient by integral stabilizer. Thus Λ≤A not coamenable in H. If M coamenable in G, Λ cannot be coamenable in M by transitivity of coamenability and Λ≤SL₂(Z).

Let K be extra kernel of full-Comm completion's map to finite adelic group. Since closure H is open (contains K₀) and maps densely to adelic quotient, its image is open dense, hence whole quotient. Therefore G̃=K closure H=K closure M, and K acts transitively on X. If M coamenable in G, K∩closure M coamenable in K by restricting the invariant mean. Reduction to extra kernel, not proof kernel amenable.

Conversely amenability of transitive normal kernel implies only a kernel-invariant mean, not quotient invariance. Contrast Z²⋊SL₂(Z) acting on Z², amenable translation kernel transitive but full action not amenable by relative property T with translation subgroup (ℓ²(Z²) has no translation-invariant vector). Mere kernel amenability cannot settle coamenability here.

## 5. Root-orbit and logarithmic-index constraints

For any root U, push invariant mean to Y=U\X. It is T-invariant for normalizer torus T. Every T-orbit on Y infinite by earlier exclusion, so singleton Y-points null. Thus every individual U-orbit in X null, as is every finite union. Borel amenability is consistent: B=U⋊T acting on B/L for infinite-index L≤T, U free, T regular on infinite T/L, invariant mean exists by amenability. This model tests only root/torus amenability reasoning, not primitive G-action.

Finite Λ-orbit size s(x)=[Λ:Λ∩G_x] defines bounded cocycle c_g(x)=log(s(gx)/s(x)). Indeed let A₁=Λ, A₂=g⁻¹Λg, C=A₁∩A₂; then
\[
\frac{s(gx)}{s(x)}
=\frac{[A_2:C]}{[A_1:C]}
 \frac{[A_1\cap G_x:C\cap G_x]}{[A_2\cap G_x:C\cap G_x]}.
\]
All terms bounded by fixed commensuration indices. Identity c_{gh}(x)=c_g(hx)+c_h(x), integrated against invariant mean, gives homomorphism G→R, zero by perfectness. Thus balanced mean logarithmic orbit-size drift. No pointwise positive drift for any split normalizer established; local scale controls subgroup commensuration but not these variable point stabilizer ratios.

## 6. Invariant random matching on rational boundary collapses to empty

If M contains a noncentral split semisimple element, NIU eigenpair geometry gives M-invariant partial matching of P¹(Q) (earlier split-torus note). Each coset gM determines translated matching. All partial matchings form compact closed subspace of product {0,1} indexed by unordered rational pairs: every vertex incident to at most one edge, a closed condition.

Invariant mean on X pushes to G-invariant probability measure there by restricting mean to continuous functions of translated matching. G doubly transitive on P¹(Q), so every pair edge same probability a. For fixed vertex, arbitrarily many partner edge events are disjoint, so a=0. Countably many rational pairs, hence probability supported on empty matching.

Thus every fixed finite collection of partner constraints is mean-null. Even if all translated matchings have full domain, no contradiction: full-domain condition not closed and partners escape any finite subset in mean. Real projective closure loses matching under ZD real density. A stationary boundary argument needs actual tightness/nonescape, not just coamenability.

## 7. Abstract full Springer uniqueness plus singleton finite orbit need not give gap

Take K=SL₂(Q), L infinite finitary alternating group on countable set, J=K×L. L locally finite simple perfect, no finite-dimensional nontrivial complex reps: simplicity would make faithful, but arbitrarily large finite alternating subgroups violate Jordan index bound in fixed dimension. Thus all finite-dimensional J-reps factor K, full abstract Springer uniqueness and no finite quotients.

Let J act on {o}⊔L by fixing o and regular action of quotient L on complement. Singleton is only finite orbit, yet complement amenable since L locally finite. SL₂(Z)×1 commensurated and detects all finite-dimensional rep closures via K, while its orbits on this action are singleton. Countermodel to spectral gap from abstract uniqueness, commensurated finite-orbit detection, and absence of finite quotients. Not faithful rational rank2 nor primitive maximal action; identifies additional geometry required.

## Remaining gap

Actual G/M coamenability would imply Λ-averaged almost invariant vectors, locally free stabilizer limits, unbounded finite Λ-type degrees, balanced logarithmic drift, and matching partner escape. None contradicts established NIU geometry. No property FM′ theorem covers this discrete rank-two group from the cited literature, and no construction of actual invariant mean on residual G/M is given. Coamenability is neither proved nor disproved here.


## 8. Quasi-regular representation is irreducible; all finite tuple actions inherit hypothetical amenability

The actual π_X on ℓ²(X) is irreducible. Indeed any commuting bounded operator T is determined by Tδ_o, which lies in the M-invariant space, hence in the H-invariant line Cδ_o. Transitivity now forces T scalar. Therefore M coamenable would yield an **infinite-dimensional irreducible unitary representation of discrete SL₂(Q) weakly containing the trivial representation**. This is a useful sharpened formulation, not a contradiction: without type-I/Fell-closed-point information on this particular representation, irreducibility alone does not prohibit weak containment of another irreducible.

Any net ξ_i of almost invariant unit vectors on X has \(\|\xi_i\|_\infty\to0\) uniformly over X (stronger than coordinatewise vanishing). For fixed n choose n distinct elements t_j of a root group U. Its free action guarantees distinct t_j x for every x. The differences \(|\xi_i(t_jx)-\xi_i(x)|\) are uniformly bounded by the corresponding ℓ²-defects, tending to zero. The n distinct coordinates at a near-maximal point give \(1\ge n(\|\xi_i\|_\infty-o(1))_+^2\); let n grow.

For any fixed r, ξ_i^{⊗r} is almost invariant on X^r. Its squared mass on tuples with collisions is at most \(\binom r2\|\xi_i\|_\infty^2\) by the union bound on each pair of independent coordinates. Thus projecting onto the G-invariant subset of ordered pairwise distinct r-tuples and normalizing gives almost invariant unit vectors there. All these finite-tuple actions would be amenable. However each finite tuple stabilizer still contains an intersection of finitely many conjugates of Λ, hence infinite and ZD; there is no finite base for the primitive action. The stabilizer of an enumeration of all X is central, but one cannot pass finite-additive means through countably many stabilizer intersections. This pinpoints why the tensor-product action need not eventually become a free amenable action.

## 9. Amenable unitary spherical representations and the missing transfer

For π_X, Bekka amenability (an invariant state on B(ℓ²(X)) for conjugation by π_X(G)) is exactly coamenability: restriction to the invariant diagonal algebra ℓ∞(X) gives the mean, while almost invariant vectors yield an invariant state in the other direction. For a general cyclic M-fixed spherical representation π, amenability need not imply that M is coamenable (the trivial representation is always amenable).

An exact sufficient transfer would be a Bessel bound on the orbit family v_x=π(g)v (x=gM):
\[
\sum_{x\in X}|\langle w,v_x\rangle|^2\le C\|w\|^2 \quad\text{for all }w.
\]
The analysis operator T into ℓ²(X) is then bounded equivariant and injective by cyclicity; its polar decomposition yields an isometric intertwiner U into π_X. For f∈ℓ∞(X), the unital completely positive equivariant map \(f\mapsto U^*M_fU\) sends any invariant state of π to an invariant mean on X. But any nonzero finite-Hecke-rank spherical coefficient φ in the actual primitive branch must fail this Bessel bound, since applying it at w=v would give φ∈ℓ²(X), prohibited by the prior Hecke theorem. Thus this natural frame transfer is unavailable in precisely the nondecaying branch.

Moreover if π has no invariant vector, every invariant state on B(π) is singular on all compact operators: its restriction to compacts is given by a positive trace-class operator T commuting with π, by invariance. If T≠0, a positive eigenspace is a nonzero finite-dimensional invariant subspace, impossible because SL₂(Q) has no nontrivial finite-dimensional unitary representations (and π excludes trivial). Thus T=0. In particular an amenable spherical π of finite Hecke rank has an invariant state vanishing on its finite-rank Λ-fixed projection and every translated projection, despite their ranges spanning the cyclic space. No countably additive mass or nonzero normal finite-type component can be inferred from amenability.

These statements concern invariant states on unitary representations; they do not identify such states with finite-dimensional characters of H.
