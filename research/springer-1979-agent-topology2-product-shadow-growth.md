# Joint shadows, active-prime growth inequalities, and the missing lower growth

We use the mixed discrete setting H≤G_p×G_A, complementary density, and exact multiconformal probability μ from 83bcc46. Local exponents s_i satisfy t_i/2≤s_i≤t_i where t_i=log q_i. The base vertex tuple is o. For a rational h write d_i(h)=d(o_i,h_i o_i), an even nonnegative integer, and complementary denominator D_out(h)=∏_{q∉S}q^{d_q(h)/2}. Coordinates outside {p}∪(primes∉S), including the real place, are absent from this mixed boundary. This note proves shadow bounds with no conical recurrence assumption and explains the direction of the resulting growth inequality.

## 1. A projective product shadow lemma on any finite active set, without nonatomicity

Fix finite outside primes J and I={p}∪J. Let

    H_J = H ∩ (G_p × ∏_{q∈J}G_q × ∏_{q∉S∪J} K_q).

The projection of H_J to the finite product of active factors is discrete: if points approach identity in the active factors, the other coordinates lie in a compact product, so mixed discreteness forces a subsequence to be eventually constant (equivalently the intersection of H with any compact active neighborhood times the remaining compact product is finite). The joint projection to the J-factors is dense by complementary density and openness of the remaining integral constraint. Its inside-p action is non-elementary since H_J contains the Zariski-dense residual A. The marginal μ_I is exactly multiconformal under H_J: all outside-I factors of its covariance are one.

We first prove a uniform positive **avoidance of finitely many small backward caps**, even if some marginals are atomic. For each tuple η=(η_i) in the finite product of boundaries, the set U_η=∪_i{ξ:ξ_i=η_i} cannot have full μ_I-measure. Indeed otherwise the support of μ_I, which is H_J-invariant by its positive covariance, is contained in U_η. Take any ξ in the support. Choose h₀∈H_J moving ξ_q away from η_q for all q∈J, by joint complementary density. Choose an open subgroup of the relevant complementary compact opens preserving these finitely many avoidance conditions under left multiplication; its preimage in A is finite index and Zariski dense at p. Some a in that preimage moves (h₀ξ)_p away from η_p (otherwise all its elements, including identity, would fix η_p, contrary to Zariski density). Thus ah₀ξ lies outside U_η, a contradiction.

The function η↦μ_I(U_η) is upper semicontinuous: if tuples converge, every open neighborhood of the limiting finite union of coordinate point sets contains the corresponding nearby unions eventually, by compactness. The same compactness argument for shrinking cylinder caps shows that there is one finite integer R_J and c_J>0 such that the μ_I-measure of avoiding the union of arbitrary coordinate caps of depth R_J+1 is at least c_J. (Otherwise take convergent center tuples along a sequence of increasing depths; the limiting point union would have measure one or approach the compact maximum contradiction.)

For h∈H_J define its product shadow O_h by

    commonprefix(ξ_i,[o_i,h_i o_i]) ≥ d_i(h)−R_J  for every i∈I,

interpreting negative lower bounds as no condition. For a single factor, the common-prefix depths k before applying h⁻¹ and k' afterwards along the inverse orbit point satisfy k+k'=d by the Busemann cocycle. Thus h⁻¹O_h is exactly avoidance of the backward cap of depth R_J+1 in each coordinate where d_i>R_J. Its μ_I-mass is at least c_J. On O_h the Busemann height b_{ξ_i}(h_i o_i)=2k−d_i lies between d_i−2R_J and d_i. Covariance yields the shadow estimates

    **c_J exp(−Σ_{i∈I} s_i d_i) ≤ μ_I(O_h)
       ≤ exp(−Σ_{i∈I} s_i d_i + 2R_J Σ_{i∈I}s_i).**

This proof does not assume non-atomic marginals, geometric finiteness, divergence type, or conical recurrence. It uses only conformal covariance and the stated projections.

## 2. Finite-coordinate orbital growth upper bound and inside escape from spectral deficits

Fix a displacement shell vector (d_i) in I. For any boundary tuple ξ, if ξ belongs to O_h then each orbit vertex h_i o_i is within distance 2R_J of the vertex at depth d_i on its ray to ξ_i. The number of possible tuples is bounded by ∏_{i∈I}|Ball_i(2R_J)| independently of the shell. Each tuple comes from at most the order of the finite stabilizer H∩(K_p×K_A) many elements of H. Thus the shadows in the shell have uniformly bounded overlap. Summing the lower shadow bound and integrating gives

    **N_{H_J}((d_i)) ≤ C_J exp(Σ_{i∈I} s_i d_i).**

Here N counts group elements in the shell. In particular for any u_i>s_i in all these finitely many coordinates,

    Σ_{h∈H_J} exp(−Σ_{i∈I}u_i d_i(h)) < ∞

by geometric summation over the nonnegative even shell distances.

