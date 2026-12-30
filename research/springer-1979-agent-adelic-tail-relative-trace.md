# High-prime compact tails and relative trace extension rigidity

**Status:** several exact tail constraints and a faithful rank-two relative trace-extension theorem. The full adelic H-central state rigidity question is not solved; H-bi-invariant states were already excluded from ordinary quotients.

Use projective G=PSL₂(Q) to suppress center. In the full-Comm residual branch H≤M is faithful rational Springer NIU, and Λ≤H is original integral ZD subgroup commensurated by all G, congruence dense. Fix finitely generated integral ZD Λ₀≤Λ with full congruence closure and finite symmetric generators S₀. Bourgain–Varjú all-modulus expansion gives uniform gap for nontrivial finite unitary representations through its congruence quotients.

## 1. Uniform normalized character decay at arbitrary high-prime levels

**Lemma.** For any fixed nonidentity projective rational g, for all sufficiently large odd primes p and every k≥1, every nontrivial irreducible complex representation σ of SL₂(Z/p^k) satisfies
\[
\left|\frac{\operatorname{tr}\sigma(g\bmod p^k)}{\dim\sigma}\right|
\le C p^{-1/2}
\]
with an absolute C, independent of k (exclude finitely many p where denominators fail or g reduces to a scalar).

Proof. For sufficiently large odd p, the reduction of g mod p is nonscalar. Its centralizer in M₂(Z/p^k) is the span of I and g: choose a vector v such that (v,gv) is a basis mod p (a nonscalar 2×2 matrix has a cyclic vector), lift it to a basis mod p^k, and an operator commuting with g is determined by its image on v, hence aI+bg. The determinant-one condition is the quadratic equation
\[
a^2+ab\operatorname{tr}(g)+b^2=1.
\]
There are at most 2p solutions mod p by viewing it as monic quadratic in a for each b. At each such solution the gradient is nonzero mod p by Euler's formula for a homogeneous quadratic (a∂_a+b∂_b=2 on level 1). Hence exactly p lifts per further level, in particular at most 2p^k centralizer elements. Column orthogonality for finite group characters now gives \(|\operatorname{tr}\sigma(g)|\le\sqrt{2p^k}\).

For the dimension bound, reduce to the **minimal level** k of σ (replace a higher level by the one through which it actually factors). For k=1, a nontrivial σ is nontrivial on the upper root U(F_p), because its conjugates generate the group. A nonzero additive U-character has an orbit of size (p−1)/2 under the diagonal torus, all occurring in σ, so dimσ≥(p−1)/2.

For k≥2 put m=ceil(k/2), l=floor(k/2), and
\[
N_m=\ker(\mathrm{SL}_2(\mathbb Z/p^k)\to\mathrm{SL}_2(\mathbb Z/p^m)).
\]
This is the abelian group \(\mathfrak{sl}_2(\mathbb Z/p^l)\) via \(X\mapsto1+p^mX\), since 2m≥k. Its characters correspond to traceless A mod p^l by nondegenerate trace pairing (p odd). Minimality of the level implies that at least one character in σ has A not zero mod p: otherwise every weight is trivial on the last layer \(N_{k-1}\), making σ factor lower. A mod p is therefore nonscalar. Its orbit under conjugation of SL₂(Z/p^l) has size at least
\[
|\mathrm{SL}_2(\mathbb Z/p^l)|/(2p^l)\ge c p^{2l}.
\]
Indeed the same cyclic-vector centralizer argument applies to A, with the determinant equation for aI+bA again homogeneous quadratic equal 1 and at most 2p mod-p solutions. All characters in its orbit occur in σ, as distinct weight spaces for the abelian normal subgroup. Hence dimσ≥c p^{2l}. Combining bounds gives ratio \(\ll p^{k/2-2\lfloor k/2\rfloor}\le C p^{-1/2}\) for k≥2, and the same bound at k=1. QED.

For arbitrary moduli with all prime factors escaping to infinity, CRT expresses the group and irreducibles as products. The normalized character of a nontrivial product irreducible is bounded by C q_min^{-1/2}, since at least one nontrivial prime factor supplies the bound and all others have modulus≤1. This is uniform in all exponents, number of prime factors, representation degrees and multiplicities. For projective quotient representations the same bounds apply to their lifts (at large primes the SL₂ groups are perfect and have no nontrivial one-dimensional representations).

