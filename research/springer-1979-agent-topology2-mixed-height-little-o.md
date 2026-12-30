# Mixed real/p-adic discreteness: subquadratic height under third-place density

**Theorem.** Let H≤SL2(Q) be diagonally discrete in G∞×G_p, with dense projections to both groups, and suppose there is a distinct finite prime q for which H is jointly dense in G_p×G_q. Then
```
# {h∈H : max(1,||h||∞) ||h||_p ≤ T} = o(T²).
```
In particular the rational height count is o(T²), since the full denominator includes ||h||_p. This applies to a hypothetical mixed-discrete Springer H with full finite-adelic density. NIU itself is not needed, but the third-place density is essential to the proof (the lattice SL2(Z[1/p]) is a counterexample without it).

## 1. A real-discrete commensurated subgroup has convergent critical series

Pass to projective groups where necessary (finite central factors have no effect on convergence/counting). Let A={h∈H:h_p∈K_p}, K_p=SL2(Z_p). Mixed discreteness and compactness of K_p imply A has discrete real image: if distinct a_n have real image converging to 1, extract a convergent p-subsequence, contradicting discreteness by taking differences. A is commensurated by H: the compact opens K_p and h_p K_p h_p^-1 have finite mutual indices in their intersection, and pullback preserves this. A projects densely to G_q, since H is jointly dense in G_p×G_q and K_p is open. Thus A and every finite-index subgroup have nonelementary q-adic action. In particular A is Zariski dense as a rational subgroup. H has dense real and q images.

We claim
```
Σ_{a∈A} max(1,||a||∞)^(-2) < ∞.            (1)
```
Suppose otherwise. Choose o∈H² with trivial projective A-stabilizer (exclude countably many fixed point sets); the orbit Ao is uniformly separated by real discreteness. The H² Green kernel is a constant times log coth(dist/2), asymptotic to a positive constant times exp(-dist) at infinity. The distance dist(o,a o) differs from twice log max(1,||a||∞) by a bounded additive constant. For a compact small ball around the quotient of o, lift occupation time of Brownian motion on A\H² to H² and sum over disjoint translates of the ball. The resulting occupation integral diverges by the Green estimate and the hypothesized divergent series. For this irreducible elliptic diffusion, infinite compact-ball Green occupation is equivalent to recurrence (the transient Green kernel is locally integrable); the quotient may be an orbifold, handled by its locally finite isometric covering. Equivalently this is the usual Green-kernel periodization criterion for recurrence. Hence every fixed small neighborhood of Ao is recurrent, and visited infinitely often. Brownian motion on H² converges to its visual boundary with full-support Lebesgue law, so the closed limit set of Ao is the whole circle.

