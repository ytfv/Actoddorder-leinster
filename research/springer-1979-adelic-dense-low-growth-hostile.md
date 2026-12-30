# Full finite-adelic density can coexist with arbitrarily small integral growth

30 December 2026. Hostile model targeting the finite-adelically dense branch of Springer 19.79. This is not a counterexample to the conjecture: the constructed groups are free and real-discrete, and do not have the required complex irrep uniqueness.

**Proposition.** For every ε>0 there exists a countably generated free subgroup F≤SL₂(Q) whose closure in SL₂(A_f) is the full group, such that every nonidentity element is real hyperbolic and

    Σ_(g∈F) ||g||^{-ε} < ∞

for the Euclidean operator norm. In particular Γ=F∩SL₂(Z) is congruence-dense in ∏SL₂(Z_p) yet its integral matrix height-growth exponent is at most ε. This shows that all finite congruence fibers, even combined with full finite-adelic density and no unipotents, do not by themselves force the growth threshold >1 used in the conditional arithmeticity argument.

## Construction

The finite adelic group is second countable: it is a countable union over finite prime sets of finite products of second-countable local groups times countable products of compact second-countable groups. Enumerate a countable open basis of nonempty sets O_i, i≥1.

Each O_i contains a rational matrix g0: for a basic open condition only finitely many primes S are constrained beyond integrality, and Z[1/S] is dense in the product of the Q_p, p∈S, by CRT after clearing denominators. At every selected prime write the target SL₂ matrix as a finite product of elementary matrices, using Gaussian elimination (row interchange is an elementary product). Pad the factorizations by identities to a common alternating list of upper/lower elementary factors, then approximate each parameter simultaneously by Z[1/S]. The resulting rational matrix is in the prescribed neighborhoods and is integral outside S. This proves density of SL₂(Q) in the finite adeles directly.

Choose pairwise disjoint closed nondegenerate intervals A_i,R_i in RP¹, with a common open interval outside all of them. Choose rational lines a∈int A_i and r∈int R_i satisfying g0(r)≠a; this excludes only one choice for a. For any rational line ℓ take primitive integral vector v=(v₁,v₂) spanning it and set N_ℓ=v(-v₂,v₁). This is a nonzero integer nilpotent with image and kernel ℓ; N_ℓ²=0 and det(I+tN_ℓ)=1.

Choose positive integer m such that principal congruence subgroup K(m) of K_f=∏SL₂(Z_p) satisfies K(m) g0 K(m)⊂O_i. This is possible because K(m) form an identity neighborhood basis within compact-open K_f and multiplication is continuous. For integers n>0 put

    g(n)=(I+mn N_a) g0 (I+mn N_r).

Both multipliers belong to K(m), hence g(n)∈O_i. As n→∞, n^{-2}g(n)→B=m² N_a g0 N_r, a nonzero rank-one matrix with image a and kernel r. The nonzero assertion follows exactly from g0(r)≠a. The projective action of g(n) therefore converges uniformly to a on the compact complement of int R_i; the inverse action converges uniformly to r on the complement of int A_i, since g(n)^{-1}=adj(g(n)) and the 2×2 adjugate is linear, sending B to a rank-one matrix with image r, kernel a. Thus for all sufficiently large n, the two maps send the respective complementary sets strictly into int A_i and int R_i.

In angular metric on RP¹, the derivative in absolute value of the projective action of a determinant-one real matrix M at the line of a unit vector v is ||Mv||^{-2}. To verify, parametrize the unit circle by angle θ and differentiate the image angle: the determinant of Mv and Mv' equals det(M)=1, and division by squared image length gives the expression. The rank-one limits imply that the angular derivatives of both g(n) and its inverse can be made as small as desired uniformly on their corresponding complements, since the norms of the images of unit vectors there grow uniformly like n². Fix weights w_i>0 so

    Z = 2 Σ_(i≥1) exp(-ε w_i/2) < 1.

Choose n large enough additionally to make each of those derivative bounds ≤exp(-w_i), and choose that g_i=g(n) as the i-th generator.

## Consequences

F=<g_i> intersects every O_i, so is dense in the entire finite adelic SL₂ group. Ping-pong with the disjoint intervals proves freeness and every nonidentity element real hyperbolic: a cyclically reduced word maps its first attracting interval strictly into itself and its inverse maps its own first attracting interval strictly into itself; these intervals are disjoint, giving two distinct fixed projective lines. The word cannot be projectively the identity by strict inclusion. The common outside open interval also proves discreteness in SL₂(R), since every nonempty reduced word sends a fixed point x_* in that interval into one of the selected intervals.

For any reduced word w=g_{i_1}^{±1} ... g_{i_k}^{±1}, the derivative at x_* is bounded above by exp(-Σ_j w_{i_j}) by the chain rule: reducedness ensures each intermediate point lies outside the repelling interval of the next applied generator. The operator norm is at least the norm of the image of a unit vector spanning x_*, hence at least exp(Σ_j w_{i_j}/2). Consequently the sum of ||w||^{-ε} over reduced words of length k is bounded by Z^k (summing over all words only increases the bound). Total sum including identity is finite.

Because K_f is open, F∩K_f=Γ is dense in K_f. In particular Γ surjects onto every finite congruence image of SL₂(Z). Its counting function for norm ≤T is at most C_ε T^ε by the finite sum just proved. Equivalent max-entry height gives the same exponent.

The model lacks real density, perfectness, and representation uniqueness. It does **not** show that a genuine Springer candidate can have small integral growth. It identifies the precise extra work required: use the real-density and representation-rigidity hypotheses in a way that defeats this construction; relying only on congruence support, finite-adelic density, integrality of section, or absence of unipotents cannot force the desired trace-two witness.