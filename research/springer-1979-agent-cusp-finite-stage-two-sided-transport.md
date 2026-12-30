# Two-sided finite-index transport of every finite stage in one p-discrete rational group

**Status.** A counterexample to a finite-stage transport substitute for full commensuration, not to the Greenberg–Shalom hypothesis or the rational cusp-existence lemma. In the actual lemma one must commensurate the entire fixed group, not just larger and larger finitely generated subgroups with indices depending on the transport.

## 1. Statement

Fix distinct primes p,q. There exist an increasing chain of finitely generated torsion-free subgroups

    G_1 < G_2 < ... ≤ SL₂(Z[1/p]),     Λ=union G_j,

each free and Zariski dense, with Λ itself discrete in SL₂(Q_p), and rational matrices g_j→I in SL₂(Q_p), of increasing q-denominator depth outside {p}, and finite-index subgroups K_j≤G_j such that

    g_j K_j g_j⁻¹ ≤ G_{j+1},      g_j⁻¹ K_j g_j ≤ G_{j+1}.

Moreover g_j is a nonidentity rational unipotent, and

    G_{j+1} = G_j * (g_j K_j g_j⁻¹) * (g_j⁻¹ K_j g_j)

as a free product. Thus Λ has infinite rank, but a common finite index subgroup is transported in BOTH directions at every stage. For each fixed finitely generated F≤Λ, arbitrarily close rational g_j transport some common finite-index subgroup of F in both directions. In particular any finite list of fixed elements has simultaneous transported powers with a common exponent. None of this asserts g_j∈Comm(Λ).

## 2. Preliminary tree facts

Use the (p+1)-regular Bruhat–Tits tree T with the standard vertex o of SL₂(Z_p). Its compactification by ends has a compact topology on vertices and ends; vertices are isolated. Write C_G for the limit set of a discrete subgroup G in the boundary, and Q_G for the closure of G o in the compactification. Put

    P_G(s)=sum_{h∈G} exp(−s d(o,h o)).

We use the following elementary facts.

* A discrete subgroup acts with finite vertex stabilizers, since vertex stabilizers in SL₂(Q_p) are compact. Thus for any sequence of distinct elements, displacements tend to infinity. After a subsequence, h_n o and h_n⁻¹ o tend to ends alpha,beta in C_G; h_n converges uniformly to alpha on compact subsets of the compactification disjoint from beta. For vertices x the identity

      (h_n x | h_n o)_o = d(o,h_n o) − (x | h_n⁻¹ o)_o

  proves this, and the same follows for ends by taking ray limits. This proves proper discontinuity on the complement of C_G: only finitely many h translate one compact set there to intersect another such compact set. It also shows that accumulation points of distinct translates of a compact set off C_G belong to C_G.

* If a finitely generated torsion-free discrete G contains a nonabelian free subgroup, its minimal invariant subtree has finite quotient: take the invariant union of translates of finitely many segments from a vertex to generator translates, and then restrict to the minimal subtree. Every vertex of the latter is within bounded distance of G o. Consequently, if P_G(s)<∞, then C_G has upper box dimension ≤s/log p in the visual/chordal metric. Indeed, each end-ray has at depth n a vertex within bounded distance D of some h o with d(o,h o)≤n+D, uniformly in the ray. Its shadow of radius p^(−n+D) is one of at most P_G(s)exp(s(n+D)) such orbit shadows. This covers C_G with the required number of balls.

* A concatenation of tree geodesic segments with successive Gromov overlaps at most C, and all internal segment lengths >2C, has endpoint distance at least the sum of segment lengths minus 2C per transition. Erasing each overlap deletes at most C from each adjacent segment; no internal segment disappears, so there is no cascading backtracking. The last segment may be short.

Choose s=(log p)/20. A base free Schottky group F≤SL₂(Z[1/p]) can have P_F(s)<∞: take

    A=[[1,0],[1,1]], B=[[2,3],[1,2]],
    a=A diag(p^ell,p^(-ell)) A⁻¹,
    b=B diag(p^ell,p^(-ell)) B⁻¹,