Apply the equivariant Lyons–Sullivan discretization for a separated recurrent orbit (Ballmann–Ledrappier, *Discretization of positive harmonic functions on Riemannian manifolds and Martin boundary*, 1996, main theorem and its orbit paragraph: https://smf.emath.fr/publications/discretization-positive-harmonic-functions-riemannian-manifolds-and-martin-boundary ; full-support invariant LS construction also in Ballmann–Polymerakis, arXiv:1906.11716). It gives a generating random walk μ on A with visual circle and visual measure ν at o as its Poisson boundary. Here the isomorphism of bounded harmonic functions is by restriction to Ao and Brownian Poisson extension; the full circle occurs because the limit set is full. The orbit has trivial stabilizer in the projective group by our choice of o, so no torsionfree or finite generation assumption is needed.

The q-adic action is nonelementary. By Maher–Tiozzo, *Random walks on weakly hyperbolic groups*, arXiv:1410.4173, Thm 1.1 (boundary convergence and unique nonatomic stationary hitting measure, without moment hypothesis), the μ-random walk converges to a point of P¹(Q_q), with hitting law m. Its endpoint is a Poisson-boundary factor, hence an A-equivariant measurable map φ:S¹→P¹(Q_q), with φ_*ν=m. Explicitly, for any continuous target test f, the bounded harmonic function a↦∫f(a_q y)dm(y) has a Poisson-boundary realization on S¹; along walk paths it converges to f of the q-endpoint by conditional expectation. A countable separating family realizes the endpoint simultaneously. No entropy, moment or rate-of-escape assumption is used.

**Uniqueness on finite-index cores.** For every B≤A of finite index, stop the same μ-walk at successive returns to B. The chain on the finite left-coset set B\A is irreducible, so these stopping times are a.s. finite, and the induced law μ_B on B is generating. Its Poisson boundary is the same S¹,ν: a bounded μ_B-harmonic function extends to a bounded μ-harmonic function by expected value at the first hit of B; restriction and extension are inverses by optional stopping, and ν is μ_B-stationary by optional stopping of the boundary Poisson kernels (or equivalently the standard finite-index induction of Poisson boundaries). The q-endpoint is unchanged under the subsequence of returns, so its unique μ_B-stationary law is m. If ψ is a B-equivariant measurable map from the circle to the q-boundary, ψ_*ν is μ_B-stationary, hence m. For every continuous f, the Poisson functions of f∘ψ and f∘φ on B both take at b the value ∫f(b_q y)dm(y). Injectivity of the Poisson realization for the induced walk gives equality ν-a.e.; separating tests give ψ=φ. This compares maps using one induced law per core, not incompatible stationary laws.

For any h∈H use B=A∩h^-1Ah. The map ψ_h(ξ)=h_q^-1 φ(h∞ ξ) is B-equivariant; visual measure class is preserved by the real Möbius action. The proved uniqueness gives ψ_h=φ a.e. Hence φ is H-equivariant (H countable).

If h_n→1 in the real projective group, the real actions on S¹ converge uniformly to identity and their visual Radon–Nikodym derivatives tend uniformly to one. By Lusin's theorem φ(h_n ξ)→φ(ξ) in ν-probability. Equivariance implies h_{n,q} y→y in m-probability. Because m is nonatomic, this forces h_{n,q}→1 projectively: an unbounded subsequence contracts off one exceptional point after taking compact Cartan subsequences, and a bounded subsequence with nonidentity limit would fix at most two points. Thus the inclusion H_real→PSL2(Q_q) is continuous, extends by density/completeness to PSL2(R), and is trivial since the source is connected and target totally disconnected. This contradicts dense q image. The contradiction proves (1).

**Why q must differ from p.** A is p-bounded by definition. The proof would fail at the nonelementary endpoint theorem if the destination were p. Full finite-adelic density supplies the distinct q; mere mixed pair density does not. In particular this argument does not assert recurrence is impossible for SL2(Z) in its SL2(Z[1/p]) lattice commensurator.

## 2. Infinite volume and no factor-invariants

Let X=H\(G_p×G∞) with invariant quotient measure. Because H_p is dense, G_p=H_p K_p. The quotient X/K_p identifies with A\G∞, with Haar quotient measures proportional by Haar normalization of K_p. By (1), A has infinite real covolume: finite-area hyperbolic quotient is Brownian recurrent, so the same Green criterion would force divergence (alternatively use the recurrence argument directly). Therefore X has infinite volume.

There are no G_p-invariant vectors in L²(X). Lifting to the group product gives functions depending only on the real coordinate, invariant under left translations by H∞, hence by its dense closure. They are constant a.e., and an L² constant on infinite-volume X must be zero. The same reasoning gives no G∞ invariants, though only the p assertion is used below. Howe–Moore for the simple local factor G_p implies weak vanishing of matrix coefficients as g_p→∞, with the other test vectors fixed.

## 3. Smoothing and summable real radial absolute coefficient

Let φ(g_p,g∞)=1_{K_p}(g_p) φ∞(g∞), where φ∞ is nonnegative nonzero continuous compactly supported and bi-K∞-invariant (K∞=SO2). Its periodization F on X is in L² by mixed discreteness and is right K_p×K∞ invariant. Define c(z)=<R(z)F,F>≥0. Unfolding yields
```
c(z)=Σ_{h∈H} ∫ φ(y) φ(h y z)dy.
```
For fixed h the term has full z integral (∫φ)² and is supported in (supp φ)^-1 h^-1(supp φ). Thus integration over a compactly enlarged product-norm ball majorizes (∫φ)² times the H count in the original ball.

Let T∞(n) be convolution by normalized Haar measure of the real max-operator-norm ball of radius e^n (n≥1). Operator norm and entry norm differ by fixed factors; operator norm balls are K∞-biinvariant. Set c∞(n)=<T∞(n)F,F>≥0. At p-identity, unfolding includes only h∈A, since p support is K_p. For each a∈A, its full integral over the real variable is at most a fixed constant, and there is no contribution in the real ball e^n unless log max(1,||a||∞)≤n+C. The ball volume is comparable to e^{2n}. Summing the normalized integrals over n yields
```
Σ_n c∞(n) ≤ C Σ_{a∈A} max(1,||a||∞)^(-2) < ∞.       (2)
```

We need a stronger uniform bound with the p factor varying. On the K∞-fixed Hilbert space, real radial averaging acts by the spherical spectral calculus. The unitary spherical dual of SL2(R) consists of the principal series (imaginary parameter), complementary series (real parameter between 0 and 1), and trivial representation. The complementary/trivial spherical functions are nonnegative, as seen in their positive Poisson-kernel integral formula. For principal series, the integral formula gives |φ_it(r)|≤φ_0(r)≤C(1+r)e^{-r/2} for hyperbolic displacement r; this elementary estimate follows by splitting the angular integral around its unique near-singular angle, or the standard Harish-Chandra spherical function estimate. Since volume density is sinh r and real ball parameter r≈2n, the principal-series eigenvalue of T∞(n) has absolute value ≤C(1+n)e^{-n}, uniformly in its spectral parameter. Thus negative spectral values of T∞(n) have magnitude at most C(1+n)e^{-n}. T∞(n) is selfadjoint by inversion symmetry. By functional calculus and (2),
```
b(n):=<|T∞(n)|F,F>
 ≤ c∞(n)+2C(1+n)e^{-n} ||F||²,
Σ_n b(n)<∞.                                         (3)
```
This uses only the standard spherical dual, not spectral gap. All other-factor averages commute with T∞(n), its sign and absolute value. If S is a p-factor averaging contraction, the polar decomposition and Cauchy–Schwarz give
```
|<S T∞(n)F,F>| ≤ || |T∞(n)|^(1/2)F ||²=b(n).
```
For instance transfer |T∞|^(1/2) to each side and use the contraction S sign(T∞).

## 4. Product shells and the little-o conclusion

Let T_p(k) be normalized Haar averaging over the p norm ball p^k. It is a contraction. Howe–Moore and absence of p invariants imply T_p(k)→0 weakly as k→∞: fixed compact sets have negligible normalized mass, and coefficients vanish outside sufficiently large compacts. Therefore for fixed n,
```
a(k,n):=<T_p(k) T∞(n)F,F> ≥0,    a(k,n)≤b(n),
a(k,n)→0 as k→∞.                                    (4)
```
The nonnegative mixed coefficient integral over the product-norm ball T, enlarged by fixed compact supports as in §3, may be partitioned by p Cartan shell ||g_p||_p=p^k. Bounding each shell by the full p ball p^k and using the enlarged real ball e^{n_k}, where n_k=max(1,ceil(log(C T)−k log p)), yields a sum bounded by
```
C' T² Σ_{0≤k≤log_p(C T)} a(k,n_k).
```
Indeed each rectangle's Haar product volume is O(p^{2k} e^{2n_k})=O(T²). The number of k with any single n_k is bounded uniformly by a constant depending on p only. By (3), the tail n_k>N in the displayed sum is at most a fixed multiple of Σ_{n>N} b(n), arbitrarily small uniformly in T. For each of finitely many n≤N, k tends to infinity as T→∞, so (4) sends the remaining sum to zero. The integral is o(T²), and the smoothing bound proves the theorem.

This avoids the invalid inference o(T² log T)⇒o(T²): ordinary mixed Howe–Moore only gives vanishing per factor or shell, with logarithmically many shells. The new input is absolute summability of a radial coefficient, furnished by commensurated A's third-place recurrence obstruction and real spherical calculus. No claim of a full Springer proof is made. Actual H need not be discrete in the particular mixed pair; even the sharpened height count still requires an independent short-representative lower bound to force a unipotent.
