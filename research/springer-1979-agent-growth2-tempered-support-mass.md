# Tempered complementary primes: improved residual mass bound and sharp limitations

2026-12-30. This note uses the residual support product relation and the Green-function critical mass from f2c2108/c086787. It gives a stronger **upper** bound conditional on discreteness of certain one-prime stages, and an exact limitation of attempting to deduce lower entropy from the commuting Hecke algebra. It does not prove that any complementary prime has the required discreteness, or close the NIU gap.

Let A=H_S be the minimal infinite denominator support in the finite-adelically-discrete branch, p∈S, and G^S=∏'_{q∉S}SL₂(Q_q), K^S=∏_{q∉S}SL₂(Z_q). We use complementary density closure H=G^S, A=H∩K^S, and p-discreteness of A. Write

C_p=∑_{a∈A}||a||_p⁻²<∞

from the tree transience result. D_out denotes denominator outside S. For q∉S let B_q=H_{S∪{q}}. Call q **p-good** if B_q has discrete projection to SL₂(Q_p). This is an additional condition, not assumed automatic. The support factorization H_{S∪Q}=∏_{q∈Q}B_q identifies independent complementary coset transitions.

## 1. A p-good factor is tempered on the residual quotient

The diagonal H-image is discrete in G_p×G^S: restrict the complementary coordinates to K^S, leaving A which is p-discrete. Thus

X=H\(G_p×G^S)

is a locally compact Haar-measure quotient. Its right K^S-invariant L²-space identifies with L²(A\G_p), by complementary density and openness of K^S: to represent a point (x,y) modulo K^S, choose h∈H with y∈h K^S and use (h_p⁻¹x,1). Normalize complementary Haar of K^S to one; the resulting quotient measure is the ordinary Haar quotient measure for A in G_p.

For a p-good q, project H to

G'=G_p×G^{S∪{q}}.

Its projection H' is discrete: restricting the remaining outside coordinates to K^{S∪{q}} leaves B_q p-discrete. This projection is faithful because the p-coordinate of rational matrices is faithful. Consequently X fibers over H'\G' with fiber G_q. More explicitly choose a measurable fundamental domain/section for the discrete H' in G'; the quotient X is then measurably that domain times G_q, with corresponding product Haar measure, because H is the graph of a homomorphism H'→G_q. The right G_q action is regular on each fiber.

The q-Hecke averaging operator of local norm q^k acts on its K_q-invariant functions as the radius-2k spherical mean on the even vertices of the (q+1)-regular Bruhat–Tits tree. Its operator norm in the regular representation is at most

**(2k+1) q^(−k).**

Here is an elementary uniform proof. Let P_q be simple neighbor averaging on the entire tree. Orient edges toward an end; each vertex has one parent and q children. Edge Cauchy bounds adjacency norm by 2sqrt(q), hence ||P_q||≤2sqrt(q)/(q+1). If s_n(t) is the spherical averaging polynomial, then s₀=1, s₁=t and q s_(n+1)=(q+1)t s_n−s_(n−1). For |t|≤2sqrt(q)/(q+1), put x=(q+1)t/(2sqrt(q)). For n≥1,

q^(n/2) s_n(t)=(q/(q+1)) U_n(x)−(1/(q+1)) U_(n−2)(x),

where U are Chebyshev polynomials of the second kind and U_(−1)=0. This follows from the recurrence and initial values. Since |U_m(x)|≤m+1 for |x|≤1, this is bounded by n+1 (also n=1). Take n=2k and apply functional calculus. The even subspace is invariant. In the right regular G_q representation the normalized bi-K_q convolution factors through the K_q-invariant subspace, hence this gives its norm there and on the whole fiber. Integrating gives the same bound on X, and restricting to K^S-invariant functions gives the residual quotient bound.

For any d supported on p-good complementary primes, let T_d be normalized Hecke averaging over the complementary double coset of denominator d. The local factors commute; by the product relation (or the spherical Hecke algebra of the restricted product), T_d=∏_{q^k||d} T_(q,k). Thus

**||T_d||≤d⁻¹∏_{q|d}(2v_q(d)+1).**

This norm estimate is conditional on discreteness of B_q at p for every q|d. If B_q is p-dense instead, this direct regular-fiber argument is unavailable.

## 2. Hecke commuting with p-Green kernel: improved denominator-shell mass

Pass to functions on even p-tree vertices modulo A; the quotient measure at a vertex is proportional to 1/|Stab_A(vertex)|. Let o be the standard vertex and δ be indicator of its A-orbit. On this even-vertex space put P²=two steps of simple random walk on the full quotient tree. For 0<t<1, define R_t=Σ_{j≥0}t^j P^(2j), a bounded positive selfadjoint operator. The q-Hecke means arise by left multipliers on A\G_p, hence commute with right p-spherical means and with P², as well as R_t. So

0≤<δ,T_d R_t δ> = <R_t^(1/2)δ,T_d R_t^(1/2)δ> ≤||T_d||<δ,R_tδ>.

