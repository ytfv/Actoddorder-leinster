# Shear representative escape and local boundary density

Status: exact quantitative bounds and a boundary-density lemma. No uniform bound on shear representatives, no fixed-core exotic character, no solution to Springer 19.79.

Let H<=SL2(Q) have full finite-adelic density and no nontrivial unipotents, and let Lambda=SL2(Z), Gamma=H intersect Lambda. For every rational q, the shear coset U(q)Lambda meets H by finite-adelic density and strong approximation. Use the max-entry matrix norm (or an equivalent operator norm) and define m(q)=min{norm(h):h in H intersect U(q)Lambda}, for q in Q intersect [0,1). A minimum exists since U(q)^-1 h is integral and bounded norm gives finitely many possibilities.

## 1. Quantitative escape lower bound

Choose h_q=U(q) gamma_q minimizing norm, with gamma_q in Lambda. If gamma_q=gamma_r for distinct q,r, then h_q h_r^-1=U(q-r) is a nontrivial unipotent in H. Thus q -> gamma_q is injective. Since q in [0,1), gamma_q has norm at most C m(q), C absolute.

There are O(R²) determinant-one integral matrices of max-entry norm at most R. Indeed the bottom row is primitive; if its max norm is the integer r>=1, there are at most 8r possible rows. For a fixed row (c,d), the solutions (a,b) of ad-bc=1 form one translate of the integer multiples of (c,d), so at most 1+2R/r lie in the top-row box. Summing gives O(R²).

Therefore
  #{q in Q intersect [0,1): m(q)<=R} <= C' R².
In particular for all q in p^-n Z/Z represented in [0,1), if R_n=max m(q), then R_n>=c p^(n/2). For each fixed alpha<1/2, the proportion of those p^n shears whose representatives have norm at most p^(alpha n) tends to zero exponentially. This is only a necessary escape condition, not a contradiction.

## 2. Matching type of exponential upper bound

Suppose H_p=H intersect SL2(Z[1/p]) is p-dense, as in the finite-adelically dense branch. Its action on the Bruhat–Tits tree is transitive on the even-type vertices. Pick a finite set E_p of elements of H_p mapping the base vertex v to each of its finitely many distance-two neighbors. Let C_p>=1 bound their operator norms. Every even vertex at distance 2n is reachable from v by a product of n elements of E_p: induct along a geodesic, translating the next distance-two move back to v. For q with denominator p^n, U(q)v is at distance <=2n. Hence some h in H_p with norm<=C_p^n maps v to U(q)v. As U(-q)h is integral at p and at every other prime, it belongs to Lambda. Consequently R_n<=C_p^n (up to fixed norm equivalence).

Combining with Section 1 requires C_p>=sqrt(p) asymptotically (for every such choice of distance-two representatives, using operator norm). In particular a uniform real bound on these finite local representative sets across arbitrarily large p would contradict NIU. No such bound follows from mere real and local density.

## 3. Strong boundary density near the real identity

Assume additionally that H_p is real dense. Then for EVERY xi in P1(Q_p) and every real neighborhood V of I, the set
  (H_p intersect V) xi
is dense in P1(Q_p).

Proof: choose distinct h_j in H_p tending to I in the real topology. Their p-components escape every compact set along a subsequence, because SL2(Z[1/p]) is discrete in SL2(R) x SL2(Q_p) (bounded matrices at both places give finitely many rational entries). By the p-adic Cartan decomposition, take a subsequence with compact Cartan factors convergent and Cartan displacement tending to infinity. Its action on the projective line converges pointwise to an attracting point eta away from one repelling point zeta. For any fixed gamma in H_p, gamma h_j gamma^-1 tends to I real. If gamma zeta != xi then gamma h_j gamma^-1 xi tends to gamma eta at p. The set of gamma eta with gamma zeta != xi is dense in the projective line: H_p is p-dense, and for every nonempty open target interval there is a p-open set of projective transformations sending eta into it while avoiding the one excluded image of zeta. If eta=zeta, just choose a target point distinct from xi, which is always possible in a nonempty open set of P1(Q_p). Thus every desired p-boundary neighborhood is attained by elements arbitrarily close to I real.

This is stronger than separate density: one can steer any single p-boundary point arbitrarily accurately using arbitrarily real-small elements. It does not imply simultaneous control of a finite p-vertex or of two independent boundary coordinates.

