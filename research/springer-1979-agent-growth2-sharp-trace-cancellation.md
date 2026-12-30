# Sharp two-conjugate cancellation with arbitrarily long inner factors in a rational NIU model

2026-12-30. This addresses the improved trace-congruence costs of 4521611 and the bounded normal generation of ad74be6. It gives an exact rational NIU realization saturating the improved **product** complementary-denominator lower bound, with inner p-adic and real translation lengths arbitrarily large. The model can be made p-discrete, real-dense and fully dense outside p, but not p-dense or Springer; its group varies with the length parameter in the sharp two-factor construction.

## 1. Exact algebraic cancellation at optimal complementary cost

Fix a prime p. Choose a rational t=N/p^e with e≥2, p∤N, t>100 as a real number, and put

h=E(t)F(t)=[[1+t²,t],[t,1]].

This is a fixed semisimple rational element; tr(h)−2=t²≠0. Let M>1 be a perfect square coprime to pN, supported outside p; write m=sqrt(M)∈Z. Choose k arbitrarily large (multiple of the multiplicative order of p modulo M) and a=p^k, so a,a⁻¹≡1 modulo M in Z[1/p]. Define

x=[[a,t/a],[0,a⁻¹]],
y=[[a⁻¹,0],[a t,a]].

Then **xy=h exactly**, with tr(x)=tr(y)=a+a⁻¹. Put

D₁=diag(m⁻¹,m), D₂=D₁⁻¹.

The first inner conjugate D₁⁻¹ x D₁ has upper-right M t/a; the second D₂⁻¹ y D₂ has lower-left M a t. Both are in SL₂(Z[1/p]) and congruent to I modulo M. Thus already in the rational ambient group the two-conjugate representation of h has total complementary cost m·m=M. At every q|M the fixed trace excess t² is a unit, so the enhanced lower bound from 4521611 gives total cost ≥M. It is exactly attained. For nonsquare modulus, replacing m by ∏q^ceil(v_q(M)/2) gives the corresponding parity-rounded cost.

The two inner factors have real hyperbolic translation length 2k log p and p-tree translation length 2k (in edges), hence combined length 4k log p each. This can be arbitrarily large even for fixed M. The target h is fixed.

However, including bare diagonal conjugator D₁ and x in an NIU group would fail: they preserve the same rational line and do not commute, so their commutator is a nontrivial unipotent. The next step is essential to realize the exact construction in a genuinely NIU group.

## 2. Modify conjugators integrally without changing cost or congruence

Let

g_i=D_i K_i,   K_i∈SL₂(Z[1/p]).

Because K_i is integral unimodular at every q≠p, left or right multiplication by it preserves each outside p-adic matrix norm. Hence D_out(g₁)=D_out(g₂)=m. Put

b₁=g₁⁻¹ x g₁,   b₂=g₂⁻¹ y g₂.

Conjugating by K_i preserves integrality outside p and principal congruence modulo M. Thus both b_i belong to SL₂(Z[1/p]) and are congruent to I modulo M, with their same traces and translation lengths. We will choose K_i so that the group

F_k=⟨h,x,g₁,g₂⟩

is free and has no nonidentity unipotents. Then y=x⁻¹h∈F_k and b_i∈F_k, so the two-factor sharp cancellation is an actual internal identity of a rational NIU subgroup, not an ambient identity using generators outside the group.

The shear freedom is enough for genuine simultaneous real and p-adic ping-pong. For rational independent projective directions u,v choose primitive integer representatives, write ℓ_u(w)=det(u,w), N_u=uℓ_u, and let

K_i(s)=(I+sN_u)(I+sN_v), s∈Z[1/p].

Its quadratic rank-one term is s² uℓ_u(v)ℓ_v, nonzero. The leading term of g_i(s)=D_i K_i(s) has attracting direction D_i u and repelling direction v; that of the inverse reverses these. At either real or p place, on directions outside any prescribed neighborhood of the repelling line, the leading term uniformly dominates the lower-degree terms when |s| is sufficiently large at that place (bound the relevant functional below on the compact unit directions away from its kernel). Therefore both g_i and its inverse send the complement of their repelling neighborhoods into their attracting neighborhoods, expanding the chosen local vector norm by any prescribed factor. We can make |s|∞ and |s|_p arbitrarily large simultaneously by choosing s=N'/p^j with p∤N' and N' sufficiently large. Rational weak approximation of projective directions chooses D_i u and v in prescribed open intervals at the real place and clopen balls at p, simultaneously. The directions may be chosen independent so the rank-one coefficient never vanishes.

