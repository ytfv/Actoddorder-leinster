# Higher mixed support: exact logarithmic bound and spectral obstruction

Let J consist of m≥2 distinct places (at most one real), G_J=∏_{v∈J}SL2(Q_v), and let H be a rational subgroup diagonally discrete in G_J, with dense individual projections. For each factor let r_v(g) be its symmetric-space or tree displacement from the standard point, and h_v=1 for real, log p for a finite prime p. Write N_v(g)=exp(h_v r_v(g)/2); thus N_v is the real Euclidean operator norm or p-adic max-entry norm. Define the product-norm height
```
M_J(g)=∏_{v∈J}N_v(g).
```
Haar volume of a factor displacement ball of radius R is comparable to exp(h_v R) at large R. Unconditional packing gives O(T²(log T)^(m−1)) for discrete H.

## 1. Minimal discrete support and slice qualifications

In projective groups, a closed subgroup L of a product of these factors with dense individual projections is either discrete or contains a whole factor. If L has nontrivial identity component, it lies in the real factor and its closure there is normalized by the dense projection of L; simplicity gives the real factor. Otherwise L is totally disconnected. Choose a compact open subgroup using van Dantzig; its real projection is a compact profinite subgroup of PSL2(R), hence finite, so kill it by passage to an open subgroup. Restrict further into a product of compact open pro-p subgroups in each finite factor. Any closed subgroup of such a product splits into the product of its projections by isolating one prime coordinate via CRT powers (powers congruent 1 modulo p_i^k, 0 modulo the other prime powers; cyclic pro-p subgroups make these converge). If L is nondiscrete, some isolated factor subgroup is nontrivial. The corresponding L∩G_i is closed normal under the dense i-projection and thus normal in simple G_i, hence full. Remove the whole factor and repeat.

Consequently, if J is minimal under inclusion among nonempty discrete projection supports, every proper subproduct projection is dense: otherwise split off factors as above until some nonempty discrete residual subproduct remains, contrary to minimality. This argument is projective; finite centers do not affect density issues needed for the corresponding projective homogeneous-space analysis.

Choose i∈J such that every other place in J is finite, and put
```
A_i={h∈H:h_v∈K_v for all v∈J\{i}}.
```
A_i is discrete at i (compactness of the other projections plus mixed discreteness) and commensurated by H (compact opens commensurable). Suppose a distinct place q outside J gives a nonelementary A_i action there, with H dense individually at i,q. One sufficient condition is joint density of H in G_q×∏_{v≠i}G_v when all those places are finite. The recurrence obstructions proved previously apply: for i finite use tree first-return Poisson discretization (agent-topology2 first recurrence note, f2c2108), for i real use Lyons–Sullivan discretization (agent-topology2-mixed-height-little-o.md, §1). Same finite-index-core uniqueness and cross-local continuity arguments give
```
Σ_{a∈A_i} exp(−h_i r_i(a)) < ∞.              (1)
```
A finite slice also satisfies this trivially. For real+finite support the eligible i is real: **the putative finite-p slice fixing a real compact is not automatically commensurated**, because there is no real compact-open subgroup. Do not apply the recurrence argument to such a pseudo-slice. For purely nonarch support each i is eligible if outside-target nonelementarity holds.

If H projects densely to J\{i}, the quotient by compact opens of X=H\G_J identifies with A_i\G_i. Convergence (1) implies infinite volume (a finite-volume quotient has recurrent Brownian/tree process, giving divergent critical series). If H projects densely to J\{j}, a G_j-invariant L² function lifts to a function of the other coordinates invariant under a dense group, hence constant, hence zero on infinite-volume X. In particular minimal discrete support plus (1) gives no G_j invariants for every j.

## 2. Positive radial convolution majorants (no spherical classification needed)

Let U_{v,R} be normalized Haar measure on the displacement ball of radius R in G_v, and S_{v,R}=U_{v,R}*U_{v,R}. Since U is inversion symmetric, its operator on any unitary representation is selfadjoint, and S is a positive contraction.