with ell sufficiently large. Their four oriented endpoints 0,1,3/2,2 are distinct; their axes pass through o since A,B fix it. Every letter has displacement 2ell, and successive reduced-letter overlaps are uniformly bounded by a constant C0 independent of ell (the overlaps of the rays to four distinct ends). A reduced word of length n therefore has displacement ≥2ell n−2C0(n−1), so is nonidentity for ell>C0; this also proves discreteness and freeness. There are at most 4·3^(n−1) such words, giving P_F(s)<∞ for ell large. It is Zariski dense because proper algebraic subgroups of SL₂ are virtually solvable. Set G_1=F.

## 3. Generic short rational translations separate three limit sets

Let G be any stage already constructed with P_G(s)<∞, and C=C_G. Its upper box dimension is ≤1/20. We may move a rational projective point outside C to infinity, by conjugating by a matrix P∈SL₂(Z) (extend a primitive integer column to a unimodular basis). This fixes o. In the new affine chart C is a compact bounded subset of Q_p with upper box dimension still ≤1/20.

There are arbitrarily small r∈Z_p such that both compact sets C+r and C−r are disjoint from C, and all their G-translates are pairwise disjoint (different sign or different group element). The conditions hold for almost every r in any ball about zero. Here is a measure-zero proof.

For C±r to meet C, r must lie in a translate-sign of the difference set C−C. Cover C by O(p^(delta n)) balls of radius p^(-n), for any fixed delta with 1/20<delta<1/4. The difference set is then covered by O(p^(2delta n)) balls of that radius, and has Haar measure zero.

For two translates of the new sets to meet, it suffices to investigate

    x+epsilon r = h(y+epsilon' r),     x,y∈C,
    h∈G, epsilon,epsilon'∈{1,−1},

excluding the tautology case h=1, epsilon=epsilon'. For h=(A z+B)/(C' z+D), after clearing the denominator the equation is a polynomial in r of degree at most two with leading coefficient C' epsilon epsilon' if C'≠0; this is fixed and nonzero. When C'=0 the coefficient of r is D epsilon−A epsilon'. It can vanish only for an affine map of slope +1 if the signs agree, or −1 if they disagree. A nonidentity affine map of slope +1 is a translation, hence projectively unipotent; it cannot belong to a p-discrete group because its p-power iterates approach the identity. A slope −1 affine map has projective order two, impossible in our torsion-free free group (its SL₂ lift has finite order). The identity with opposite signs gives a nonzero coefficient 2D epsilon. Thus every relevant polynomial is nonconstant with leading coefficient fixed and nonzero.

Cover x,y by the above balls and take representatives x_i,y_j∈C. For r∈Z_p satisfying the equation, the corresponding polynomial with representatives has absolute value ≤M_h p^(-n) by the ultrametric inequality, since x,y,r range over a bounded set. Factor this polynomial over an algebraic extension of Q_p. A sublevel set of this size is contained in at most two balls of radius O_h(p^(-n/2)) about its roots (linear case is even stronger); intersections of such balls with Q_p are empty or Q_p balls of the same radius. The union over O(p^(2delta n)) pairs of representatives has measure O_h(p^((2delta−1/2)n)), tending to zero. This proves each fixed bad condition has measure zero, and there are only countably many h and sign choices.

The resulting good conditions also hold in an open neighborhood of any good r. Indeed C±r are compact off C, so choose compact clopen neighborhoods N_+,N_- of them in the tree compactification off Q_G. By proper discontinuity only finitely many h can translate the preliminary union of neighborhoods to intersect itself. Shrink around C+r and C−r using their disjoint translates to remove these finitely many intersections, except the identity translate of each individual set. Thus all G-translates of N_+,N_- are pairwise disjoint. The sets C±r' remain inside them for r' sufficiently near r.