Thus **every normalized central trace of a high-prime compact representation** is asymptotically a mixture of the trivial and regular rational projective traces, with only the weight of trivial factors undetermined. This is a trace statement, not an operator norm estimate.

## 2. Tracial ultraproduct reduction and the exact trace-null tail gap

Let \(q_n\) be moduli all of whose prime factors tend to infinity, and \(\rho_n\) nontrivial finite congruence representations with no trivial constituents. Every fixed rational g is integral at these primes eventually, so assigning \(\rho_n(g)\) by reduction for sufficiently large n defines an honest homomorphism of projective G in the norm reduced product/ultraproduct (arbitrary initial assignments vanish in the quotient). Restrict to central-character-compatible reps when passing projectively.

The normalized trace of these matrices tends to δ_e by §1. In the **tracial ultraproduct** of the matrix algebras (quotient by sequences of normalized Hilbert–Schmidt norm tending to zero along the ultrafilter), the von Neumann algebra generated by the rational group image is therefore the regular group algebra L(G) with faithful canonical trace: the trace-GNS inner products on the group ring are exactly those of the regular rep. In particular its generated C*-norm is the reduced rational norm.

Consequently every tail state factoring through this tracial-ultraproduct image, if H-central, is regular by the previously proved relative Powers property on C*_r(G). Trivial constituents may be split off separately and contribute the trivial character. Thus a prospective noncentral H-central state from the high-prime compact tail must detect the **trace-null kernel between the norm product and tracial product**, not be an ordinary normalized character limit. This is a sharper location of the problem than merely saying high dimensions defeat HS estimates.

## 3. Dimension-free state mixing if the central state extends invariantly

There is a useful replacement for a false operator-norm inference: uniform Hilbert–Schmidt expansion *does* control invariant states on the **full matrix product**, via normal density operators and square roots.

Let \(\mathcal B=\prod_n B(V_n)\) with Λ₀ acting by the coordinatewise conjugations of the modular representations (choose moduli coprime to denominators; Λ₀ integral so there is no domain issue). Suppose Ψ is a Λ₀-invariant state on this full product, vanishing on c₀ block sequences (a tail state). We claim it is invariant under the full coordinatewise finite-group averages \(E=\prod E_n\), where E_n projects to the commutant of the finite group image in B(V_n).

Normal states on the von Neumann product are weak-* dense in all states, and are represented by positive trace-class densities \(T=(T_n)\), \(\sum_n\operatorname{Tr}T_n=1\). Approximate Ψ on finite test sets by normal states. Invariance means their finite S₀ differences converge weakly to zero in the predual (its weak topology is tested by all B). Taking convex combinations of tails by Mazur's lemma yields approximants with
\[
\sum_n\|\rho_n(s)T_n\rho_n(s)^*-T_n\|_1\longrightarrow0
\quad(s\in S_0)
\]
while still converging weak-* to Ψ. The normal state mass on any fixed finite block set tends to zero because Ψ is a tail state.

By the Powers–Størmer square-root inequality, \(X=(\sqrt{T_n})\) has norm 1 in direct sum Hilbert–Schmidt spaces and is almost invariant under the conjugation reps. Apply uniform Bourgain–Varjú gap to the orthogonal complement of their invariant spaces (conjugation is just a finite group unitary representation). The orthogonal invariant projection is blockwise E_n, so \(Y=(E_n(\sqrt{T_n}))\) is positive, commutes with all finite images, and \(\|X-Y\|_2\to0\). Direct-sum Hölder gives
\[
\|X^2-Y^2\|_1\le\|X-Y\|_2(\|X\|_2+\|Y\|_2)\to0.
\]
Normalize Y² (trace tends to 1). We obtain approximating normal states with densities commuting with all finite block images. In particular each factors through E; taking the limit gives Ψ=Ψ∘E. This is dimension-free **state-level** mixing, not norm convergence of conjugation averaging on all operators.