In the symmetric space/tree, the convolution density at g is intersection volume of two radius-R balls with center separation d=r_v(g), divided by the square of the ball volume. In a tree the midpoint lens is an exact ball (possibly centered on an edge). In H², if a point x is within R of both centers and m their midpoint, the hyperbolic cosine relation gives cosh dist(x,m)≤cosh R/cosh(d/2). Hence the intersection lies in a ball of radius at most R−d/2+C. In either case, for fixed C sufficiently large (to allow even vertex type at p),
```
S_{v,R}(g) ≲ exp(−h_v(R+d/2)) 1_{d≤2R};
S_{v,R}(g) ≳ exp(−2h_v R) whenever d≤2R−C.
```
The lower bound follows because then a fixed positive-volume midpoint neighborhood lies in the lens. Choosing R=(n+C')/h_v (with bounded rounding at finite v) therefore gives operators P_v(n)=S_{v,R}, n≥0, whose probability densities dominate a constant multiple of normalized Haar averages over {N_v≤e^n}, and satisfy
```
Σ_{n≥0} P_v(n)(g) ≲ exp(−h_v r_v(g)).
```
The latter follows by summing the geometric upper bound over R≥d/2. Also P_v(n) gives asymptotically zero mass to any fixed compact subset, by the same pointwise upper bound.

Take nonnegative nonzero compact bump φ on G_J, product of 1_{K_v} for all finite factors and a compactly supported bi-SO2 function in the real factor (if present). Periodize to F∈L²(X). Let c(z)=<R(z)F,F>≥0. Unfolding:
```
c(z)=Σ_{h∈H}∫ φ(y) φ(h y z)dy.
```
As before, integrating over a compact enlargement of the product-norm ball majorizes a positive constant times the orbit count. For the eligible slice i, set b_i(n)=<P_i(n)F,F>. When integrating c over this one factor, h must lie in A_i because φ is supported in compact opens in all other factors. The variable z_i is in a fixed compact enlargement of h_i^-1, so its displacement differs by a bounded amount from r_i(h). Using the summed convolution kernel bound yields
```
Σ_n b_i(n) ≲ Σ_{a∈A_i} exp(−h_i r_i(a)) < ∞.       (2)
```
All P_v(n) operators commute across different factors. Set
```
a(n_1,...,n_m)=<∏_{v∈J} P_v(n_v)F,F>.
```
They are positive contractions, so 0≤a≤b_v(n_v) for every v (b_v defined even without summability). Since the original coefficient c is pointwise nonnegative, the product of these positive-convolution densities majorizes a constant multiple of the ordinary normalized rectangle coefficient. For any j without G_j invariants, Howe–Moore and compact-mass escape of P_j(n) give b_j(n)→0.

## 3. Exact universal improvement from one summable marginal

Suppose (2) holds for at least one i, and some j≠i has no G_j invariants. Then
```
# {h∈H : M_J(h)≤T} = o(T² (log T)^(m−2)).        (3)
```
For each integer s≥0, sum a over nonnegative integer tuples with Σ_v n_v=s. Fix n_i; there are O((1+s)^(m−2)) remaining tuples. The n_i tail is bounded by this number times the ℓ¹ tail of b_i. For finitely many fixed n_i, if m≥3 the tuples with n_j≤L number O_L((1+s)^(m−3)), and all others have a≤sup_{n>L}b_j(n)→0 as L→∞. Thus the normalized sum over tuples is o((1+s)^(m−2)). For m=2, fixing n_i determines n_j=s−n_i→∞, giving the same assertion directly.

Partition the compact-enlarged product-norm ball into factor norm bins n_v=ceil(log N_v), so Σ n_v≤log T+C. Rectangle volume is O(exp(2Σ n_v)). Integrate using the positive majorants, sum over s, and divide by T². The geometric weight exp(−2(log T−s)) bounds the final sum by o((log T)^(m−2)); finitely small s negligible. The smoothing lower bound proves (3). This is a classification-free alternate proof of the m=2 theorem. For actual all-place-dense Springer H discrete on a minimal mixed support J containing real, the real slice has (1) with a distinct finite q outside J from full finite-adelic density; all proper projection densities and lack of invariants above hold. Thus (3) applies. For m≥3, however, (3) is weaker than the independent global NIU O(T²) rational-height bound, though it bounds the smaller product norm (so constrains denominators outside J).

## 4. Genuine correlated spherical countermodel: all marginals summable do not give o(T²)

This is a unitary representation countermodel to the *spectral inference*, not a discrete rational subgroup or Springer counterexample.

For m≥3, choose 1<β<m−1. For each factor choose its spherical complementary series with parameter ε∈(0,ε0), ε0<1/4, tending to the trivial representation at ε=0, with normalized K-fixed vector. Use the direct integral over ε with finite measure ε^(β−1)dε of the tensor products of these representations, with all factors sharing the same ε, and F the direct-integral K-fixed vector. Each factor acts without invariant vectors, since ε>0 almost everywhere.

The spherical function at displacement d has uniform bounds
```
exp(−ε h_v d) ≤ φ_{v,ε}(d) ≤ C exp(−ε h_v d)
```
on this parameter interval. In real rank one this follows directly from the positive integral
φ=∫(cosh d−sinh d cosθ)^(-ε) dθ/(2π): denominator ≤e^d, and denominator ≥c e^d θ² for |θ|≤π, so the upper bound uses uniformly bounded ∫|θ|^(-2ε). At p use the visual Poisson-kernel power integral: φ=E[p^(-ε(d−2L))], where L≤d is the common initial path length of the boundary ray and displacement segment, with P(L≥l)≲p^-l. The lower bound is immediate and E p^(2ε L) uniformly bounded. These are the classical positive definite spherical complementary-series functions (e.g. Satake, *Theory of spherical functions on reductive algebraic groups over p-adic fields*, IHES 1963, rank-one supplementary series; real spherical dual as in our prior note). Restricting the even-tree PGL2 series to SL2 does not introduce invariant vectors since its spherical coefficient tends to zero at infinity.

Normalized factor ball averages (and the positive convolution P_v(n), whose eigenvalue is the square of the smaller-ball average) consequently have positive eigenvalues comparable to exp(−c ε n) with fixed constants independent of ε,n. Indeed Haar mass concentrates within bounded displacement of the outer radius and averaging the decaying exponential changes it by a constant bounded uniformly for ε≤ε0. Therefore each marginal b_v(n) is comparable to (1+n)^(-β), summable. But the joint coefficient is comparable to (1+Σ_v n_v)^(-β), by integrating exp(−c ε Σ n_v) against ε^(β−1)dε. The number of tuples with sum s is Θ(s^(m−1)), so each shell sum is Θ(s^(m−1−β)), diverging. Even positivity, genuine spherical representations, factor-invariant exclusion and every marginal ℓ¹ cannot remove the remaining logarithms.

## 5. Exact stronger criterion and gap

If for some I⊂J of size m−1 one could prove
```
Σ_{(n_i)_{i∈I}} < (∏_{i∈I}P_i(n_i)) F,F > < ∞,
```
then each shell sum tends to zero by domination by this jointly summable sequence and vanishing weakly in the single remaining factor (assuming no invariants there). Then the same smoothing proves o(T²). In joint spectral language this requires integrability of the product of m−1 nonnegative radial resolvent sums, whereas individual recurrence only gives integrability of each separately. Hölder would give it from sufficiently high resolvent moments, but no such moment estimate follows here. The correlated complementary model shows why marginal summability does not imply the needed joint condition. No genuine rational NIU example saturating the general bound or theorem excluding it is provided.

## 6. Quantitative consequence even when m≥3

Suppose H is dense in the full finite adeles and mixed-discrete on minimal J containing the real place and a finite set S of primes. Let d_out(g) be the part of its denominator supported outside S. Then full rational height is comparable to d_out(g) M_J(g). The number of right compact-open cosets in the outside finite adeles with exact denominator d supported outside S is d²∏_{p|d}(1+1/p) as in the global height checkpoint. In the shell D/2≤d≤D coprime to the fixed S-product, their number is Θ_S(D³): the lower bound follows from positive density of integers coprime to a fixed finite prime set and at least d² cosets per integer; the upper bound by the usual squarefree divisor summation. Every coset has some H representative by outside density.

For any fixed C>0, (3) shows that the number of these cosets having an H-representative with
```
M_J(g) ≤ C D^(3/2)/(log D)^((m−2)/2)
```
is o(D³), since the total H count at that threshold is o(T²(log T)^(m−2))=o(D³). As d_out≥D/2 in this shell, the same vanishing fraction applies to representatives of full rational height at most C' D^(5/2)/(log D)^((m−2)/2), for every fixed C'. This improves the exponent 3/2 escape obtained from the global rational-height O(T²) bound alone, in the mixed-discrete branch. Density still does not provide any competing upper bound on the least representative height, so there is no contradiction yet.
