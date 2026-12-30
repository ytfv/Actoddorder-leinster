# Reserved finite-place Schottky: dense real and full complementary adeles, all-word nonsplit

## Theorem

Fix any prime p. There exists a countably generated free subgroup K≤SL₂(Q) with the following simultaneous properties:

1. Its diagonal projection to G_out=SL₂(R) × SL₂(A_f^{(p)}), the full restricted product of all finite local factors except p together with the real factor, is dense.
2. It is discrete and unbounded in SL₂(Q_p).
3. Every nonidentity element has distinct eigenvalues and neither eigenvalue is rational. In particular K contains no nonidentity unipotent and no noncentral rational-split semisimple element.
4. It is Zariski dense and unbounded at every finite prime.

The construction has an exact all-word certificate (not a finite search) and allows arbitrary prescribed outside-p target neighborhoods, including nonintegral finite local targets. It is not a Springer counterexample: K is free, has many finite quotients, and is deliberately discrete at the reserved prime p.

## 1. Elementary density of rational matrices outside p

For clarity the construction uses only the elementary strong approximation of SL₂ away from p, proved here in the precise form needed.

First consider finitely many primes q≠p and chosen local field targets x_q∈Q_q, a real target x∞, and specified approximation neighborhoods. Let L be a positive integer supported on these q and large enough that L x_q∈Z_q for all of them. For N large, choose an integer m satisfying the requisite congruences
    m ≡ L p^N x_q (mod q^{k_q})
with sufficiently large fixed k_q to meet the requested q-adic precision after division by Lp^N. The right sides are integral, and the Chinese remainder theorem gives a residue class modulo Q=∏q^{k_q}. Varying m in that class gives real mesh Q/(Lp^N), tending to zero, so one can also approximate x∞. The rational m/(Lp^N) is integral at every prime outside the chosen q and p. Thus Q is dense in the additive outside-p restricted product, with the required integrality elsewhere.

Every SL₂ matrix over a field is a finite product of upper and lower elementary unipotents E(x),F(y), by Gaussian elimination (diagonal units are also products of elementary matrices). For finitely many given local matrix targets, concatenate their local decompositions and pad with identity parameters at the other local places. Approximate every elementary parameter simultaneously by the preceding rational additive construction. The resulting rational product approaches all specified matrix targets and is integral at all other finite primes except p. Hence the diagonal SL₂(Q) is dense in G_out.

## 2. Prescribing complementary targets while imposing p-adic Schottky dynamics

The outside-p restricted product is second countable, so enumerate a countable basis of nonempty open subsets U_i, i≥1. Choose γ_i∈SL₂(Q) whose outside-p projection lies in U_i, by §1. Choose an identity neighborhood V_i in G_out such that γ_i V_i⊂U_i. It suffices for the corrections below to lie in V_i.

In P¹(Q_p), choose countably many pairwise disjoint nonempty clopen balls in pairs C_i⁺,C_i⁻. This is possible by taking disjoint balls tending to an accumulation point; each contains infinitely many rational projective lines. Choose two distinct rational lines ℓ_i,ℓ_i' such that γ_i ℓ_i∈C_i⁺ and ℓ_i'∈C_i⁻. Pick P_i∈GL₂(Q) with columns spanning ℓ_i and ℓ_i'. There is no determinant-one requirement for the conjugating matrix P_i.

Let m_i be a fixed positive integer coprime to p. Choose it divisible by sufficiently high powers of all finite primes q≠p at which P_i or P_i⁻¹ has denominators or V_i specifies a nontrivial congruence condition. Set u_N=m_i/p^N and
    δ_{i,N}=P_i E(u_N)F(u_N) P_i⁻¹,
    G_{i,N}=γ_i δ_{i,N}.
Here E(u)=[[1,u],[0,1]], F(u)=[[1,0],[u,1]], so
    E(u)F(u)=[[1+u²,u],[u,1]].
As N→∞, u_N→0 in R. At each q≠p its valuation is v_q(m_i), independent of N. Thus by the initial choice of divisibility of m_i, the corrections δ_{i,N} are integral at every q≠p and satisfy the specified q-adic closeness to identity uniformly in N. At all remaining primes P_i,P_i⁻¹ and u_N are integral automatically. At real infinity δ_{i,N}→I. Consequently for all sufficiently large N the outside-p projection of G_{i,N} lies in U_i.

There are fixed budgets, independent of N for all sufficiently large N:
- R_i≥1 bounding the real operator norms of G_{i,N} and its inverse, since δ_{i,N}→I in R;
- an integer D_i≥1 prime to p clearing all outside-p denominators of entries of G_{i,N} and its inverse, since δ_{i,N} and its inverse are integral at q≠p and γ_i is fixed.

At the reserved prime p we instead have |u_N|_p→∞. In p-adic matrix entries,
    G_{i,N}/u_N² → γ_i P_i E_11 P_i⁻¹,
    G_{i,N}⁻¹/u_N² → P_i E_22 P_i⁻¹ γ_i⁻¹.
These are nonzero rank-one matrices. The forward limit has image γ_iℓ_i in C_i⁺ and kernel ℓ_i' in C_i⁻. The inverse limit has image ℓ_i' in C_i⁻ and kernel γ_iℓ_i in C_i⁺.

