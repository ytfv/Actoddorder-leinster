# Absolute continuity, conditional laws, and tail-escape obstruction for the joint critical measure

We use the jointly critical multiconformal probability μ of 83bcc46/2806961 on the product of inside-p end space B_p and complementary end space B_A=∏_{q∉S}B_q. For each local coordinate i let t_i=log q_i be the visual exponent and s_i∈[t_i/2,t_i] the joint critical spectral exponent, with s_i=t_i exactly when the local spectral radius is one. Write ν=∏ν_i for product visual probability and

    W_s(h,ξ)=∏_i exp(s_i b_{ξ_i}(h_i o_i)),   W_t(h,ξ)=∏_i exp(t_i b_{ξ_i}(h_i o_i)),

where only finitely many factors differ from one for each rational h. The conformal laws are h_*μ=W_s(h,·)μ and h_*ν=W_t(h,·)ν. H is mixed discrete but dense in each local factor and jointly dense in every finite set of local factors; it is not jointly dense in the full mixed product.

## 1. Bounded density would force every local spectral radius one

**Proposition.** If μ≪ν with essentially bounded density f=dμ/dν (no lower bound required), then all s_i=t_i.

For h∈H, probability normalization and the conformal law give

    1 = ∫ W_s(h,ξ) f(ξ) dν(ξ)
      ≤ ||f||∞ ∏_i ∫ exp(s_i b_{ξ_i}(h_i o_i)) dν_i(ξ_i).

Each local expectation is ≤1 by Jensen: its integrand is the visual Radon–Nikodym derivative raised to power s_i/t_i≤1. If s_i<t_i, this expectation tends to zero as d_i=d(o_i,h_i o_i)→∞. Indeed if k is the common prefix length of the path to h_i o_i and the visual ray, then b=2k−d_i and ν_i(k≥j)≤C q_i^(-j). Therefore

    ∫ exp(s_i b) dν_i ≤ C exp(−s_i d_i) Σ_{k=0}^{d_i} exp((2s_i−t_i)k),

which is O((d_i+1) exp(−min(s_i,t_i−s_i)d_i)) in the stated range. Dense local projection gives arbitrarily large d_i at any fixed i. The product bound would then tend to zero, a contradiction. This proves the proposition.

A further precise integrability threshold holds for the inside-p marginal. Because A is integral in every complementary factor, the p-marginal μ_p is exactly s_p-conformal for A, even without any independence assumption. Suppose s_p<t_p and μ_p has density f_p relative to ν_p. Its covariance reads

    f_p(a⁻¹x)/f_p(x) = exp((s_p−t_p)b_x(a o_p))

on the positive support (equivalently the multiplicative identity everywhere a.e.). Put α=t_p/(t_p−s_p)≥2. Then f_p^α ν_p is A-invariant, since the new Radon–Nikodym exponent is α(s_p−t_p)+t_p=0. If f_p∈L^α this gives a finite nonzero invariant probability after normalization. But the non-elementary A-action has no invariant probability on the local projective line: powers of a hyperbolic concentrate on its two endpoints, so invariance forces support there, and a second hyperbolic with disjoint fixed pair forces empty support. Hence f_p cannot belong to L^α. In particular a joint density f cannot belong to L^α either, by conditional Jensen for its marginal.

The same statement applies at any coordinate whose subgroup integral at all other coordinates is non-elementary there. Also when all exponents have common ratio s_i=κ t_i< t_i, the full joint density f cannot lie in L^{1/(1−κ)}: that power times ν would be H-invariant, and projection to a locally dense factor is impossible for finite mass. These are exact divergence-of-density-integrability conditions, not consequences of mere absolute continuity.

## 2. Conditional law rigidity when dependence is on finitely many complementary coordinates

Disintegrate μ over its complementary marginal β:

    μ(dx,dy)=κ_y(dx) β(dy),    κ_y∈Prob(B_p).

Define the continuous weighted projective action on local probabilities

    R_s(g)η = normalize[ K_{s_p}(g o_p,·)^(-1) g_*η ],

where normalize divides by positive total mass. The Busemann cocycle identity makes this an action, and joint continuity follows from compactness and uniform convergence of the local kernel on nearby group elements. Comparing conditional measures in the multiconformal identity yields

    **κ_{h_A y}=R_s(h_p) κ_y**  for β-a.e. y, for every h∈H.