By §1, restriction of Ψ to the rational-image group algebra is therefore regular/trivial mixture (high-prime normalized central traces, then limit). An invariant state on the norm reduced product/ultraproduct lifts to the product, so the same conclusion applies.

**Missing step.** An H-central state given only on the rational group-generated subalgebra of the product need not admit a Λ₀-invariant extension to the full product. Hahn–Banach extends it as a state, not invariantly; Λ₀ is nonamenable, and the product-profinite conjugation action on singular states need not be continuous. Cesàro averaging can at best give a stationary extension without individual almost invariance; spectral gap alone does not turn trace-norm approximate stationarity into approximate invariance uniformly in dimension. Thus the above conditional theorem is not a proof of the requested full tail rigidity.

## 4. Faithful rank-two relative trace extension: regular or c₀ restriction

This provides a different, purely rational constraint that may reduce the missing tail input.

**Lemma.** Let P≤G be a projective rational subgroup containing a ZD subgroup Λ commensurated by all G (one may take P=Λ). Let φ be a normalized P-central positive-definite function on G, and suppose its restriction τ to P belongs to c₀(P). Then φ is zero off P. In particular if τ=δ_e on P, φ=δ_e on G.

Proof. In the cyclic GNS π,v of φ, P-centrality defines a commuting right P-unitary action, by right multiplication on the algebraic cyclic span (norm preservation follows from conjugation invariance). The closed H-space W=closure span π(P)v identifies with the trace-GNS \(L^2(N_\tau,\tau)\) of the tracial positive-definite restriction. W reduces both the left and right P actions. For g∈G put \(T_g=P_W\pi(g)|_W\). It commutes with the right P action, so belongs to the left finite von Neumann algebra \(N_\tau\) on \(L^2(N_\tau,\tau)\). For k∈P∩gPg⁻¹,
\[
\lambda_\tau(k)T_g=T_g\lambda_\tau(g^{-1}kg).
\]
Thus the element T_g viewed in L²(N_τ,τ) is fixed by the twisted unitary action \(B\mapsto\lambda_\tau(k)B\lambda_\tau(g^{-1}kg)^{-1}\).

If g∉P, every twisted orbit of a symbolic x∈P under \(x\mapsto kxg^{-1}k^{-1}g\) is infinite. Otherwise a finite-index stabilizer in P∩gPg⁻¹ would satisfy \(kx=xg^{-1}kg\). Its intersection with Λ∩gΛg⁻¹ is finite-index ZD (Λ globally commensurated); hence xg⁻¹ centralizes a ZD rational subgroup, so is projectively identity. This would force x=g∈P.

For any fixed x∈P, choose arbitrarily many distinct elements x_i in this infinite twisted orbit with pairwise \(|\tau(x_i^{-1}x_j)|\) arbitrarily small. Indeed τ∈c₀, so each previous point excludes only a finite difference set, and greedily avoid their union. The average of the group vectors λ_τ(x_i) has arbitrarily small L² norm (diagonal contribution 1/count, offdiagonal small). Since T_g is twisted-invariant, its inner product with λ_τ(x) equals its inner product with that average, hence zero. Group vectors span a dense space, so T_g=0. Therefore φ(g)=〈π(g)v,v〉=0 off P. QED.

Conversely extension by zero of a trace on P is P-central positive-definite, via induction, so c₀ traces of the subgroup need not themselves be regular. But in the actual H-central situation we can take **P=Λ rather than H**, and use the original global commensuration.

**Corollary.** Any H-central state on G whose restriction to the preserved integral Λ belongs to c₀(Λ) is the regular trace of G. By the lemma it is supported on Λ. H-centrality then implies support is contained in core_H(Λ)=∩_{h∈H}hΛh⁻¹. This core is central: if noncentral it is a ZD normal subgroup of the ZD H, contained in the integral group, so its closure at each finite place is compact and normalized by the dense local H-image. Such compact normal subgroup of SL₂(Q_p) is central, contradiction. Projectively the core is trivial.

In particular regular restriction to Λ (or to H) suffices for global relative character rigidity, without operator norm estimates in the tail.

### A special mixture on H