All kernels on the left are nonnegative. Letting t↑1 by monotone convergence is valid since the diagonal Green function is finite (C_p). The use of P² avoids the parity issue for SL₂ on its tree; Green values between even vertices are sums of even walk times alone.

If h_i are representatives of the complementary right K^S-cosets in the denominator-d double coset, choose h_i∈H by density. In evaluating T_d at the basepoint of A\G_p, the p-arguments are h_i⁻¹ because the right adelic translate is returned to K^S by left multiplication h_i⁻¹. Projecting the tree Green kernel from h_i⁻¹o to the orbit Ao gives, with s=|Stab_A(o)|,

∑_{a∈A}||h_i a||_p⁻²
 =s(p−1)/p · G_{A\T_p}(A h_i⁻¹o,Ao).

This is exactly the critical mass identity of c086787, with a fixed normalization independent of i. Similarly C_p is the diagonal value multiplied by that factor. Therefore the inequality above says

(1/N(d)) Σ_i Σ_{a∈A} ||h_i a||_p⁻² ≤ C_p ||T_d||,

where N(d)=d²∏_{q|d}(1+1/q) is the exact number of complementary cosets of denominator d. Since the right cosets h_i A exhaust exactly the rational elements of H of D_out=d, we obtain the improved shell estimate

**Σ_{h∈H:D_out(h)=d} ||h||_p⁻² ≤ C_p d ∏_{q|d}(1+1/q)(2v_q(d)+1), for d supported on p-good primes.**

Previously the uniform translated Green bound alone gave a factor d² instead of d. This is an actual power saving in the complementary denominator, without archimedean size assumptions.

Consequently, summing all integer d supported on p-good primes gives

**Σ_{h:D_out(h) supported p-good} ||h||_p⁻² D_out(h)^(-s) <∞ for every s>2.**

Indeed the Euler factor for q is 1+Σ_{k≥1}q^{(1−s)k}(1+1/q)(2k+1)=1+O_s(q^{1−s}), so the Euler product converges for s>2. If the support is restricted to any fixed finite set of p-good primes, the sum converges for s>1. Compare the prior unconditional exponent s>3 for unrestricted support.

If J is a set of complementary primes each good at **all** p∈S, apply Hölder directly over each denominator shell and k=|S|:

Σ_{h:D_out=d} D_S(h)^(-2/k)
 ≤∏_{p∈S}(Σ_{h:D_out=d}||h||_p⁻²)^(1/k)
 ≪_A d∏_{q|d}(1+1/q)(2v_q(d)+1), d supported J.

Thus the same improved mixed critical bound holds with D_S^(-2/k), and the improved weighted exponent 2 (or 1 for fixed finite J). More generally if q is good only for some p, assign nonnegative Hölder weights α_p summing to one. The denominator exponent 2 in each shell is improved by Σ_{p:q good at p} α_p in its q-component. This is only an upper bound, not an entropy lower bound.

## 3. Why the factorization does not itself create a lower mass

For two primes q,r, every complementary coset of support {q,r} can be reached as a product of transitions in either order. But this does not mean their p-norms are controlled: minimal representatives for q and r can be extremely p-large, and product submultiplicativity gives no lower count of p-bounded products. In a product x∈B_q, y∈B_r with xy integral at p, the p-lattice vertices x⁻¹o and yo must coincide. Even if both B_q and B_r are p-discrete and each has finite critical orbital mass, this is a cross-orbit intersection problem, not determined by the individual masses. Arbitrarily large individual norms may cancel. The support product law prescribes complementary membership, not an upper bound on norm of a cancelling factor.

The commuting operator algebra also cannot supply a positive lower bound on a matrix coefficient from positivity of a vector alone. In its regular coset model ℓ²(K^S\G^S), at the basepoint vector δ one has <δ,T_dδ>=0 for every d>1. Even requiring a strictly positive vector does not fix the issue: choose v(x)>0 on every coset depending on its denominator D(x), decreasing arbitrarily fast so its ℓ² tails are as small as desired. If x,y are connected by T_d, the local tree triangle inequality gives d≤D(x)D(y), hence at least one has D≥sqrt(d). Positivity and contraction therefore give

0≤<v,T_d v> ≤2||v||·||v·1_{D≥sqrt(d)}||.

The denominator-shell count O(T³) allows arbitrarily fast tail decay by choosing the positive weights. Thus the same commuting Hecke structure and genuine regular norm estimates admit arbitrarily small positive matrix coefficients. This is an operator-level boundary, not a claim that the particular residual Green vector has arbitrary shape.

## 4. Actual support-product model with arbitrarily small weighted mass