Indeed the conditional measure at y of h_*μ is (h_p)_*κ_{h_A⁻¹ y}, while that of W_s(h)μ is K_{s_p}(h_p o_p,·)κ_y normalized; the complementary weight cancels in conditional normalization. β is H-quasi-invariant as a projection of μ, so the equivalent displayed form is valid.

**Theorem (finite-coordinate conditional rigidity).** Suppose κ_y depends, modulo β-null sets, on only a finite set J of complementary coordinates, i.e. κ_y=κ_J(y_J). Assume either (i) the J-marginal β_J is absolutely continuous relative to its visual product probability (in particular this holds if μ≪ν), or (ii) κ_J has a continuous version on the finite boundary product. Then μ is the full visual product and every local spectral radius is one.

Fix g∈G_p. By joint density at the finite set {p}∪J, choose h_n∈H with h_{n,p}→g and h_{n,J}→1. The conditional equivariance descends to β_J:

    κ_J(h_{n,J} y_J)=R_s(h_{n,p}) κ_J(y_J)  a.e.

Under (i), take a measurable version of κ_J on its β_J domain and extend arbitrarily on the visual complement (using the positive-density support to obtain a visual-measurable version). Lusin's theorem with respect to visual product probability gives κ_J(h_{n,J} y_J)→κ_J(y_J) in visual probability: local near-identity actions converge uniformly on the compact boundary and their Radon–Nikodym derivatives relative to visual measure tend uniformly to one. Absolute continuity then gives convergence in β_J-probability. Under (ii) the same convergence follows uniformly by continuity. The right side converges uniformly as a function of κ_J(y_J) to R_s(g) κ_J(y_J), by compactness of the probability space and continuity of the action. Thus κ_J(y_J) is fixed by R_s(g) a.e. Taking g in a countable dense local subset and using continuity shows the conditional law fixed by all G_p a.e.

A fixed probability for this full local weighted action is unique if it exists: for the compact stabilizer K_p the weight equals one, so K_p invariance forces the visual probability ν_p. Its covariance under arbitrary g then forces s_p=t_p, because a nonconstant Busemann kernel with exponent difference cannot be absorbed in scalar normalization (move the base vertex and compare the distinct cylinder values). Therefore κ_y=ν_p a.e., independent of y. The joint measure factors μ=ν_p×β. The normalized complementary covariance of β extends by dense complementary projection to all G_A (kernel varies continuously with g; only finitely many nonintegral coordinates in a restricted-product neighborhood). Its compact open acts unweighted and transitively on the product boundary, forcing β=ν_A. Testing one complementary coordinate at a time gives every s_q=t_q. This proves the theorem.

A corresponding statement holds for a single outside coordinate conditioned on the rest: finite-coordinate dependence in the remaining factors with absolute continuity of that finite marginal, or a continuous conditional version, forces that local conditional law to be visual and independent, hence its local radius one. To force *all* radii by this particular argument, use the inside-p/full-complement split where density of the entire complementary projection is known.

### Why measurable approximation by finite-coordinate functions does not remove the hypothesis

Every measurable κ is approximable in probability by finite-coordinate functions, but the sequence h_n approximating g in the p-factor and identity on ever larger finite outside sets must escape in the *full* complementary restricted product. Otherwise a compact subsequence would converge there to identity (each coordinate does), so the mixed pairs would converge to (g,1), contradicting mixed discreteness and faithful complementary projection for nonidentity g. Thus one cannot use joint density in the full product, which is in fact absent.

This escape causes a quantitative lack of uniform absolute continuity. For visual complementary ν_A and g_A∈G_A, their Hellinger affinity is

    ∫ sqrt(d(g_A)_*ν_A/dν_A) dν_A
      = ∏_q ∫ K_{t_q/2}(g_q o_q,ξ_q) dν_q(ξ_q).

For local displacement d this factor is ≤min(1,(d+1)q^(−d/2)) by the common-prefix estimate above (an absolute constant would also suffice). As g_A escapes every compact, either a bounded-prime coordinate has unbounded displacement or a nonintegral coordinate occurs at a prime tending to infinity. In the latter case type-preserving displacement d≥2 gives factor ≤3/q for large q, so in both cases the product tends to zero. More formally, bounds on displacement at a finite set of primes and integrality outside give compact subsets, and the preceding estimates bound the product uniformly small outside sufficiently large such a compact.