If φ|H is a convex combination of trivial and regular traces, the cyclic left/right H-space splits into trivial and regular GNS components v₀,v₁. Each is fixed by the diagonal H-action implementing conjugation. Cross coefficients with π(g) vanish: the vector π(g)v₀ is invariant under H∩gHg⁻¹, an infinite subgroup; its projection to the regular H-component must vanish. For the reverse cross coefficient use inversion. Thus φ decomposes into the weighted H-bi-invariant state from v₀ and the regular state from v₁ (previous lemma). If φ factors through the ordinary quotient, the H-bi-invariant part is trivial by the previous local finite-test theorem. Therefore relative trace rigidity on the ordinary quotient would follow from this restricted character dichotomy on H. Full finite-dimensional Springer uniqueness does not prove that dichotomy for infinite-dimensional tracial representations.

## Remaining gap

Uniform high-prime normalized traces and even dimension-free mixing of *invariant full-product states* are controlled. Faithful rational geometry also shows that **mere c₀ restriction to Λ** is enough for global regularity. What remains is to prove that an H-central state on the rational tail norm subalgebra either factors through its tracial ultraproduct image, extends invariantly to the full matrix product, or has c₀ restriction to Λ (perhaps plus a trivial component). None follows from Bourgain–Varjú alone: it controls HS conjugation, not arbitrary singular states of a subalgebra's norm completion. No actual noncentral H-central tail state satisfying the full hypothetical rational H conditions is constructed.


## 5. Canonical trivial split and uniform exclusion of every bounded-dimensional tail twist

If the compact-tail representations include trivial constituents, these can be split off **inside the rational norm-tail algebra itself**. Use the fixed S₀ averaging Laplacian. Uniform Bourgain–Varjú gap isolates its zero eigenvalue uniformly; by functional calculus the projection onto Λ₀-invariant vectors is in the group-generated norm algebra. In each full modular image this is exactly the trivial constituent projection since Λ₀ surjects. It is central for rational group images (eventual reductions), and on its range every rational element acts as identity. Thus a state splits into its trivial weight and a state on the all-nontrivial compact-tail block. Below restrict to the latter.

Write D_n for minimal dimension of nontrivial irreducible constituent of the finite representation ρ_n. Section 1's degree proof (or CRT and just the level-one bound) yields D_n→∞ when every prime in the moduli escapes. There is a uniform positive spectral gap on the S₀ conjugation action on the complement of the matrix commutant.

**Proposition.** For every fixed d, the family of restrictions to Λ₀ of these high-prime ρ_n tensor **any** unitary representation σ of Λ₀ of dimension ≤d has a uniform positive spectral gap for all sufficiently late n. Here σ need not have finite image and may vary with n.

Otherwise choose almost invariant unit vectors in \(\rho_n\otimes\bar\sigma_n\), viewed as Hilbert–Schmidt maps T_n:V_{σ_n}→V_n of norm 1. Almost invariance is approximate intertwining:
\[
\|\rho_n(s)T_n-T_n\sigma_n(s)\|_2\to0\quad(s\in S_0).
\]
Then A_n=T_nT_n* is a positive matrix of trace 1, rank ≤d, with trace-norm conjugation defects tending zero (factor the difference and apply HS Hölder). Square roots X_n=√A_n have HS norm 1, rank≤d, and by Powers–Størmer are almost invariant in HS norm. Uniform conjugation gap forces their distance to the invariant commutant subspace to tend to zero.

However write \(\rho_n=\bigoplus_\alpha \rho_\alpha\otimes 1_{W_\alpha}\), with d_α=dimρ_α≥D_n. Orthogonal HS projection E_n onto the commutant sends each diagonal block \(X_{\alpha\alpha}\) to \(d_\alpha^{-1}I\otimes\operatorname{Tr}_{V_\alpha}X_{\alpha\alpha}\), and kills off-diagonal blocks. Since X_n positive,
\[
\|E_nX_n\|_2^2
=\sum_\alpha d_\alpha^{-1}\|\operatorname{Tr}_{V_\alpha}X_{\alpha\alpha}\|_2^2
\le\frac{(\operatorname{Tr}X_n)^2}{D_n}
\le\frac{d}{D_n}\to0.
\]
Contradiction to \(\|X_n\|_2=1\) and its distance to commutant tending zero. QED.