The p-reserved Schottky construction c09e287 can be strengthened in a way targeted to the present factorization. Reserve one finite prime p for ping-pong, and enumerate all opens in the real place times the restricted product outside p. Its rational base matrices h_i lie in these target opens; the parabolic modifications use scalars M_i/p^n, integral away from p. Thus the outside denominator d_i=D_out(h_i) is **unchanged** by both shear factors because they are integral unimodular at every outside prime. Choose the p-adic expansion weights L_i after fixing d_i, so every reduced word w satisfies ||w||_p≥p^L(w), where the weighted length is additive on its letters. Choose for any prescribed s>0 the weights so that

2 Σ_i d_i^s p^(−2 L_i) ≤ 1/2.

The denominator inequality D_out(w)≤∏ of d_i over letters then gives

**Σ_{w∈H} D_out(w)^s ||w||_p⁻² ≤ 2**

by summing over all words as a geometric series (unreduced words only increase the upper bound). The nonidentity contribution can be made arbitrarily small by making the base sum still smaller.

This can be arranged with minimal infinite support S={p}: include a target open integral everywhere outside p among the enumeration, giving one nontrivial generator supported at p; the group is p-discrete with integral intersection trivial by ping-pong, so {p} is minimal. The resulting group is real-dense and jointly dense on the entire complement outside p. It is therefore subject to exactly the support-product law: for q,r outside p, match complementary cosets with single-prime stages, cancel to A. All one-prime stages are p-discrete because the whole group is p-discrete. Yet its projected residual critical mass, weighted even by a positive power of outside denominator, is finite. The assertion is for **each prescribed finite s separately**: a fixed generator with growing power denominators may make sufficiently large s diverge in one fixed group.

This model has the exact independent complementary coset factorization, all p-good factors, and NIU. It lacks p-density of H and has nontrivial finite quotients, so is not the Springer hard branch. It does show that independent factorization and residual mass estimates by themselves cannot force positive lower weight entropy. To use p-density or full uniqueness one must introduce a quantitative new link between them and the cost of aligning factors in the residual tree.

## Status

The conditional tempered-factor bound improves the unconditional global mass exponent from s>3 to s>2 on all-p-good supports, and to s>1 for fixed finite good supports. The product relation alone provides no lower weighted mass, as the explicit p-reserved model and the regular-operator example demonstrate. The missing problem is to exploit density at the residual p, or representation uniqueness, to control expensive transition representatives or force residual alignment. No NIU contradiction has been obtained.


## 5. Minimal multi-prime crossover and stronger approximation cost

There is a finite nonempty Q outside S for which H_{S∪Q} has nondiscrete p-projection whenever H is p-dense. Indeed choose a finite set of H∩K_p(r) whose images generate the Frattini quotient of a uniform principal congruence pro-p group; density then gives a dense generated subgroup of K_p(r). All its rational generator denominators lie in S∪Q for some finite Q. A is p-discrete so Q cannot be empty.

Choose such a Q inclusion-minimal. If |Q|≥2, every q∈Q is p-good because B_q is a proper substage and therefore p-discrete. (If |Q|=1, no such conclusion.) Thus the conditional tempered estimate applies to the minimal multi-prime crossover stage, despite that stage's own nondiscrete p-projection. The latter is then p-dense since it is Zariski dense and any nondiscrete closed p-adic subgroup with Zariski-dense normalization has full Lie algebra and contains an open subgroup; in this case one can at least use its infinite open closure. Alternatively choose Q minimal with nondiscreteness and use its open compact intersection for approximation targets; noncompactness from A ensures the open subgroup's closure is full by the unbounded-open subgroup theorem. Full p-density is not needed for the following lower count on targets that are actually attainable.

For any fixed p-good Q of cardinal j≥1, summing the improved shell bound over d≤T with support Q gives

**#{h∈H_{S∪Q}: h integral at p, D_out(h)≤T} ≪_{A,Q} T (1+log T)^(2j−1).**

Indeed every p-integral element contributes norm weight one; in one logarithmic denominator shell (Te^(−l−1),Te^(−l)] the number of Q-supported integers is O_Q((1+log T)^(j−1)) (fix all exponents but one), while ∏(2v_qd+1)=O_Q((1+log T)^j); sum the factor d≤Te^(-l) geometrically over shells.

Accordingly, if this minimal multi-prime stage has dense intersection with an open p-compact, covering its depth-N congruence quotient requires at least c p^(3N) distinct classes. The displayed count forces worst-case complementary denominator **T≥p^((3−o(1))N)**. For Haar-almost every target in that compact, cost p^((3−ε)N) is insufficient infinitely often, by the same summable union-of-congruence-classes/Borel–Cantelli argument in 809501e. This improves the earlier fixed-support covering exponent 3/2 to 3 on the p-good stage.

For arbitrary varying supports among p-good primes, the global weighted sum for s>2 gives # p-integral with D_out≤T =O_ε(T^(2+ε)); hence covering an open p-compact in this family costs at least p^((3/2−o(1))N), and the analogous almost-everywhere bound follows. These are lower bounds on cost of nets or typical targets, not on special identity approximants. They do not contradict the expensive exponential upper bounds from super-approximation; no coefficient bound below these entropy thresholds has been shown.