Use the max norm on Q_p². On unit vectors whose lines are outside the respective repelling ball, a limit rank-one map has norm bounded below by a strictly positive constant: the domain is compact and avoids its kernel. Uniform convergence implies that for large N, G_{i,N} maps the complement of C_i⁻ into C_i⁺ and expands all vectors there by an arbitrarily large factor; its inverse does the reverse. The image inclusion follows because normalized images converge projectively and uniformly to the appropriate line in the clopen attractive ball. More explicitly, the lower bound is a fixed positive constant times |u_N|_p².

Choose N_i large enough to ensure all the outside conditions and both p-adic mapping properties, and choose a real expansion lower bound E_i satisfying
    E_i > 4 R_i D_i
for both G_i=G_{i,N_i} and G_i⁻¹ on their allowed complements. This is possible since the p-adic expansion tends to infinity whereas R_i,D_i are fixed. This completes the construction generator by generator, without any dependence on finite approximations to word relations.

## 3. p-adic all-word trace certificate

Let W=L_1…L_m be any nonempty cyclically reduced abstract word in the letters G_i^{±1}. Act right-to-left. Denote by C_L the attractive ball of a letter and C_{L⁻¹} its repelling ball. Since cyclic reduction ensures every successive turn, including last-to-first, avoids the inverse letter, W maps C_{L_1} into itself and expands every vector on that ball by at least
    E(W)=∏_{j=1}^m E_{i_j}.

To justify an eigenline without an archimedean fixed-point argument, equip P¹(Q_p) with its standard chordal metric
    d([v],[w])=|det(v,w)|_p/(||v||_p ||w||_p).
For determinant-one matrices G, the wedge numerator is unchanged, so on an allowed input domain the Lipschitz constant is at most E_i⁻². Thus W is a strict contraction of the complete compact ball C_{L_1} into itself, with Lipschitz constant at most E(W)⁻². Banach's fixed point theorem gives a Q_p eigenline. For a nonzero vector on it, Wv=λv with
    |λ|_p ≥ E(W)>1.
Its other eigenvalue is λ⁻¹. By the ultrametric inequality, the trace has exactly the larger absolute value:
    |tr W|_p=|λ|_p≥E(W)>∏_{j=1}^m (4 R_{i_j}D_{i_j}).

Hence tr W is never zero or ±2, and every nonempty cyclically reduced word evaluates nontrivially. Any nonempty reduced word is conjugate to one of these, and trace is conjugation invariant. Thus the group K=<G_1,G_2,...> is faithful free on this countable generating set. All nonidentity words have p-nonintegral trace; in particular K∩SL₂(Z_p)={I}, so K is discrete in SL₂(Q_p). The same eigenvalue comparison shows no nonidentity unipotent and p-unboundedness.

## 4. All-word exclusion of rational eigenvalues

Consider a cyclically reduced nonempty word W, and write its trace a/b in lowest terms, with b=p^k b_out, gcd(p,b_out)=1. By §3, p^k=|tr W|_p≥E(W). By the outside-denominator budgets,
    b_out ≤ ∏ D_{i_j}.
By the real norm budgets,
    |tr W|_∞ ≤ 2 ||W||_∞ ≤ 2∏ R_{i_j}.

Suppose W had rational eigenvalues. They are r/s,s/r for coprime nonzero integers r,s (choose s>0). Then
    tr W=(r²+s²)/(rs).
This is already reduced in absolute denominator, because gcd(r²+s²,rs)=1. Thus |rs|=b=p^k b_out. Exactly one of r,s is divisible by p, and that one carries all p^k; its absolute value is at least p^k. The other has absolute value at most b_out. Since the two eigenvalues are real reciprocal numbers with the same sign,
    |tr W|_∞=|r/s|+|s/r| ≥ p^k/b_out
       ≥ E(W)/(∏D_{i_j}) > 4^m ∏ R_{i_j}.
This contradicts the preceding real upper bound 2∏R_{i_j}. Hence no nonempty cyclically reduced word has rational eigenvalues, and neither does any nonidentity word by conjugation. Distinctness of the eigenvalues already followed from the p-adic expanding eigenline.

Note that this argument does not require any real hyperbolicity: some words may be elliptic in SL₂(R). The real norm is used only as an upper budget, and the p-adic expansion as a lower bound. The exact reduced-denominator identity for rational reciprocal eigenvalues is what couples the two places.

## 5. Density and scope

Each G_i lies in the selected U_i outside p. Consequently the set of generators, and therefore K, is dense in G_out. In particular K is real dense and each finite local projection other than p is dense, hence unbounded. At p it is discrete unbounded as proved; real density implies Zariski density. The group is countable, not finitely generated.

The full complementary density is genuinely joint, not merely separate local density, because the construction hits a basis of the restricted product including the real factor and simultaneous finitely many q-adic conditions with integrality elsewhere. The p-adic cones need only be pairwise disjoint; no uniform lower bound independent of i was used, since each generator was chosen and its expansion budget enforced individually on the full complement of its repelling cone.

This gives a stronger all-word countermodel to attempts to force a rational-split element from real density, finite-complement adelic density and unboundedness at every finite prime. These properties coexist with NIU and complete absence of rational-split nonidentity elements. Perfectness, absence of finite quotients, and the Springer representation uniqueness remain absent (K is free). It does not give a group indiscrete at the reserved p and hence does not refute the conditional Greenberg–Shalom obstruction established in the previous note.