Let E_n be the set where d(g_{n,A})_*ν_A/dν_A>1. The preceding affinity bound gives ν_A(E_n)→0 and (g_{n,A})_*ν_A(E_n)→1 (on E_n, 1≤sqrt density; on its complement density≤sqrt density). For any β≪ν_A, absolute continuity applied to E_n and their preimages gives β(E_n)→0 but (g_{n,A})_*β(E_n)→1. Thus this family of translates is *not* uniformly absolutely continuous relative to β. Tail errors of a finite-coordinate approximation can be magnified to full mass by exactly the escaping transformations needed in the argument. This is the precise obstruction to passing from exact finite-coordinate dependence to general measurable dependence by martingale approximation. No local-density argument removes it automatically.

## 3. Absolute continuity alone and atomic marginals both occur in a fixed sparse rational NIU model

This provides explicit limitations, not a Springer counterexample.

Use the p-reserved fixed rational free group F from c09e287 and 6538fffb, with weights chosen sufficiently large that

    Σ_{h∈F}(1+d_p(o,h o)) p^(−d_p(o,h o)/2) <∞.

The all-word p-expansion estimate gives this by a geometric weighted word sum (choose 2Σ p^(−L_i/2)<1, then absorb the linear distance factor into p^(−d/4)). F is p-discrete with F∩K_p=1, jointly dense real and at every complementary prime, and NIU. Its residual A=F∩K_A contains infinitely many free generators as previously proved. The inside-p spectral radius is the tree threshold because A is sparse sub-half exponent. The complementary suspension base has D=F∩K_p=1, hence is the full complementary product, giving every local outside radius its respective tree threshold as well. Thus the **joint critical exponents in this model are s_i=t_i/2 at every place** (the existence/identification of the joint corner uses density only in the complementary factor and p-graph quotient, not dense p-projection; equivalently the graph Hecke operators on the A\T_p part of the suspension have the same complementary norms because the complementary projection suspension for F may have infinitely many p-vertex orbits, but the following directly constructs the half-exponent conformal measure and hence the positive joint eigenfunction, which together with the regular-tree lower bounds forces each spectral threshold not larger than that eigenvalue by the positive superharmonic inequality).

In particular one may bypass any norm identification in the nondense p-projection model: a positive joint eigenfunction of the lifted mixed kernel at these threshold eigenvalues, constructed below, bounds return probabilities at those eigenvalues by the usual Doob transform inequality, and the universal tree-return lower bounds give equality of the individual convergence norms on the relevant mixed graph components.

With these half exponents, W_t(h,ξ)=W_s(h,ξ)^2 exactly. Put

    S_s(ξ)=Σ_{h∈F} W_s(h,ξ),    S_t(ξ)=Σ_{h∈F} W_t(h,ξ).

Independence of visual factors and Jensen at all complementary coordinates give

    ∫ W_s(h,ξ) dν(ξ)
       ≤ ∫ K_{t_p/2}(h_p o_p,ξ_p) dν_p
       ≤ C(1+d_p(o,h o)) p^(−d_p(o,h o)/2).

Hence S_s is integrable and finite a.e. by the sparse weighted sum. Since S_t is the sum of the squares of the same terms, S_t≤S_s² and it too is finite a.e. Both are strictly positive (identity term 1). Define

    f(ξ)=S_t(ξ)/S_s(ξ),    μ_ac = (f/∫f dν) ν.

The density is positive a.e. and f≤S_s is integrable. The cocycle identity gives exactly

    S_s(h⁻¹ξ)=S_s(ξ)/W_s(h,ξ),
    S_t(h⁻¹ξ)=S_t(ξ)/W_t(h,ξ),

by reindexing the orbit sums. Thus f(h⁻¹ξ)/f(ξ)=W_s(h,ξ)/W_t(h,ξ), and visual covariance implies h_* μ_ac=W_s(h,·) μ_ac. This is an **exact joint half-exponent conformal probability equivalent to full visual product**, with nonatomic marginals, in a rational NIU fixed-group mixed-discrete model. Its associated positive separately harmonic eigenfunction is the integral of the product Martin kernels, so it realizes the joint critical eigenvalues just described. In this model every local critical radius is strictly below one, yet absolute continuity holds. The density is necessarily unbounded and not L² by §1 (the common ratio κ=1/2 power obstruction; F is non-elementary at the reserved p).

