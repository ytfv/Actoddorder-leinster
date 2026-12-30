# Global height, shortest adelic representatives, and critical mass

Status: exact weighted inequalities and a conditional divergence-rate obstruction. No lower nonescape bound from density, no solution.

Assume the full finite-adelically dense branch and NIU H<=SL2(Q). Let Gamma=H intersect SL2(Z). Use the established absolute-exponent height bound N_H(T)=O_H(T²) for primitive height H(g)=max(d, |A_ij|), g=A/d, d common positive denominator. The proof and total adelic coset count are in the counterexample agent note sections 23/24. Here use equivalent operator height
  A(g)=d(g)||g||_op
where d(g)=product_p||g||_p and ||g||_op>=1; equivalence with primitive height is absolute. All estimates tolerate that fixed norm equivalence.

The right cosets H/Gamma identify with all finite-adelic lattice cosets G_f/K_f by density. Denote a coset by x, with denominator D_x invariant under right Gamma. Pick a representative h_x minimizing real operator norm R_x (minimum exists: bounded real norm and fixed entry denominator give finitely many rational matrices). Put A_x=D_x R_x.

## 1. Exact weighted packing

For s>2 define
  Z_H(s)=sum_{h∈H} A(h)^(-s),
  Z_Gamma(s)=sum_{gamma∈Gamma} ||gamma||_op^(-s),
  Z_coset(s)=sum_x A_x^(-s).
Since right multiplication by integral determinant-one gamma preserves each p-norm denominator and real norm is submultiplicative,
  A(h_x gamma) <= A_x ||gamma||_op.
Distinct coset fibers disjointly partition H, hence
  Z_H(s) >= Z_Gamma(s) Z_coset(s).
The established O(T²) height count gives Z_H(s)=O_H(1/(s-2)) for 2<s<=3 by partial summation (normalization at height>=1). Consequently
  Z_coset(s) <= C_H / ((s-2) Z_Gamma(s)).
This improves the bare coset height bound by the actual orbital divergence of Gamma.

For each prime p define Z_p(s) by restricting the coset sum to local vertices at p with all other coordinates the basepoint. Their H representatives lie in H_p=H intersect SL2(Z[1/p]). For any finite prime family F, choose one representative independently at each local coordinate and multiply in fixed order. The output coset map on tuples is injective: later representatives fix the base vertex at earlier primes, and earlier factors are known inductively and integral at the next prime, so the local vertex determines the next chosen coordinate. Local denominators multiply exactly, and real norm is submultiplicative. Therefore
  Z_coset(s) >= product_{p∈F} Z_p(s),
as also observed in the algebra agent's multiplicative-mass result. Combining gives
  Z_Gamma(s) product_{p∈F} Z_p(s) <= C_H/(s-2).

## 2. Concrete pole and prime-density thresholds

The radius-2n sphere of the p-tree has p^(2n-1)(p+1) vertices for n>=1; denominator is p^n. Suppose for a fixed p, a positive fraction of every sphere (or of spheres at a set of depths of positive lower density) has shortest real norm R_x <= C n^beta, with 0<=beta<1/2. Set epsilon=s-2. Then
  Z_p(2+epsilon) >= c sum_n p^(-epsilon n) n^(-beta(2+epsilon))
                 >= c' epsilon^(-(1-2beta))
for sufficiently small epsilon (use n in [c/epsilon,C/epsilon], or adjust the upper constant for positive lower density). Thus if such estimates hold for primes in a finite family F, and Z_Gamma(2+epsilon)>=c epsilon^-alpha, contradiction follows when
  alpha + sum_{p∈F}(1-2 beta_p) > 1.
In particular two primes with beta_p+beta_q<1/2 suffice even without Gamma divergence. One prime with beta=0 suffices if Z_Gamma(s) merely diverges to infinity as s↓2. This quantifies the fixed-two-prime logarithmic threshold, not an established estimate for shortest representatives.

For a global prime test, suppose a fraction f>0 of the radius-two sphere at p has real norm <=R fixed. Then Z_p(2+epsilon)-1 >= c f R^(-2-epsilon) p^(-epsilon). For p<=X take epsilon=1/log X. Each such good prime contributes a uniformly positive amount to the logarithm of the product (fixed f,R). Hence the number of good primes <=X is O_{H,f,R}(log log X), by the upper product bound above. More generally the necessary inequality
  sum_{p<=X} f_p/R_p² = O_H(log log X)
holds for such fractions f_p and stated bounds R_p in [1,p^B] with fixed B (absorb R_p^-epsilon and p^-epsilon into constants, and use log(1+x)>=c x for x in bounded interval). Thus a positive fraction of uniformly bounded-real neighbors at many primes is impossible in NIU; density alone does not produce them.

## 3. Fixed double-coset asymptotic at delta_Gamma=1 divergence

Assume additionally that Gamma is divergence type and critical exponent one. Its normalized Patterson–Sullivan density is the visual/Lebesgue density (uniqueness in divergence type), as dense commensurator also forces for this case. Let
  P(t;x,o)=sum_{gamma∈Gamma} exp(-t d_H²(x,gamma o)),  t>1.