Complementary density supplies every outside vertex tuple of fixed shell (d_q)_{q∈J}, other outside coordinates base. There are exactly ∏_{q∈J,d_q>0}(q+1)q^{d_q−1} such tuples, at least exp(Σ_q t_q d_q), each corresponding to a distinct left-orbit coset H/A in these coordinates. Consequently the number of them admitting *any* representative with inside displacement ≤L is at most

    C'_J exp(s_p L + Σ_{q∈J}s_q d_q),

by summing the preceding shell bound over d_p≤L (s_p>0 gives geometric sum). Thus the fraction of outside tuples admitting such a representative is at most

    **C'_J exp(s_p L − Σ_{q∈J}(t_q−s_q)d_q).**

Any outside spectral deficit therefore forces a quantitative inside-p displacement cost for most complementary cosets. This is a conformal-geometric constraint, not an upper bound on that displacement; density of H in finite sets of local projections cannot prescribe p and the *whole* complementary coset simultaneously, since the mixed diagonal is discrete.

## 3. Under mere absolute continuity, uniform control across arbitrarily many active primes

Suppose now μ≪ν, the full visual product, with no uniform density bound required. The preceding shadow argument can be made uniform across arbitrarily many active primes, at subpolynomial multiplicity cost.

Given μ, choose δ>0 so that ν(E)<δ⇒μ(E)<1/2. For a complementary denominator bound T≥3, put Q=C_δ(log T)/log log(3T) with C_δ sufficiently large. For the inside p and active outside primes q≤Q, choose a fixed large integer R₀ making the sum of their depth-(R₀+1) visual cap masses over *all* such primes <δ/2 (the sum over all primes converges). At active primes q>Q use radius zero, so the backward forbidden cap has depth one and visual mass 1/(q+1). For an element with D_out≤T the number of its active outside primes >Q is ≤log T/log Q, since each such prime divides D_out. Their total depth-one cap mass is at most log T/(Q log Q)<δ/2 for suitably large C_δ (enlarge constants at small T). Thus the full union of forbidden caps has visual mass <δ and μ-mass <1/2, independently of the element and its active set. Inactive coordinates contribute no conditions and no covariance factors.

Use these variable radii to form product shadows as above. Every h with D_out≤T has

    μ(O_h) ≥ (1/2) exp(−s_p d_p−Σ_{q∉S}s_q d_q).

For a fixed displacement shell vector, multiplicity at radius-zero coordinates is at most one vertex (the ray prefix vertex is prescribed). The remaining multiplicity is bounded by the finite mixed stabilizer times the product of ball cardinalities of radius 2R₀ for inside p and primes q≤Q. This is exp(O(Q)): ball cardinality is ≤C q^(2R₀), and the elementary Chebyshev bound Σ_{q≤Q} log q=O(Q) follows by bounding prime products in (n,2n] by binomial coefficients and summing dyadically. Hence the shadow overlap cost is

    exp(O_μ(log T/log log(3T))) = T^{o(1)}.

We obtain the global, support-uniform inequality

    **N_H(d_p,(d_q)_{q∉S}) ≤ T^{o(1)}
           exp(s_p d_p+Σ_{q∉S}s_q d_q),  D_out≤T.**

In particular summing over complementary denominators d≤T (one shell vector per d) and inside displacement ≤L gives the bound

    T^{o(1)} exp(s_p L) Σ_{d≤T, supported outside S}
           ∏_{q^k||d} q^{2k s_q/log q}.

The analogous fraction of any fixed outside shell admitting inside displacement ≤L is bounded by T^{o(1)} exp(s_p L−Σ_q(t_q−s_q)d_q), uniformly even if arbitrarily many outside primes are active.

If all local exponents equal half the visual exponents, summing over the **combined included denominator** D=p^{d_p/2}D_out≤T gives

    # {h : p^{d_p(h)/2} D_out(h)≤T} ≤ T^{2+o(1)}.

This is a bound on the included finite denominator alone, without an archimedean height constraint. Since the total complementary coset count up to T grows as Θ(T³), almost all such cosets then need combined included denominator >T^{3/2−ε}, and thus inside-p denominator >T^{1/2−ε}. This sharpens the geometric escape requirement in the half-exponent AC branch, but does not conflict with any currently established approximation theorem. If the spectral exponents approach the full visual values, the bound correspondingly weakens toward the ambient cubic count.

Without μ≪ν, the uniform avoidance argument genuinely fails in general. The exact atomic conformal measures of 2bb34fe in a sparse rational NIU model have countable support. Choose enough heavy atoms to capture arbitrarily nearly all the mass, and at a distinct outside prime for each atom put a forbidden cap around its coordinate. The resulting finite union of coordinate caps captures almost all the measure even at arbitrarily deep cap radius. Thus finite-coordinate avoidance constants can tend to zero with the active prime set; no uniform lower bound follows just from a multiconformal equation or density of the projected groups.

## 4. Why no lower growth or conical recurrence follows from the measure

The estimates above are **upper** bounds on the weighted orbital count. They do not give any lower bound on the number of shadows returning to a typical product endpoint at increasing depths. In fact for a family of elements whose upper shadow masses are summable,

    Σ_h exp(−Σ_i s_i d_i(h)+2Σ_i s_i R_i)<∞,

Borel–Cantelli says μ-almost every endpoint belongs to only finitely many such shadows. Existence of the conformal probability is completely compatible with that conclusion.