Consequently no fixed finite-dimensional unitary Λ₀-representation is weakly contained in the high-prime nontriv tail family: tensoring with its contragredient would weakly contain trivial, contrary to the proposition. In particular any H-central tail state's nontriv component has **no finite-dimensional Λ₀-type at all**, even one of infinite image. This is stronger than simply excluding finite characters by CSP/τ. The same applies to finite-dimensional Λ-types by restriction to Λ₀.

## 6. Faithfulness of every trace component in the nontriv tail

For any fixed projectively nonidentity λ∈Λ, a finite set of its Λ-conjugates generates a Zariski-dense integral subgroup L_λ. Indeed the algebraic closure of the full normal closure is nontrivial normal in the connected simple SL₂ modulo center, hence all; Noetherianity/finite-dimensionality gives a finite witness (or choose a noncommuting conjugate unless all conjugates generate a proper elementary subgroup, and use a third if needed). Strong approximation gives open congruence closure, hence surjective reductions modulo all moduli whose prime factors avoid a fixed finite exception set. Bourgain–Varjú gives uniform gap on the corresponding nontrivial finite irreps for a finite symmetric generating set made from these conjugates.

Let τ be the restriction to Λ of a state in the nontrivial tail which is Λ-central. In its cyclic representation, the displacements of that unit vector under all these conjugates equal \(\sqrt{2-2\operatorname{Re}\tau(\lambda)}\). Uniform gap therefore gives
\[
\operatorname{Re}\tau(\lambda)\le 1-\varepsilon_\lambda
\]
with ε_λ>0 depending on this fixed element, after passing outside the finite prime exception set. Thus the trace is faithful as a group representation: it cannot arise by pullback of a trace from a proper quotient with a noncentral element in its kernel. Every trace component also obeys the same bounds if it is a state on the tail quotient (positive parts dominated by a state factor through its C*-kernel). This rules out nondecaying traces caused simply by killing a nontrivial normal subgroup.

There is no uniform ε_λ or decay estimate as λ varies; the expansion generators and finite exceptions depend on λ. This does not exclude faithful infinite-dimensional nondecaying traces.

## 7. Exact sufficient restricted trace condition for the entire tail

Combining the canonical trivial splitting, bounded-dimensional type exclusion and §4, it suffices that the H-central state's restriction to the original Λ on the nontrivial high-prime block belong to c₀(Λ). More generally it suffices that this restriction be a convex combination of a c₀ trace and an almost periodic trace (one whose trace-GNS decomposes into finite-dimensional representations): the latter summand is excluded by §5.

In particular a mixture of trivial and c₀ traces on Λ would already solve this branch. The nontrivial tail block has no trivial Λ-component by uniform gap, and the c₀ relative trace-extension lemma plus the centrality of core_H(Λ) gives regular G coefficient. Adding the canonical trivial block gives exactly a trivial/regular mixture.

The remaining obstruction is now specifically a **faithful, infinite-dimensional, weakly mixing but nondecaying trace on Λ**, carried by the trace-null norm-tail sector and invariant under the additional H commensurations. Neither finite-dimensional uniqueness nor uniform finite-dimensional expansion excludes such an infinite trace in general. No claim is made that it exists for the actual H; ruling it out would be a sufficient new input.


## 8. Operator-norm projection gap, and an explicit counterexample for positive contractions

The distinction between uniform Hilbert–Schmidt expansion and arbitrary operator-norm expansion is real even in the actual high-prime compact representations, not merely an abstract concern.

### A. Trace-null projections cannot be almost central in operator norm

Let ρ_n be **irreducible nontrivial** congruence representations at escaping primes, d_n their dimensions. For a projection P_n of nonzero rank r_n in B(V_n), its normalized HS vector P_n/√r_n has norm 1. Its commutation defect with any unitary u satisfies
\[
\|(uP_nu^*-P_n)/\sqrt{r_n}\|_2
\le \sqrt2\,\|uP_nu^*-P_n\|,
\]
since the difference of two rank-r_n projections has rank at most 2r_n. The orthogonal HS projection of P_n/√r_n to the irreducible commutant scalars has norm √(r_n/d_n). Uniform BV gap on the conjugation representation therefore gives, for a constant κ>0 and fixed finite generators S₀,
\[
\max_{s\in S_0}\|\rho_n(s)P_n\rho_n(s)^*-P_n\|
\ge \frac{\kappa}{\sqrt2}\sqrt{1-r_n/d_n}.
\]
In particular the intersection of the trace-null ideal of the irreducible-block norm ultraproduct with the commutant of Λ₀ has no nonzero projections: a nonzero ultraproduct projection lifts to projections (round an approximate selfadjoint idempotent by functional calculus), has rank fraction tending zero by trace-nullity, and would have commutation defects tending zero, contradicting the bound.