We now justify that there are disjoint available domains for both h,x before adding g₁,g₂.

## 3. The fixed h and long x admit ping-pong at both real and p

### Real place

The positive symmetric h has expanding eigenvalue λ>t² and eigenline at angle θ from e₁ with tan(2θ)=2/t, so θ is comparable to 1/t. The contracting eigenline is perpendicular. Choose disjoint angular intervals of radius θ/4 around both eigenlines, avoiding e₁ and e₂. For any unit vector outside the repelling interval, the expanding component has absolute value at least sin(θ/4), so h expands norm by at least λ sin(θ/4)>1, and its output angle from the expanding line is at most arctan(λ⁻² cot(θ/4))<θ/4 for t>100. The inverse has the same properties. (The estimates follow, for example, from arctan(2/t) between 1/t and 2/t for t≥1, and sin r≥r/2 for these small r.)

As k→∞, x=a E_11+O(a⁻¹) and x⁻¹=a E_22+O(a⁻¹), so choose small fixed disjoint intervals around e₁,e₂ avoiding the h intervals. For all sufficiently large k, x and inverse map complements of their repellers into these intervals with uniform norm expansion >1. There is an unused real open interval for more domains.

### Finite p place

For hyperbolic g∈SL₂(Q_p) its tree translation length in edges is 2log_p |tr(g)|_p when |tr(g)|_p>1 (eigenvalues have opposite nonzero valuations and the split axis is the line joining their eigenpoints). Direct trace computation gives

ℓ_p(h)=4e,
ℓ_p(x)=ℓ_p(x⁻¹h)=2k,
ℓ_p(xh)=2k+4e.

Indeed tr(h)=2+t², tr(x)=tr(x⁻¹h)=a+a⁻¹, and tr(xh)=(1+t²)(a+a⁻¹). Since t has p-norm p^e and a=p^k, these have the asserted valuations.

The elementary tree axis product rule implies h and x have axes sharing a finite segment of length 2e when k>2e. Recall the rule: disjoint axes give product length sum plus twice their distance, in both orientations; if axes overlap and translations align the product length is the sum; in the opposite orientation for overlap shorter than both lengths one subtracts twice the overlap, whereas overlap at least the shorter length gives opposite product length at most the absolute length difference. This follows by tracing the two translated axis segments and canceling their common oppositely oriented segment; the same bound applies to a common ray. Here one product length is exactly the sum, the other 2k is strictly greater than |2k−4e| and strictly less than the sum, forcing the finite overlap 2e.

