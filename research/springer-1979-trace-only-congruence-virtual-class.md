# Trace-only finite congruence criterion for a compact virtual type

Status: exact computational/algebraic criterion for the remaining bounded-orbit problem, not an existence proof. It avoids unknown intertwining matrices, moving comparison subgroups, and topological convergence of nonidentity witnesses.

## 1. Fixed data and finite tests

Use the actual fresh commensurated free core L=L_B of 75b73c91. Fix q in B, a nonidentity g in L, finitely generated J<=H containing g, and M. By 6b83cdcf, overlap indices have uniformly bounded q-parts as j varies in this J. Fix an index <=M subgroup I<=J and a finite generating set T of I. Put D_i=L intersect i^-1 L i for i in T. Both D_i and i D_i i^-1 have finite index in L.

Fix a free basis of L. Choose distinct basis letters b,c outside the finite support of g. Set k=1 if q odd, k=2 if q=2. Fix a modulus q^N at which g is required nonscalar (N may be chosen large once; deliberately make it a fixed condition). For each finite list X_i of actual elements of D_i, and precision n>=max(N,k+1), ask for an assignment of SL2(Z/q^n) matrices to all basis letters used by g, b,c, and the finitely many words x and i x i^-1 in these lists, subject only to

 b = I+q^k E12 mod q^(k+1),
 c = I+q^k E21 mod q^(k+1),
 g nonscalar mod q^N,
 tr(rho(x))^2 = tr(rho(i x i^-1))^2 mod q^n   (i in T, x in X_i).

All conjugate words here are actual elements of the same free group L, not formal extra independent letters. The noncentral pin on g can be obtained for the free group itself: choose matrices on its finite support in a q-adic open set avoiding the proper word-identity and negative-identity loci, then enlarge N; b,c were taken outside that support. This does not solve the overlap equations.

**Proposition.** If the displayed finite tests are solvable for every finite list and every precision, the desired virtual-orbit-size <=M strongly irreducible locally bounded degree-two type exists, detecting g. Consequently a locally bounded characteristic-zero detector on J of bounded degree exists via 6b83cdcf. In fact one only needs the trace-square tests; there is no need to specify conjugators at any finite precision or to choose finite-index comparison domains.

## 2. Compactness of assignments, not of changing representations of H

Each finite assignment lifts letterwise to SL2(Z_q), since reduction SL2(Z_q)->SL2(Z/q^n) is onto (one may lift an invertible matrix and correct its determinant by scaling a row by a unit congruent to 1). Freeness means these lifts define a homomorphism on L; unused basis letters may map to I. The product X=SL2(Z_q)^(basis of L) is compact. Congruence tests define closed subsets of X. The assumptions give the finite intersection property: take union of the finite lists and maximum precision. A point of the intersection defines rho:L->SL2(Z_q) satisfying exact trace-square equalities for all overlaps and the **fixed** nonscalar modulus for g.

The b,c pins force connected Zariski closure SL2. Indeed the q-adic logarithms converge at the indicated depth and satisfy
 q^-k log rho(b)=E12 mod q,
 q^-k log rho(c)=E21 mod q.
The logarithms belong to the Lie algebra of the Zariski closure: the analytic curve rho(b)^z for z in Z_q is in the topological closure of the powers, hence in its Zariski closure, and likewise c. The scaled two logarithms and their bracket reduce to E12,E21,diag(1,-1), linearly independent even in char 2. Thus the Lie algebra has dimension 3 and the algebraic closure is SL2. Every finite-index subgroup of L has the same connected Zariski closure, by finite union of cosets and irreducibility of SL2.

## 3. Why trace squares alone recover actual virtual projective intertwiners

For each i in T compare rho(x) and rho(i x i^-1) on the ENTIRE D_i. The two adjoint representations to GL(sl2) have the same character because tr Ad(U)=(tr U)^2-1. Both have Zariski dense image in Ad(SL2), hence are absolutely irreducible over an algebraic closure. Character equality gives a linear intertwiner. An elementary reconstruction is available: select nine actual matrices from the first adjoint image spanning M3 by irreducibility; equality of traces of pair products gives the same invertible trace Gram matrix for the second images, so they too span M3. Triple traces determine the multiplication coefficients by the Gram matrix. The two matrix algebras are isomorphic by this basis matching, and the algebra isomorphism is inner. Equality of traces of any x times these basis elements identifies the image of x under the isomorphism. This proves conjugacy without an abstract character-variety hypothesis.

The conjugating linear map normalizes Ad(SL2)=SO(Q), where Q is the invariant nondegenerate Killing form on sl2. It carries Q to a scalar multiple by irreducibility and uniqueness of invariant bilinear forms. After scalar normalization over the algebraic closure, it is orthogonal. In odd dimension every orthogonal element is a scalar times an element of SO(Q), hence the conjugation is Ad(A_i) for a projective A_i in PGL2(alg closure of Q_q). This gives exact projective intertwining of the original degree-two reps on D_i. Its projective class is unique: a projective centralizer of a Zariski-dense image is trivial. Applying automorphisms of the algebraic closure over Q_q proves A_i is defined over Q_q.

By closure of virtual equivalence under composition (on finite-index overlaps), the whole group I fixes the virtual projective type. Thus the orbit under J has size <=[J:I]<=M, as required. The exact overlap conjugacies are not vacuous matches obtained by passing to kernels of finite representations. Now apply the primewise bounded-overlap detector theorem to produce a compact degree at most 4M+1 representation detecting g. One may use the 3-dimensional adjoint representation on sl2 in place of its 4-dimensional version on M2, so the induced GL degree is at most 3M (append determinant inverse if determinant one is wanted).

## 4. A genuinely finite impossibility certificate at a late pinned stage

Under the full hypothetical Springer conditions, fixed-prime fixed-degree integral detection of fixed g fails at sufficiently late stages (previous characteristic-zero algebraic/valuation compactness argument). Therefore sufficiently late J admits no type satisfying these pins with orbit <=M. There are finitely many index <=M subgroups I of J, since each coset action is a homomorphism from a finitely generated group into a bounded finite symmetric group. For every such I, by the proposition's contrapositive, some finite list of actual overlap elements and one finite precision yield an unsatisfiable trace-square congruence system. A common maximum precision and union of the lists give a finite certificate against the chosen compact-type route. This is a finite algebraic certificate format rather than asking for an exhaustive simultaneous search over virtual intertwiner matrices, fields, and comparison domains. It is not asserted that a free basis of L or all actual overlap words can presently be computed effectively from the hypothetical H.

Neither the absence of nonidentity trace-2 elements nor freeness of L alone makes these finite systems satisfiable. Relations among the overlap words can pin traces, and their number and arithmetic coefficients are uncontrolled. The missing general step remains producing an actual bounded virtual orbit, or proving that the finite obstruction certificate is impossible for the specific NIU rational commensurated tower. No universal existence or full counterexample claimed.