## 4. Why this does not yet force a shear

At the p-tree, the orbit U(Q_p)v lies in the horosphere of the rational point infinity through v. To land at distance L from v in this horosphere, the initial overlap of [v,hv] with the ray to infinity must be exactly L/2 (Busemann height zero). Boundary density only controls any fixed initial ray length; it gives no relationship between that length and the escaping displacement L. A sequence can converge on the boundary toward infinity while its horospherical height tends to +infinity, or the reverse. Hence the boundary lemma cannot substitute for an exact low-height or bounded-bottom-row argument.

Likewise the polynomial upper bound from p-tree transitivity has a prime-dependent constant C_p. Real density permits generation by arbitrarily real-small elements, but the number of such elements necessary to realize a prescribed p-distance-two move may grow arbitrarily as the real neighborhood shrinks. There is no justification for replacing C_p by 1+epsilon or by a fixed prime-independent bound.

The unresolved positive step remains: obtain infinitely many rational shear cosets with uniformly bounded real representatives, or connect forced shear escape to a nontrivial alternate finite-dimensional representation on a fixed core. The lemmas above do not do this.

## 5. Simultaneous boundary steering in a finite localization

The single-prime assumption in Section 3 can be removed. Suppose H_S=H intersect SL2(Z[1/S]) for a finite prime set S is real dense and dense in the product of its S-local groups (the latter follows from full finite-adelic density of H). Suppose Gamma is dense in the compact product of integral local groups, in particular surjects onto the product of reductions SL2(F_p) over p in S.

First, elements arbitrarily near I real have unbounded p-norm for each p separately. Otherwise choose a real neighborhood V0 on which the p-images are relatively compact. Define the germ cluster subgroup C_p as the intersection, over real neighborhoods V shrinking to I inside V0, of the p-closures of H_S intersect V. Compactness and the group operations show C_p is a compact subgroup; it is normalized by H_S, hence by its dense p-projection. A compact normal subgroup of SL2(Q_p) is central (topological simplicity modulo center). By compactness, for every p-open neighborhood of C_p, all sufficiently real-small H_S elements have p-image in that neighborhood. Thus the homomorphism H_S -> SL2(Q_p)/C_p is continuous for the real topology. It extends to the real closure SL2(R), by uniform continuity of a homomorphism and completeness of the local target. Connectedness of SL2(R) and total disconnectedness of the target make this extension trivial, contradicting dense p-image.

Next one can arrange simultaneous escape at all primes while staying arbitrarily near I real. Fix a finite set E of elements of Gamma representing all tuples in the finite product of reduction groups. For any A,B in SL2(Q_p), scale by powers of p to integral matrices A0,B0 of sup norm one. Their reductions are nonzero matrices; choose a determinant-one matrix gamma_bar over F_p such that A0_bar gamma_bar B0_bar is nonzero (move a nonzero vector in the image of B0_bar outside the kernel of A0_bar). For a lift gamma in SL2(Z_p), this ensures
  ||A gamma B gamma^-1||_p = ||A||_p ||B||_p.
Choose the reductions simultaneously for all p in S, using one gamma from E. Given any real neighborhood V and threshold R, choose for each p an element B_p arbitrarily close to I real with p-norm >R. Multiply these successively, conjugating each next element by one of E to ensure multiplicative norms at every p. Since E is fixed finite and S fixed, the original real neighborhoods can be chosen small enough that every such product lies in V. Each local norm is at least one, so the final element has local norm >R at all p.

Choose a sequence of these elements with real limit I and simultaneous local escape. Pass to simultaneous Cartan convergence subsequences, giving attracting and repelling pairs (eta_p,zeta_p) at every p. For any tuple xi=(xi_p) of projective points, and any fixed gamma in H_S such that gamma zeta_p != xi_p for all p, its conjugated sequence remains real-small and sends xi to gamma eta in the product boundary. Full product local density implies such gamma eta are dense: prescribe open target intervals independently at each p and avoid the corresponding repeller exclusions. Therefore for every real V, (H_S intersect V) xi is dense in the full product of p-projective lines.

This simultaneous boundary steering still does not give a bound on local displacement or place a vertex on a prescribed horosphere. Controlling two independent flag coordinates at a prime could force bounded local motion, and diagonal discreteness remains a fundamental obstruction.