Then Z_Gamma(2t)=P(t;o,o), because ||gamma||_op=exp(d(o,gamma o)/2).

The normalized orbital measures
  mu_t=P(t;o,o)^-1 sum exp(-t d(o,gamma o)) delta_(gamma o)
on the closed hyperbolic disk converge weakly to the normalized Lebesgue boundary measure as t↓1: divergence forces boundary support, the reindexing/conformal argument gives a 1-conformal density, and uniqueness identifies every subsequential limit. For fixed x,
  P(t;x,o)/P(t;o,o)
  = integral exp(-t[d(x,z)-d(o,z)]) d mu_t(z)
  -> integral exp(-Busemann_x,o(xi)) d Lebesgue(xi)=1.
The integrand extends continuously to the boundary; the convergence is uniform for x in any fixed compact real ball.

A fixed spherical adelic double coset of denominator D has exactly
  d_D=D² product_{p|D}(1+1/p)
right cosets (Gamma\H double cosets correspond to finite-adelic spherical ones by density). Choose any representatives h_i, i=1..d_D. Its full height mass is exactly
  D^(-2t) sum_{i=1}^{d_D} P(t;h_i^-1 o,o).
Dividing by Z_Gamma(2t) and taking t↓1 gives
  d_D/D² = product_{p|D}(1+1/p).
Thus the asymptotic mass of each FIXED double coset relative to the Gamma orbital mass is independent of how huge its real representatives are. For any fixed finite family the ratios sum, so Z_H(s)/Z_Gamma(s)->infinity as s↓2. This alone is compatible with the O(1/(s-2)) upper bound if Z_Gamma diverges slower than a pole; uniformity for growing denominator families is the missing input.

## 4. A uniform-radius inequality and a conditional rate contradiction

Continue the divergence assumption. From the previous compact-uniform convergence choose a radius R(t)->infinity such that
  P(t;x,o)/P(t;o,o)>=1/2 whenever d(x,o)<=R(t).
Cap R(t)<= (t-1)^(-1/2) (still diverges). There is no quantitative lower rate from weak convergence alone.

For any fixed finite prime family F of size k, local transitivity supplies finite sets of H_p elements giving every distance-two neighbor of the base vertex. Let C_p>1 bound their real operator norms. Along a geodesic of length 2n_p, products of n_p such moves send the base to each desired vertex with norm <=C_p^n_p. Multiply independently across primes as in Section 1. Thus every right coset in the tuple of local depths n_p admits a representative h_i with
  d(o,h_i^-1 o) <=2 sum_p n_p log C_p.
Choose independently 1<=n_p<=c_F R(t) with c_F small enough that this is <=R(t). Then the denominator log D=sum n_p log p=O_F(R(t)), so D^(2-2t) is uniformly bounded below for these tuples by the cap on R(t).

For each such double coset the exact formula of Section 3 therefore gives relative mass at least 1/2 d_D D^(-2t)>=c_F. There are >=c'_F R(t)^k distinct tuples/double cosets. Consequently
  Z_H(2t) >= c''_F R(t)^k Z_Gamma(2t),
  R(t)^k (t-1) Z_Gamma(2t) <= C_F
for EVERY fixed integer k (choose k primes).

This is a sharper joint necessary inequality on orbital divergence and uniformity of the conformal limit. For example, if Z_Gamma(2t)>= c /[(t-1)(log(1/(t-1)))^B] and R(t)>=c' (log(1/(t-1)))^b with b>0, choosing k>B/b contradicts it. But neither a near-pole lower bound for Z_Gamma nor a logarithmic lower bound for R(t) is established for an infinite-rank group with dense commensurator. In convergence type there is no divergence PS argument at all.

## 5. What density actually supplies

For every p, p-tree transitivity yields R_x<=C_p^n at depth2n, not n^beta. Across primes, choose representatives independently as above, giving norm <=product C_p^n_p. This is exponential in depths and only polynomial in denominators. Super-approximation supplies logarithmic diameter in finite reductions of a FIXED finitely generated congruence-dense subgroup; real matrix heights of words still grow exponentially with word length, and there is no prime-independent small exponent, let alone a subpolynomial logarithmic threshold for shortest representatives. A real-dense local subgroup may produce arbitrarily small real elements at very deep local vertices, but to distribute them across the sphere by bounded conjugators encounters the earlier precision/counting barriers.

One must not assume the finite-adelic graph embeds Lipschitzly in the real surface via the shortest representatives: a neighboring adelic vertex is obtained by right multiplication h->h e_p, while the natural real quotient point is Gamma h^-1 o, which changes to Gamma e_p^-1 h^-1 o. Left multiplication by e_p^-1 can have unbounded displacement depending on h^-1 o; only the displacement bound on norms via submultiplicativity is immediate. Hecke averaging is by finite local isometry correspondences, not bounded real jumps uniformly on the quotient. Thus a transitive p-tree action does not provide recurrence or nonescape in the real surface.

No positive fraction with real norm o(sqrt(log denominator)) on two-prime support, or o(sqrt(denominator)) across global cosets, has been derived. The weighted inequalities specify quantitative sufficient conditions and why the density statements by themselves do not meet them.