Choose the midpoint o' of the overlap, at distance e from its endpoints. In each axis take the two open-ended boundary half-tree domains continuing past the corresponding overlap endpoint (toward its own attracting and repelling ends). All four domains are disjoint. In a lattice norm at o', an isometry hyperbolic along that axis has expansion factor p^(ℓ/2) in its attracting eigenvector and reciprocal in its repelling vector. Directions outside its repelling half-tree have expanding-coordinate proportion at least p^(−e) (the eigenbasis gives the apartment lattice norm at o'). Thus h expands at least p^e, and x at least p^(k−e), both >1. Their outputs lie in the corresponding attracting half-tree because translation length exceeds the overlap length. The same holds for inverses. Equivalently these facts follow from the tree Busemann norm formula for a direction ξ: the logarithmic norm expansion is half the distance from o' to g⁻¹o' minus the common-ray initial length with ξ. Outside the repelling domain that initial length is at most e. A midpoint vertex of either parity admits such a lattice norm; changing from the standard norm is harmless.

The domains can be chosen fixed for all sufficiently large k: x has eigenlines e₁ and [−t/(a²−1):1], the second tending p-adically to [t:1]. The relevant finite tree segments and departing directions stabilize under convergence to distinct boundary endpoints; the real endpoints similarly converge as above. There are unused p-clopen domains because interior vertices of the shared segment (length ≥4) have branches away from it, and all four chosen domains extend outside that segment.

### Add both conjugators

Select four further pairwise disjoint projective neighborhoods at each place inside the unused open region. Use §2 to choose g₁,g₂ with those attracting/repelling neighborhoods and strict uniform expansion >1 at both places. For fixed M they can be selected once for all sufficiently large k, because the h,x domains just selected are fixed.

Every nonempty reduced word in h,x,g₁,g₂ and their inverses sends a direction outside all domains into the attracting domain of its first letter, with norm expanded by a fixed factor >1 at each step (take the minimum of the finitely many expansion factors). This proves freeness and discreteness at both places. Every nonidentity word is conjugate to a nonempty cyclically reduced word whose powers grow exponentially in norm, so cannot be unipotent, nor an elliptic in either local group. In particular F_k is rational NIU and its intersection with SL₂(Z) is trivial, since no nonidentity element is p-integral (such an element's cyclic powers would be bounded). Moreover F_k contains nontrivial h∈SL₂(Z[1/p]), so the minimal infinite support is S={p}.

We have therefore obtained the promised internal two-factor identity

**h = g₁ b₁ g₁⁻¹ g₂ b₂ g₂⁻¹,      b_i∈F_k∩SL₂(Z[1/p]), b_i≡I mod M,**

with **D_out(g₁)D_out(g₂)=M** exactly the improved lower bound, and each inner translation length unbounded as k→∞. For fixed M even g₁,g₂ can be held fixed (full rational heights, real and p norms fixed), so the inner length growth is not due to increasing conjugator cost. The groups F_k vary with k; the construction does not assert that all x(a) coexist in one NIU group (they share e₁ with differing other eigenlines and would indeed create unipotents if both included).

## 4. Add full complementary density without losing the p-certificate

For any single choice of k and M above, we may extend F_k to a countable free p-discrete NIU group L with real density and full joint finite density outside p, preserving the displayed identity. Use the p-reserved ping-pong construction of c09e287: enumerate all basic opens in the product of real and finite adelic factors outside p; choose a rational base matrix in each; choose pairwise disjoint new p-ping-pong domains in an unused clopen region of the existing p-domains. Multiply the base matrix by rational parabolic double shears using s=M_i/p^j, with fixed numerator divisible by all prescribed outside congruence powers and j sufficiently large. It stays in the prescribed outside open (including real because s→0 real), while at the reserved p the quadratic leading term dominates and gives arbitrarily strong strict expansion in the same lattice norm used above. All added generators and their inverses have expansion at least a uniform factor >1 outside their disjoint repellers; the existing four generators have this already. Thus every reduced word and every cyclically reduced power retains the real-independent p-NIU certificate.

L is now real-dense and dense on all complementary finite factors, with Γ=L∩SL₂(Z)=1 and minimal support S={p}. It has the full support product relation and every complementary prime is p-good because L itself is p-discrete; thus the tempered-support estimates of 222d6f3 apply. Its critical p-mass is finite by the weighted ping-pong word count (choose each newly added generator weight rapidly growing; the initial four expansions suffice for a finite critical mass after, if necessary, taking larger p separation/parameters; alternatively apply the residual tree transience theorem f2c2108 with real-dense L commensurating its p-discrete A). In particular this exact cancellation is compatible with the support and mass structure studied there.

The subgroup is nevertheless not p-dense, and is free with many finite quotients. It is not a Springer counterexample and is not in the multi-prime crossover regime. Its role is to separate the sharp complementary cost and arbitrarily long inner translation lengths from any inference of impossibility based solely on NIU, p-discreteness of the residual factors, support factorization, or their upper critical-mass bounds.

## 5. Precise limitation

The improved trace divisibility cost of 4521611 is sharp, even for actual rational NIU groups with p-discrete residual support. No inequality of the form "bounded complementary conjugator cost (or even fixed conjugators) forces bounded combined inner translation lengths" can hold uniformly across such groups and identities. Here two very long hyperbolic factors cancel to a fixed target at exactly the minimum complementary denominator cost.

The missing additional ingredient in a Springer proof is not an algebraic prohibition of these two-factor cancellations; it must use the **single fixed group's** full local density (including residual p), perfectness/no finite quotients, or representation uniqueness to force a restriction not satisfied by the models. We have not found such a restriction. The fixed-group simultaneous width-five model of topology2 addresses a complementary aspect; this note supplies exact two-factor cost saturation with explicit rational matrices and all-word NIU certification.
