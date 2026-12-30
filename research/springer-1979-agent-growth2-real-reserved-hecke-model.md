# A full finite-adelic-density countermodel to Hecke-implied geodesic recurrence

2026-12-30. This is an explicit boundary model for the new balanced partner count (9aa4840). It has full finite-adelic density, exact spherical Hecke algebra, and a genuine L² spectral gap for each prime Hecke operator, but its partner geodesics uniformly escape at arbitrarily rapid prescribed logarithmic rate. It fails **real density and absence of finite quotients**, so is not a Springer counterexample and does not settle whether the full Springer hypotheses imply recurrence.

## 1. Construction

Given constants A>0 and ε>0, there exists a countably infinite-rank free NIU group H≤SL₂(Q) such that:

- H is dense in SL₂(A_f) (all finite places jointly);
- H is discrete in SL₂(R);
- Γ=H∩SL₂(Z) is dense in K=∏_p SL₂(Z_p);
- the two rational H-orbits of [1:0] and [0:1] are free and disjoint, so there is an H-equivariant partner bijection;
- every h∈H has
  δ_R(h[1:0],h[0:1])≤den(h)^(−2A),
  where δ_R uses Euclidean vector norms and den is the least positive common matrix-entry denominator;
- #{h∈H:primitive matrix height(h)≤T}=O_ε(T^ε).

This is constructed by reserving the real place for ping-pong, instead of the omitted finite prime in c09e287. The construction is included to make the denominator control exact.

Enumerate a countable basis (U_i) of nonempty opens in SL₂(A_f). Pick rational h_i∈U_i. This uses ordinary strong approximation, or the elementary density proof: shrink a basic box at finitely many places so lower-left entries c are nonzero, use Gauss decomposition E((a−1)/c)F(c)E((d−1)/c) when the matrix entries are a,b,c,d and determinant is one; approximate the three scalar coordinates by rationals integral outside these finitely many primes using the Chinese remainder theorem with a common denominator supported there. Then outside the specified primes the elementary matrices are integral.

Choose pairwise disjoint closed projective real intervals B_i^+, B_i^−, all lying inside one proper affine interval avoiding [1:0],[0:1]. Choose rational directions a_i∈int B_i^+, b_i∈int B_i^−, avoiding h_i b_i=a_i projectively, and use primitive integer column representatives with these names. For v a column put ℓ_a(v)=det(a,v), N_a=aℓ_a. Then N_a²=0 and I+sN_a is determinant one, with inverse I−sN_a, integral for integer s.

Let M_i be an integer divisible by sufficiently large powers of the finitely prescribed primes defining U_i, and consider

g_i(s)=(I+s N_{a_i}) h_i (I+s N_{b_i}),  s∈M_i Z.

For every such s, after fixing M_i sufficiently divisible, g_i(s) stays in U_i: its integral shear factors are as close to identity as needed at the specified primes, and integral everywhere else. More precisely one may first shrink to a basic neighborhood of h_i contained in U_i. At each finite prime p, left/right multiplication by matrices in SL₂(Z_p) preserves max-entry p-norm (apply the inverse for reverse inequality). Thus **den(g_i(s))=den(h_i)=d_i**, independent of the size of s.

At the real place,

g_i(s) = h_i+s(N_{a_i}h_i+h_i N_{b_i})+s²ℓ_{a_i}(h_i b_i)a_iℓ_{b_i}.

The last coefficient is nonzero. On all vector directions outside int B_i^−, |ℓ_{b_i}(v)|≥c_i||v|| with c_i>0 by compactness of the unit sphere away from the line b_i. Hence the quadratic rank-one term dominates the remaining terms uniformly as |s|→∞: output direction lies in int B_i^+, and output Euclidean norm is at least any desired e^{L_i} times input norm. The inverse has analogous leading term s²N_{b_i}h_i⁻¹N_{a_i}≠0. It sends directions outside int B_i^+ into int B_i^−, expanding norm by at least e^{L_i}. Choose a large positive integer multiple s_i of M_i realizing both. Let g_i=g_i(s_i).

The weights L_i can be chosen arbitrarily large **after** d_i is fixed. Choose L_i≥A log d_i, L_i≥1, and 2Σ_i exp(−ε L_i)≤1/2.

Every reduced nonempty word w in the g_i^±1 sends either initial line outside all B_i^± into the attracting interval of its leftmost letter. Moreover, applying the letters from right to left, at each step the current direction is outside that letter's repelling interval (because the word is reduced and the intervals disjoint). So for either standard unit vector e_j,

||w e_j|| ≥ exp(L(w)), where L(w) is the sum of the letter weights.

This proves freeness, the two orbits free and disjoint, and real discreteness (nonidentity words have operator norm at least e). Every nonidentity element is conjugate to a nonempty cyclically reduced word, whose kth power has norm growing exponentially in k; fixed conjugation distorts norms by a bounded factor. Thus H has no nonidentity unipotents, which would have at most polynomial norm growth of powers. The H-image also excludes −I by the same real norm bound.

The construction meets every U_i, hence full finite-adelic density. Since K is open, Γ=H∩K is dense in K. The group is free of countably infinite rank and has many finite quotients, so it fails the no-finite-quotients hypothesis of Springer.

For primitive rational matrix height one has height(w)≥max-entry real norm(w)≥||w||_op/2≥exp(L(w))/2. The weighted word estimate ∑_w exp(−εL(w))≤2 follows by summing over all words (including unreduced) as a geometric series. Hence the asserted O(T^ε) height count.

## 2. Uniform geodesic escape in every adelic coset

Because det h=1 and the two standard vectors have unit determinant,

δ_e(h[1:0],h[0:1])=1/(||h e_1||·||h e_2||)≤exp(−2L(h)).