There is an explicit exact obstruction to inferring even divergence of the joint Poincaré sum from the joint critical measure. In the sparse p-reserved rational free NIU model of 2bb34fe/6538fffb, choose expansion weights with δ_F(p)<(log p)/2. All its joint exponents are half visual and it has a joint critical probability **equivalent** to visual product, built from the orbit-sum ratio. But

    Σ_{h∈F} exp(−Σ_i s_i d_i(h))
       ≤ Σ_{h∈F} p^(−d_p(h)/2) < ∞

by its chosen sparse p-Schottky weighted word growth. This is a genuine rational faithful, mixed discrete, real+complement jointly dense NIU model with arbitrarily sparse orbit growth and an AC conformal critical measure. It lacks inside-p density and full Springer uniqueness, as previously emphasized. Thus neither existence nor AC of a joint critical measure gives lower Poincaré growth from those local hypotheses.

The known NIU height estimate O_H(T²) counts the archimedean-inclusive height ht(h)=max(D, max|A_ij|), h=A/D. Up to fixed norm constants this is D||h||∞, with D the full finite denominator. Since s_i≤log q_i, the mixed shadow exponent Σ_i s_i d_i is at most 2log D and hence at most 2log ht(h) (it may omit other supported primes as well as the real place). At all half exponents it is only log D on the included factors. Thus the O(T²) height estimate does not directly make the weighted critical Poincaré sum summable, nor does it force any lower count; arbitrarily large real height may be invisible in a fixed mixed finite shell.

For infinitely many coordinates under AC, the support-uniform upper bound gives a useful general convergence domain: if every included exponent u_i exceeds s_i by ε log q_i with a fixed ε>1/2, then summing over the single combined included denominator D (and the subpolynomial overlap factor) bounds the Poincaré sum by Σ_D D^(-2ε+o(1)), hence finite. For a fixed finite coordinate set any strictly positive excess in each exponent suffices by geometric summation (§2). This distinction is the elementary infinite-place cost: there are arbitrarily many denominator supports, not just finitely many shell-coordinate dimensions.

No simultaneous lower growth follows from finite-list weak approximation: one can prescribe finitely many local vertices, but uncontrolled remaining prime denominators and the real/inside height may grow without bound. In particular, density in finite coordinate subproducts is not density in the mixed restricted product (the latter diagonal is discrete). To force a contradiction one still needs a Springer-specific upper bound on the inside/real cost of realizing complementary tuples, or a nonescape/conical coverage implication from uniqueness. Neither has been established here.


## 5. A genuine lower bound from products of one-place residual subgroups

There is one elementary lower growth mechanism that does not presume simultaneous rational approximation. It too is compatible with the shadow upper bound.

For each included coordinate i (inside p or an outside prime), put

    A_i = H ∩ (G_i × ∏_{j≠i} K_j),

where the product ranges over the other included coordinates. This contains A at i=p, and is discrete in G_i: if its local i-component stays in a compact set, all other included components lie in compact opens, and mixed discreteness bounds the intersection. Write C=H∩∏ K_j for the finite full base stabilizer. The orbit A_i o_i is therefore finite on each local sphere, with point stabilizer C.

For finitely many distinct included coordinates i₁,...,i_m and prescribed even distances r_i, choose representatives a_i of the C-right cosets of A_i with local displacement r_i. Ordered multiplication gives distinct elements of H:

    (a_{i₁},...,a_{i_m}) ↦ a_{i₁} ... a_{i_m}.

Indeed in the i₁-coordinate all later factors are integral, so equality of two products implies equality of the first local orbit vertex, hence equality of the chosen C-coset representatives. Cancel and repeat. Moreover the product has local displacement exactly r_i at each selected i, because all other factors are integral and act by left/right base stabilizers at i, and displacement zero in every remaining included coordinate. Thus

    **N_H((r_i)) ≥ ∏_{selected i} | A_i o_i ∩ Sphere(o_i,r_i) |.**

For each i let δ_i be the local orbital critical exponent of A_i. Its local spectral exponent from the joint graph is exactly max(δ_i,t_i/2): for a local walk at the base double coset, the return probability is the return of the quotient A_i\T_i (all other local coordinates stay at base), and the diagonal spectral norm is the full operator norm by the irreducible commuting comparison in 83bcc46. The regular-tree Green formula then gives the stated exponent relation. In particular, when δ_i≥t_i/2, this lower axis count has limsup growth s_i=δ_i. For finitely many such selected coordinates, choose their shell-length sequences independently; the product lower bound saturates the sum of the local exponents in those limsup directions, consistent with the shadow upper bound of §2.

There is no assertion that every A_i is large: some may be trivial, virtually cyclic, or have δ_i<t_i/2. More importantly, the archimedean sizes of their elements and ordered products are not controlled by local displacement. Consequently this genuine simultaneous lower count does not by itself exceed the archimedean-inclusive NIU height bound O(T²), and supplies no contradictory lower exponent when arbitrarily many primes are activated. It identifies exactly which additional local orbital lower bounds and real-size estimates would be needed.