The same orbit-sum construction for A alone in any sparse residual p-tree branch with the weighted critical sum finite gives a critical p-boundary probability equivalent to the local visual measure, showing why absolute continuity of a single residual marginal does not imply full exponent by itself.

There are also exact atomic critical measures in the *same* fixed F model. For any ξ with S_s(ξ)<∞ set

    μ_ξ = S_s(ξ)^(-1) Σ_{h∈F} W_s(h,ξ) δ_{h⁻¹ξ}.

The cocycle and reindexing give the same joint conformal law. These probabilities have countable support and all their local marginals are atomic. Distinct product F-orbits give disjoint atomic supports; the full visual-measure set of eligible ξ is nonatomic and F countable, so continuum different such measures exist.

This model has NIU, genuine rational faithfulness, p-discreteness and sparse infinite-rank residual, mixed discreteness, and dense real+complement projection, but lacks dense *inside-p projection* and full Springer uniqueness/no finite quotients. It therefore refutes the general inference from absolute continuity, nonatomicity, or mere mixed properness to full exponent, not a possible inference that crucially uses those missing Springer properties.

## 4. General restrictions on atoms

If a joint conformal measure has an atom at ξ=(ξ_i), then any h fixing the entire tuple must have W_s(h,ξ)=1. In translation-length terms, for split hyperbolic components the Busemann value at their two fixed endpoints is ± their translation length in tree edges, whereas an elliptic component fixing an endpoint has zero Busemann value. Thus all tuple stabilizers satisfy the exact signed weighted length balance

    Σ_i s_i b_{ξ_i}(h_i o_i)=0.

For the p-marginal, the exact A-conformal law in §1 implies in particular that an atom cannot be fixed by any p-hyperbolic element of A (its multiplier would be e^(±s_pℓ_p)≠1). A torsion-free finite-index subgroup of the p-discrete A has only hyperbolic nonidentity elements, so p-marginal atoms have trivial stabilizer in that subgroup. Their free orbit weights must be summable, consistent with the sparse example. These constraints do not force nonatomicity: countable summable orbits remain a genuine possibility.

## Remaining targets

The strongest new sufficient statements are bounded density, finite tensor rank (previous note), or finite-coordinate conditional dependence with absolutely continuous finite marginal / continuous version, each forcing all local radii to be one. A nontrivial spectral gap therefore forces unbounded density (if any) and genuinely infinite-coordinate conditional dependence in every ac joint critical measure. The mixed-discrete escape-tail phenomenon shows why ordinary measurable approximation cannot substitute for exact finite dependence. No implication from Springer uniqueness to these boundedness, factorization, or finite-dependence properties is known, and all-radii-one still permits critical transience. No proof or disproof of the original conjecture is asserted.


## 5. Finite-atomic inside conditional laws force singular complementary marginal

There is a separate rigidity result not requiring finite-coordinate dependence or absolute continuity of the whole joint measure. It uses the mixed inside-p discreteness and the *ordinary* action on supports, rather than the weighted action on conditional multiplicities.

**Theorem.** On the absolutely continuous part of the complementary marginal β relative to visual ν_A, the conditional κ_y on B_p cannot have a finite nonzero number of atoms. Thus almost every such conditional is either atomless or has infinitely many atoms. In particular if κ_y has finite support β-a.e., then β must be singular to ν_A.

First prove an ordinary cross-local kernel obstruction in this mixed setting. There is no measurable H-equivariant kernel

    η:B_A → Prob(B_p),   η(h_A y)=(h_p)_*η(y),

for any H-quasi-invariant probability β≪ν_A on its domain. The domain may be an invariant measurable subset, with η extended arbitrarily elsewhere for Lusin's theorem.

Choose h_n∈A with h_{n,A}→1 in K_A and unbounded inside-p Cartan length. Such a sequence exists because shrinking open subgroups of K_A intersect A in finite-index infinite subgroups; A is inside-p discrete, so each such subgroup is p-unbounded. As before K_A preserves visual ν_A, and Lusin's theorem gives η(h_{n,A} y)→η(y) in ν_A-probability, hence β-probability. Integrate continuous test functions against the kernels and β. Equivariance gives

    (h_{n,p})_* m → m weakly,   m=∫η(y)dβ(y).

No invariance of β is required in this averaging step: convergence holds on the same integration variable y.