In particular choose good r=u/q^k with arbitrarily large k and u coprime to q, in any prescribed neighborhood of zero in Z_p. CRT gives such rationals in every p-adic ball: choose u mod p^N to place u/q^k in the ball, and u≠0 mod q. Return to original coordinates with g=P U(r) P⁻¹, where U(r)=[[1,r],[0,1]]. This is a rational unipotent fixing o; its q-denominator depth is k because P∈SL₂(Z_q), and it can be as close to I at p as desired. After returning charts, C_{g G g⁻¹} and C_{g⁻¹ G g}=g^± C_G are precisely the separated compact sets.

## 4. Quantitative free-product enlargement

Let Δ_±=g^± G g^∓. Both have the same finite Poincaré sum as G at o (g fixes o). The compact clopen N_± above contain their limit sets. By proper discontinuity, the closure of the union of all translates hN_sigma other than N_tau itself is disjoint from N_tau: any new accumulation of distinct translates belongs to C_G. Also Q_G is disjoint from each N_tau. It follows that there is a uniform finite C1 bounding all Gromov products between points of N_tau and points of

    Q_G ∪ {hN_sigma : (h,sigma) ≠ (1,tau)}.

Otherwise compactness and unbounded Gromov product would give a common boundary point of those disjoint compact sets.

The convergence fact in section 2 implies that, for all but finitely many k∈Δ_tau, k maps the complement of N_tau in the compactification into N_tau; Q_G is contained in that complement. Indeed a sequence of exceptions would have a subsequence with attracting and repelling limits inside C_{Δ_tau}⊂N_tau, contrary to uniform convergence on its compact complement.

Choose a common finite-index subgroup K≤G so deep that every nontrivial element of K_tau=g^tau K g^(−tau) (tau=±1) has the preceding contraction property and displacement >4C1+1. This is possible by residual finiteness of the free group G and avoidance of finite sets (including finite orbit balls). We additionally take K inside the principal congruence kernel modulo q^(2k), where k is the denominator depth of r. Then both K_tau lie in SL₂(Z[1/p]): writing each λ∈K as I+q^(2k)X with X∈M₂(Z[1/p]), conjugation by g and g⁻¹, each with q-denominator at most q^k, leaves all entries in Z[1/p].

The group G' generated by G,K_+,K_- is their free product by ping-pong: G carries Q_G into itself and permutes the disjoint translates of N_tau; a nontrivial K_tau element carries the complement of N_tau into it. Starting at o, any reduced word with a K_tau block sends o into one of the translates of N_+ or N_-, hence outside Q_G. Pure G words are nontrivial by induction. This proves the claimed free-product structure.

There is also a controlled Poincaré bound. Write a word with r nontrivial new-factor blocks as

    h_0 k_1 h_1 ... k_r h_r,

where every h_i∈G (possibly identity) and k_i∈K_{tau_i} is nonidentity. Between consecutive k_i blocks, either h_i is nonidentity or the signs differ, by free-product reducedness. Group into blocks h_(i−1)k_i followed by h_r. Their displacements are at least d(o,h_(i−1)o)+d(o,k_i o)−2C1, using (h_(i−1)⁻¹o | k_i o)_o≤C1. They are >2C1 by the choice of K. The inverse orbit point of each block lies in N_{tau_i}; the next block orbit point lies in h_i N_{tau_(i+1)}, disjoint from it, or Q_G at the final h_r. Successive backtracking is therefore bounded by C1. The tree cancellation estimate gives

    d(o,h_0 k_1 ... k_r h_r o)
      ≥ sum_i d(o,h_i o) + sum_i d(o,k_i o) −4 C1 r.

Summing the exponentials, and allowing all choices of blocks rather than only reduced choices, gives

    P_{G'}(s) ≤ P_G(s) / (1 − e^(4 C1 s) P_G(s)
                                (P_{K_+}(s)+P_{K_-}(s)−2)),

