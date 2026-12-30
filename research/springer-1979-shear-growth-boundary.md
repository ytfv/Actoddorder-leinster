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