An unbounded p-Cartan subsequence has attractor α and repeller γ, with convergence to α uniformly on compact subsets of the complement of γ. (Use the local compact Cartan factors and a diagonal scaling tending to infinity.) The weak convergence just obtained therefore gives

    m({α}) + m({γ}) ≥ 1,

by testing continuous functions supported in shrinking neighborhoods of α and using convergence off γ and Fatou. Apply the same argument to hh_nh⁻¹ for every fixed h∈H: its complementary component still tends to identity and eventually lies in K_A; p-attractor/repeller become h_pα,h_pγ. Hence the displayed inequality holds for all these translated pairs. Only finitely many atoms of m have mass ≥1/3, and dense local H_p can move both endpoints outside this finite set (the excluded point conditions are closed with empty interior in the local projective group). The resulting mass sum is <2/3, contradiction.

Now the weighted projective action R_s(g) on κ in §2 is ordinary pushforward followed by multiplication by a positive continuous weight and normalization. It preserves the atom set as a set, up to the projective point action, and therefore the number of atoms. On any invariant measurable region E where the number N(y) of atoms is finite and nonzero, define η(y) to be the uniform probability on these atoms. This is measurable: writing a(y,x)=κ_y({x}) (jointly measurable via shrinking metric neighborhoods), N(y)=∫1_{a>0}a⁻¹ dκ_y(x) counts the atoms, and for a test set C the same integral restricted to C and divided by N(y) gives η_y(C). Since weighting does not change atoms, η is *ordinarily* H-equivariant under pushforward, despite κ only being weighted-equivariant.

If β has a nonzero absolutely continuous component on E, normalize that restricted component to a probability. It is H-quasi-invariant: both β and ν_A are quasi-invariant, their Lebesgue AC/singular decomposition is respected by H, and E is invariant modulo null sets by the cardinality property. The ordinary-kernel obstruction applies and contradicts the existence of η. This proves the theorem.

This leaves truly diffuse or infinitely atomic conditional laws possible. In particular it does not imply absolute continuity of the joint measure when both marginals happen to be nonatomic. It does establish a precise singularity criterion for finite-atomic conditional data without any factorization assumption. The exact finite-coordinate rigidity of §2 and the bounded-density obstruction of §1 remain different, complementary constraints.


## 6. Full-support conditional rigidity on the AC complementary part

The previous ordinary-kernel argument has a stronger support-space consequence. Let C_y=supp κ_y, a nonempty closed subset of compact B_p. This is a measurable map to the compact hyperspace of nonempty closed subsets with its Hausdorff topology (whether C_y meets an open set is determined by whether κ_y assigns it positive mass). The weighted action does not change support except by the ordinary projective point action, so C_{h_A y}=h_p C_y.

Suppose β≪ν_A, and let σ be the law of C_y. For the complement-small p-unbounded sequence of §5, Lusin and source equivariance give (h_{n,p})_*σ→σ weakly, now on the compact hyperspace. If α,γ are the subsequence attractor and repeller, any closed C not containing γ is compactly separated from γ. Uniform convergence of h_{n,p} away from γ gives h_{n,p} C→{α} in Hausdorff distance. Testing continuous functions in shrinking neighborhoods of the singleton {α} in the hyperspace and using Fatou therefore gives

    σ({ {α} }) ≥ σ({ C : γ∉C }).

The left side is zero, since singleton support would be a conditional law with exactly one atom, ruled out by §5. Thus γ belongs to C_y almost surely. For each h∈H run the same argument on hh_nh⁻¹, whose complementary projection still tends to identity and whose repeller is h_pγ. Countability and dense local projection give that C_y contains a countable dense subset almost surely. As C_y is closed, **C_y=B_p for β-a.e. y**.

As before, if β is not globally AC, apply to its AC component. Hence any region of proper closed inside support lies in the singular complementary component. In particular a finite-coordinate support restriction cannot survive an AC complementary marginal. Full support does not imply atomlessness or equivalence of the conditional measures to visual probability.

## 7. Continuous conditional densities force the full visual product, without finite-coordinate dependence

This is an analytic regularity alternative to the exact finite-coordinate theorem of §2.

**Theorem.** Assume β≪ν_A and for β-a.e. y the inside conditional κ_y has a continuous density k_y on B_p relative to ν_p. Then μ=ν_p×ν_A and every spectral radius equals one. No finite-coordinate dependence, uniform positive lower bound, or continuity in y is assumed.