Thus if the trace-null ideal in the rational-image norm algebra had a quasicentral approximate unit of **projections**, it would have to be zero. Indeed each nonzero projection in the ideal lifts to trace-null projections with rank fraction tending zero, so every such projection has the same positive lower bound for at least one fixed generator commutator; no sequence of nonzero ones can be quasicentral. This is an exact conditional C*-ideal obstruction. Quasicentral approximate units of positive contractions always exist in suitable separable ideals, but approximate units of projections require extra hypotheses and are not available merely from HS expansion. For reducible blocks a per-irreducible version is necessary, since entire small irreducible summands may yield central trace-null projections relative to the total dimension.

### B. Actual finite matrices with norm-one trace-null positive contractions that are almost central

Choose escaping primes p_n, nontrivial irreducible representations ρ_n of SL₂(F_{p_n}), dimensions d_n→∞, and arbitrary unit vectors v_n. For a fixed finite symmetric generator set S₀ including identity, define
\[
V_{n,k}=\operatorname{span}\{\rho_n(w)v_n:|w|_{S_0}\le k\},
\]
let P_{n,k} be its orthogonal projection, and put P_{n,-1}=0. Choose integers L_n→∞ so that \(|S_0|^{L_n}/d_n\to0\), possible since d_n→∞. Set
\[
A_n=\frac1{L_n}\sum_{k=0}^{L_n-1}P_{n,k}.
\]
This is a positive contraction of **norm one** (v_n belongs to all these subspaces), rank at most \(|S_0|^{L_n}\), hence normalized trace tending to zero. In particular its scalar commutant projection E_n(A_n) tends to zero in operator norm.

For each s∈S₀,
\[
P_{n,k-1}\le \rho_n(s)P_{n,k}\rho_n(s)^*\le P_{n,k+1}
\]
by the two word-ball inclusions. Summing telescopically gives
\[
-\frac{P_{n,L_n-1}}{L_n}
\le \rho_n(s)A_n\rho_n(s)^*-A_n
\le \frac{P_{n,L_n}}{L_n}.
\]
Thus all generator commutation defects in operator norm are at most 1/L_n→0. The traceless matrices \(A_n-E_n(A_n)\) have norm tending to one yet are almost invariant in operator norm. Any fixed number of conjugation random-walk iterations, or any fixed finite H-conjugate average, leaves these particular operators asymptotically unchanged. This supplies an **explicit counterexample to the proposed dimension-free operator-norm mixing inference**, using the actual congruence representations with their uniform Hilbert–Schmidt gap. There is no contradiction to that gap: their normalized HS norm tends to zero.

One can even arrange asymptotic commutation with **every fixed rational g**: use increasing finite symmetric sets F_n exhausting G (include identity), choose p_n avoiding their denominators and sufficiently large that \(|F_n|^{L_n}/d_n\to0\) with L_n→∞, and use the same word-span construction with F_n. For any fixed g the telescoping estimate eventually applies. Thus the full matrix norm ultraproduct contains a nonzero positive trace-null contraction centralizing the entire rational group image, even though the corresponding projectional statement fails under expansion.

These A_n are operators in the **ambient matrix product**, not proved to belong to the rational-image C*-subalgebra; no H-central state on that subalgebra is constructed by them alone. Normalizing their traces to density matrices also does not yield small trace-norm conjugation defects (indeed the uniform state-mixing argument of §3 would forbid that). They show precisely why a σ-ideal central-positive-contraction argument, or Hilbert–Schmidt expander estimate alone, cannot eliminate the exotic tail. A projection/genuine invariant-state upgrade would be substantive additional information.