Denominator is submultiplicative, and den(g_i⁻¹)=den(g_i)=d_i, so log den(h)≤sum of log d_i over its reduced word ≤L(h)/A. Therefore the displayed chordal gap is ≤den(h)^(−2A). The same inequality applies to **every Γ-left translate γh**, and den(γh)=den(h) since γ integral unimodular. By the real geodesic distance/chordal identity of 9aa4840, their distance from i is at least 2A log den(h)−O(1).

Consequently, every rational partner geodesic represented by a left adelic coset of denominator d has minimum projected distance from the basepoint in Γ\H² ≥2A log d−O(1), not merely a density-one subset. The constant A can be any prescribed positive number in constructing the model. It is therefore impossible to deduce geodesic return from finite-adelic density alone.

## 3. Exact Hecke algebra and congruence expansion

The left coset map Γ\H→K\SL₂(A_f) is bijective: injectivity follows by intersection H∩K=Γ; surjectivity by openness of K-cosets and H-density. The double-coset map is also bijective. Indeed if h'∈H∩K h K, write h'=k₁ h k₂. Choose γ₂∈Γ in the open subset (h⁻¹Kh∩K)k₂ of K, using Γ-density. Then K hγ₂=K h k₂=K h', so h'∈Γ hΓ. Thus Γ\H/Γ identifies with K\SL₂(A_f)/K.

The convolution product of bi-Γ-invariant finite-double-coset-support functions on H is computed by the same discrete sums over single cosets as the K-spherical convolution on SL₂(A_f) (normalize Haar K=1). These sums agree under the bijection. In particular the spherical Hecke algebra, its support relations, all local structure constants, and all finite coset-degree counts are exactly those of the full finite adelic group.

Moreover Γ is Zariski dense since its p-adic closure is SL₂(Z_p). Take any fixed finitely generated Zariski-dense Γ₀≤Γ (for example choose finitely many elements in an open principal congruence compact generating its Frattini quotient at one p). Its integral generators satisfy the hypotheses of the standard congruence expansion theorems: Bourgain–Varjú, *Expansion in SL_d(Z/qZ), q arbitrary*, https://arxiv.org/abs/1006.3365; or single-prime uniform super-approximation by Salehi Golsefidy, https://arxiv.org/abs/1602.00403. In particular the congruence images of this fixed Γ₀ have uniform expansion. The theorem concerns its actual finite images, not an unsupported assertion of surjectivity at every modulus. Hence even authentic finite congruence expansion coexists with the uniform real escape above.

## 4. Genuine L² gap of every prime Hecke averaging operator in this model

In fact the model supplies a gap for the Hecke representation itself on the infinite-volume real quotient X=Γ\SL₂(R). This detail distinguishes failure of positive compact returns from mere absence of a spectral-gap theorem.

Because H is real-discrete and Γ≤H, X covers Y=H\SL₂(R) with discrete fibers Γ\H. Choose a measurable fundamental domain for H and use its Haar measure to disintegrate Haar on X into counting measure on each fiber, indexed by Γ\H. The normalized Hecke averaging operator at p (double coset with p-norm p and integral at all other places) preserves each fiber over Y, since its left multipliers are in H. In fiber coordinates the operator is the normalized spherical averaging operator on K\SL₂(A_f), by the coset isomorphism just proved.

Identify K_p\SL₂(Q_p) with the even-parity vertices of the (p+1)-regular Bruhat–Tits tree by K_p t↦t⁻¹o. The Hecke coset at norm p sends a vertex to the uniform sphere of distance two, of cardinal p(p+1). The other local coordinates are fixed. If P denotes simple normalized neighbor averaging on the whole tree, then its distance-two spherical averaging is

S₂=((p+1)/p) P² − (1/p)I.

The standard elementary bound ||P||₂≤2√p/(p+1) follows by orienting the tree toward any end (each vertex has one parent and p children) and bounding each unoriented edge quadratic form 2|f(parent)f(child)| by |f(parent)|²/√p+√p|f(child)|². Summing gives adjacency norm ≤2√p, and dividing by p+1 gives the P bound. By selfadjoint functional calculus,

||S₂||₂≤max(1/p,4/(p+1)−1/p)=(3p−1)/(p(p+1))<1.

This remains true on the even-parity subspace, then on the restricted adelic coset product (act independently on the p-coordinate), and finally after integrating over the base Y. Thus the genuine normalized prime Hecke averaging T_p on L²(X) satisfies

**||T_p||₂ ≤ (3p−1)/(p(p+1)) < 1.**

The formula concerns the full infinite-measure L² space; constant functions are not in that space. For finite-measure sets B,C⊂X this gives

|⟨T_p^k 1_B,1_C⟩| ≤ [(3p−1)/(p(p+1))]^k sqrt(m(B)m(C)).

So strong decay of Hecke correlations in an infinite-volume quotient coexists with complete escape, rather than forcing recurrence. It is not convergence toward a finite invariant probability. The example rules out an implication from the algebra of Hecke correspondences, finite congruence expansion, or even an abstract prime Hecke L² gap **alone** to the compact return needed in 9aa4840.

## 5. Exact limitation

This H is discrete at the real place, whereas Springer would force real density in the hard case. It has abundant finite quotients. It does not meet those two crucial hypotheses, and no assertion is made that an NIU group with all the Springer properties exists. The model only separates the finite-adelic/Hecke input from the needed real recurrence input. Any proposed proof from Hecke expansion must explain where real density, the restriction on finite quotients, or full representation uniqueness enters to rule out this type of escape.

The construction also does not rule out a recurrence theorem that uses joint real and finite local dynamics in a way impossible in a real-discrete group. That remains the appropriate missing bridge.