We prove the needed local asymptotic of the projective weighted action. Put t=log p and a=t−s_p∈[0,t/2]. For a local g and κ=kν_p, the probability R_{s_p}(g)κ has density proportional to

    k(g⁻¹x) exp(a b_x(g o))

with respect to ν_p, by visual covariance. Let g_n be a Cartan subsequence with d_n=d(o,g_n o)→∞, attracting direction α=lim g_n o and repelling direction γ=lim g_n⁻¹ o. Let k_n(x) be the common prefix length of [o,g_n o] and the ray to x. The Busemann value is 2k_n(x)−d_n. For x≠α, k_n(x) eventually equals the common-prefix length k_α(x) with the ray to α. Also g_n⁻¹ x→γ off α.

Fix any continuous density k satisfying k(γ)>0. If 0≤a<t/2, after multiplying the unnormalized density by e^(a d_n) (which does not change normalized probabilities) it becomes

    k(g_n⁻¹x) exp(2a k_n(x)).

These densities converge pointwise off α to k(γ)exp(2a k_α(x)), and are uniformly integrable: the tail of the k_n-prefix distribution gives the bound C||k||∞ Σ_{j≥L}exp((2a−t)j) for the integral over k_n≥L, tending to zero uniformly in n. Thus they converge in L¹, and normalize to the probability η_{a,α} whose density is proportional to exp(2a k_α(x)). The scalar k(γ) cancels. For a=0 the limit is ν_p; if a>0, different α give different probabilities, as seen from their densities on shrinking cylinders about α and a distinct α'.

If a=t/2, the scaled densities instead have mass growing at least linearly in d_n. Choose a cylinder of depth C about γ where k≥c>0 by continuity. For n sufficiently large, every x with k_n(x)≤d_n−C (increase C by one if needed) has g_n⁻¹x in that cylinder: the common prefix length of g_n⁻¹x with [o,g_n⁻¹o] is d_n−k_n(x), by the Busemann cocycle. On each such prefix level j, the visual mass is comparable to p^(−j), while the exponential factor exp(2a j) equals p^j. The total scaled integral is therefore ≥c'(d_n−C). Outside any fixed cylinder about α the scaled integral is bounded (only finitely many prefix levels occur there for all large n). After normalization the measures converge weakly to δ_α. This is the universal limit η_{a,α} in the endpoint case, again different for different α.

Return to the disintegration. As in §5 choose h_n∈A, complement→1 and inside-p unbounded, and a Cartan subsequence with directions α,γ. For β-a.e. y with k_y(γ)>0, the preceding local asymptotic gives

    R_s(h_{n,p})κ_y → η_{a,α}.

The condition k_y(γ)>0 is measurable: evaluate the continuous density at γ by the limit of conditional-mass/visual-mass ratios on shrinking γ-cylinders. No uniformity over y is required. Meanwhile Lusin on the AC complementary source gives κ_{h_n,A y}→κ_y in β-probability; conditional equivariance identifies the left side with the weighted action. On the qualifying region, the pointwise limit then forces κ_y=η_{a,α} a.e.

Run the same proof for every conjugate hh_nh⁻¹, with pair h_pα,h_pγ, and use countability of H to discard one common null set. For each remaining y, the continuous nonnegative density k_y is positive on some nonempty open set (its integral is one; §6 moreover supplies full support). By local density and transitivity on ordered distinct projective pairs, there are two h∈H sending γ into that positive set while sending α to distinct points. Both corresponding identities hold at y. If a>0 the universal limit measures for those distinct attractors differ, contradiction. Therefore a=0, i.e. s_p=t_p. In that case choose just one qualifying conjugate; its universal limit is ν_p, so κ_y=ν_p for β-a.e. y. The measure factors across the inside-p / complementary split, and §2's final normalized-covariance argument forces β=ν_A and all complementary exponents full as well.

Thus AC of the complementary marginal together with continuous conditional inside densities is sufficient even for genuinely infinite-coordinate conditional dependence. It is much stronger than mere global AC, which only supplies measurable local densities and need not provide their values or regularity at the Cartan repellers. The explicit sparse half-exponent AC model of §3 (lacking the requisite Springer density conditions) also illustrates why measurable densities can behave quite differently from this regular case.