provided the denominator is positive. We can make the subtracted quantity as small as desired, since deep finite-index K can avoid arbitrarily large orbit balls and the tail of the absolutely convergent P_G(s) tends to zero. In particular take it ≤2^(−j−2) at the j-th step.

This proves G' discrete (finite Poincaré sum bounds the number of elements in each orbit ball) and torsion-free free, since it is a free product of free groups. It is finitely generated since K has finite index in finitely generated G. Thus its limit-set box dimension again satisfies the same bound ≤1/20, allowing the induction.

## 5. Iteration and what it proves

Choose at step j g_j→I with q-denominator depth increasing, as in section 3, and apply section 4 with the indicated geometric-series factor. Then

    sup_j P_{G_j}(s) ≤ P_{G_1}(s) product_j (1−2^(−j−2))⁻¹ <∞.

Since the groups are nested, P_Λ(s) is bounded by the same quantity (monotone union). In particular Λ is discrete at p, has no nonidentity unipotents, and remains in SL₂(Z[1/p]). It inherits Zariski density of G_1 and has infinite free rank by the repeated free-product inclusions. The two-sided stage transport statement follows directly.

The quantifiers are important. For each fixed j, no assertion has been established that the single g_j transports a finite-index subgroup of the entire Λ, or that its index on later stages is controlled. Indeed a uniform index bound on the common transported finite-index subgroups along g_j→I would be impossible: for fixed λ, a uniformly bounded positive power is transported, pass to a subsequence with fixed exponent, and discreteness forces equality for that power; two independent noncommuting hyperbolics then force the conjugator to be central. The construction permits indices to escape and makes no claim to full commensuration. A proof using only finite-stage, two-sided transportation without a uniform index bound cannot give the desired contradiction.

## 6. An obstruction to a uniform congruence-level upgrade

The model uses rational unipotents g_j outside Λ. There is a specific obstruction to upgrading it by imposing a fixed congruence level for each such commensuration.

Let Λ≤SL₂(Z[1/T]) be p-discrete Zariski dense, and let g∈SL₂(Q) commensurate Λ. Suppose gΛ(M)g⁻¹⊂Λ for a principal congruence subgroup Λ(M) of Λ (M coprime to the primes T), and suppose the integer powers of g are bounded in SL₂(Q_l) at every l outside T. Choose a deeper principal congruence level N such that, for all integers n,

    g^n Λ(N) g^(-n) ⊂ SL₂(Z[1/T])
    and all such conjugates are identity modulo M.

This is possible: outside a finite set of primes g itself is integral and its powers preserve integrality; at the remaining primes outside T the assumed boundedness provides uniform bounds for g^n and their inverses. Clear those bounds by a sufficiently deep congruence level, also deep enough at primes dividing M.

Induction on n≥0 now gives g^n Λ(N)g^(-n)⊂Λ: at each step the conjugated elements have already been shown to lie in Λ and are identity mod M, so the assumed one-step congruence transfer applies. If g has infinite order and is elliptic at p, some positive powers g^{n_j} tend to I at p by compactness of the cyclic closure. For four rational matrices forming a basis of M₂(Q) from the finite-index Zariski-dense Λ(N), their conjugates by g^{n_j} belong to Λ and tend to the original matrices, hence are eventually equal by discreteness. Thus g^{n_j} is scalar, impossible for an infinite-order determinant-one g.

In particular a rational unipotent g cannot give a commensuration containing a principal congruence kernel, since all its integer powers are bounded at each finite prime and some tend to I. In the exact Springer setting Λ=H∩SL₂(Z[1/T]), every g∈H provides congruence containment, by clearing denominators. For infinite-order p-elliptic g∈H it follows that its powers are unbounded at some prime outside T, hence its rational trace is nonintegral there: for determinant one in dimension two, integral trace implies powers bounded via the recurrence from Cayley–Hamilton (also for negative powers). This is a trace-denominator escape, not merely an entry-denominator assertion. It is an obstruction, not a contradiction. No uniform-index or uniform-depth estimate was derived from it.
