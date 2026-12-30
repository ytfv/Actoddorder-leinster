# Finite-rank subquotients of compact induction cannot evade the virtual-orbit gap

Status: exact algebraic induction criterion, including arbitrary discontinuous subquotients. No construction of a finite virtual orbit or of an exotic fixed commutator trace.

Let A be any commensurated subgroup of a group K (in the application K is H or a finitely generated stage, A is the infinite-rank single-place discrete slice). All representations below are abstract complex linear representations; no topology, finite generation, admissibility or continuity is assumed.

A *strongly irreducible virtual class* is represented by a finite-dimensional representation on a finite-index subgroup of A whose restriction to every further finite-index subgroup is irreducible. Two representatives are identified if isomorphic on a common finite-index subgroup. Commensuration gives K an action on these classes by conjugating domains and representations. 

## 1. Virtual constituents of any finite-dimensional K-module have finite orbit

Let U be a nonzero finite-dimensional K-module. Let L be the complex Zariski closure of the image of A on U and A1 the preimage of L^0. This has finite index in A; every finite-index subgroup of A1 is Zariski dense in L^0 (finite cosets cover the closure and the connected component is irreducible). Take a composition series of U as an A1-module. Its irreducible factors remain irreducible on every further finite-index subgroup, as invariant linear subspaces are Zariski-closed conditions. Thus these are well-defined strongly irreducible virtual classes, and their multiset is unchanged by further restriction.

For g in K, A1 intersect g A1 g^-1 is finite index in A. The operator U(g) identifies the restrictions of the two relevant conjugate module structures on this overlap. Jordan-Hölder therefore shows that g permutes the multiset of virtual composition classes. In particular every class occurring in U has finite K orbit of cardinality at most dim U divided by its own dimension. This holds for U reducible, nonsplit, nonunitary and discontinuous.

## 2. Necessity for ANY finite-dimensional subquotient of compact induction

Let sigma be an arbitrary A-module, possibly infinite dimensional. Algebraic compact induction M=c-Ind_A^K sigma is the direct sum of copies of its vector space indexed by cosets K/A, with the usual twisted left translation action. In particular every individual vector has finite coset support.

Suppose U=N/N' is a nonzero finite-dimensional K-subquotient of M, where N' <= N <= M are K-submodules. Choose lifts in N of a basis of U; their union of supports is a finite list g_i A. Choose

    A0 = A1 intersect (intersection_i g_i A g_i^-1),

where A1 is the finite-index subgroup from section 1 for U. This is finite index in A and fixes each of these cosets. The sum S of the corresponding fibers is an A0-module, exactly the direct sum of the conjugate modules sigma^{g_i}|A0. The natural map N intersect S -> U is surjective (it contains the chosen lifts), so U|A0 is a subquotient of S.

For complete clarity even when sigma is infinite dimensional, filter S by its finite list of direct summands, intersect this filtration with N, and take images in U. Each successive quotient in the resulting filtration of U is a quotient of a submodule of one fiber: N intersect S_j modulo N intersect S_(j-1) embeds in S_j/S_(j-1), then maps onto the corresponding quotient in U. Refining the finite-dimensional quotients by composition series shows every irreducible constituent of U|A0 is a finite-dimensional irreducible SUBQUOTIENT of some sigma^{g_i}|A0. By section 1 these constituents are strongly irreducible virtual classes with finite K orbit. Conjugate back by g_i: sigma restricted to the finite-index subgroup g_i^-1 A0 g_i of A has a finite-dimensional irreducible subquotient whose virtual class has finite K orbit.

This is a necessary condition on sigma for ANY finite-dimensional subquotient of its compact induction. It does not merely concern invariant subspaces, semisimple quotients, unitary constituents or continuous functionals. Infinite-dimensional inducing modules cannot bypass the result by taking algebraically discontinuous subquotients.

If sigma itself is strongly irreducible of degree r, the finite sum S is semisimple with all irreducibles of degree r, and U|A0 is semisimple with virtual constituents all conjugates of sigma. Since their multiset is K-invariant and nonempty, it contains the entire virtual orbit of sigma. In particular

    [K:Stab_K([sigma])] <= dim(U)/r.

Infinite virtual orbit implies NO nonzero finite-dimensional subquotients whatsoever. If sigma is finite dimensional but not strongly irreducible, take the connected-component restriction and its strongly irreducible virtual composition factors; the general necessity above applies to at least one of these.

## 3. Sufficiency after passing to adjoint induction

Conversely let sigma:A->GL_r(C) be strongly irreducible with finite virtual orbit, and I its finite-index stabilizer in K. I contains A. For each g in I the virtual equivalence gives an intertwiner T_g on some finite-index subgroup D <= A intersect g^-1 A g:

    sigma(g x g^-1)=T_g sigma(x) T_g^-1  (x in D).

Strong irreducibility on all overlaps gives uniqueness up to scalar. Comparing products on a common further finite-index domain shows [T_g] defines an abstract projective representation I->PGL_r(C). For a in A one may choose T_a=sigma(a); thus its adjoint representation on End(C^r) restricts to Ad sigma on all A, not just virtually.

Induce this actual r^2-dimensional adjoint representation from I to K. It has degree r^2 [K:I] and is a quotient of c-Ind_A^K(Ad sigma): map the identity fiber to the identity I-coset fiber of the finite induced representation and translate; the map is well-defined by the exact A action, and surjects because all coset fibers are translates. Thus finite virtual orbit really does give a fixed finite-dimensional quotient of an adjoint induction (whether it detects the desired old commutator remains additional).

Combining sections 2 and 3, for strongly irreducible slice representations this finite-rank induction approach is governed precisely by finite virtual orbit; passing to arbitrary subquotients cannot remove that requirement. If sigma is defined only virtually, replace A by that finite-index subgroup, still commensurated by K.

## 4. Smooth modules and algebraic twists under the full Springer hypotheses

Assume now K=H is the hypothetical perfect rational Springer group, and A is any Zariski-dense commensurated subgroup. Call a module W *A-smooth* if every vector is fixed by a finite-index subgroup of A. The permutation module C[H/A] and every compact induction of the trivial A-module are examples. Every finite-dimensional subquotient U of W is A-smooth: lift a basis and intersect the finitely many stabilizers. Thus one finite-index subgroup of A fixes all U, and it is naturally Zariski dense. Each irreducible constituent of U must be a symmetric power by hypothesis; the nontrivial ones have no such fixed vectors. Hence all factors trivial. The image of U is conjugate into a unipotent upper triangular group, hence solvable. Perfectness of H makes this image trivial. This argument also proves for ANY finite-dimensional H-module that all virtually A-fixed vectors are H-fixed: their union is a directed union over finite-index subgroups of A, hence an H-invariant subspace by commensuration, and the preceding proof applies.

More strongly, let V be a fixed finite-dimensional algebraic SL2 representation, restricted naturally to H, and consider W tensor V. Every finite-dimensional H-subquotient U of this tensor is a DIRECT SUM of those same symmetric-power types, with no exotic extensions. To prove this, choose lifts of a basis of U and finite sums of simple tensors expressing them. A common finite-index subgroup A0 fixes all their W coefficients. The finite-dimensional space spanned by those W coefficients tensored with V is A0-invariant, and its intersection with the relevant submodule surjects U. Thus U|A0 is a subquotient of copies of V|A0. Because A0 is naturally Zariski dense, the latter is semisimple with the usual distinct symmetric-power types; identify U|A0 accordingly as

    direct_sum_n (V_n tensor E_n),

where A0 acts naturally on V_n=Sym^n(C^2) and trivially on each multiplicity space E_n. For every h in H compare U(h) with the block-diagonal natural operator D(h)=direct_sum_n(V_n(h) tensor I). On the finite-index overlap A0 intersect h^-1 A0 h, both intertwiners implement the same conjugation of the natural action. Thus D(h)^-1 U(h) belongs to its centralizer; Zariski density and Schur's lemma give exactly the block form direct_sum_n(I tensor tau_n(h)). The factors commute with every D(g), so multiplicativity shows each tau_n is an actual representation of H. It is trivial on A0, hence trivial on H by the previous finite-dimensional smooth argument. Therefore U is exactly the claimed algebraic sum; every nonsplit multiplicity extension has been excluded too.

These facts eliminate finite-dimensional subquotients of ordinary smooth coset/Hecke constructions, even twisted by fixed algebraic coefficients, as a way to extract an exotic trace from the single-place slice. The finite-support hypothesis in section 2 is genuine: unrestricted coinduction has infinite-support vectors, and arbitrary discontinuous infinite-support constructions are not ruled out here. No actual finite virtual orbit or nonsmooth finite-rank exotic factor has been constructed, so the cusp-only and full Springer gaps remain open.


## 5. Arithmetic obstruction to unrestricted coinduction quotients

Suppose now that A is bounded at a finite rational place p and that K has an element g with v_p(tr g)<0. This holds for the actual arithmetic slice H intersect SL2(Z[1/S]) and p outside S, with K=H, or for any stage containing a chosen external pole witness. The same applies to a compact-open complementary slice at a place where the ambient group is unbounded, if such g exists.

The local characteristic polynomial of g has split roots lambda,lambda^-1 with |lambda|_p!=1: scale by the trace and apply Hensel to y^2-y+(tr g)^-2, with distinct simple roots 0 and 1 modulo p. For every nonzero integer n, tr(g^n)=lambda^n+lambda^-n has negative p-valuation by the unequal absolute values of its two summands. Thus no nonzero power of g can belong to any K-conjugate of A, since all traces of a bounded subgroup are integral. Consequently g acts on K/A with every orbit bi-infinite.

For any A-module sigma (no finite-dimensionality or continuity assumed), consider unrestricted algebraic coinduction CoInd_A^K sigma, the vector space of all sections over K/A with the usual twisted left action. On each g-orbit, trivialize the fibers by successive translates from one representative. There is no monodromy because the orbit is bi-infinite. In these coordinates the operator g simply shifts a doubly infinite sequence of vectors.

For every z in C the linear operator g-z I on this full coinduced module is SURJECTIVE. At z=0 it is invertible. For z!=0, on each orbit solve the inhomogeneous recurrence x_(n+1)-z x_n=b_n forward and backward from an arbitrary initial x_0; both directions are possible since z!=0. No boundedness, summability or support restriction is imposed. Solving independently on all orbits proves surjectivity.

Therefore CoInd_A^K sigma has NO nonzero finite-dimensional algebraic K-quotient whatsoever, including wildly discontinuous quotients: if Q were such a quotient then g-z I would be surjective on Q for every z, contradicted by any eigenvalue of g on Q. The same argument applies to subspaces closed under solving these bilateral recurrences. This complements the finite-support induction subquotient obstruction. Arbitrary invariant submodules of unrestricted coinduction need not be closed under the recurrence solutions (the constants in the trivially induced case already give a counterexample), so arbitrary subquotients of full coinduction are still not excluded by this addendum. No actual exterior-pole slice representation or exotic commutator trace is obtained.


## 6. Weak-* continuous subquotients of full coinduction again require finite virtual orbit

For finite-dimensional sigma, there is the canonical pairing

    (c-Ind_A^K sigma*) x (CoInd_A^K sigma) -> C

using the ordinary dual pairing in each coset fiber and summing over the finite support of the first vector. It identifies the full coinduction with the algebraic dual of the compact induction; it is K-invariant under the contragredient actions. Give this dual the weak-* topology (pointwise convergence on compact induction).

Suppose W/N is a nonzero finite-dimensional K-subquotient of full coinduction, where N is weak-* closed RELATIVE TO W (W itself need not be closed in the ambient module). Then

    (W/N)* = N^perp / W^perp

as K-modules, where annihilators are taken in the compact-induction module. Indeed pairing gives the natural injection on the right into the dual on the left. Relative weak-* closure of N means any point of W outside N is separated from N by a finite linear combination of evaluation maps, equivalently by an element of N^perp. Hence this injected space separates the finite-dimensional quotient W/N and must be its entire dual.

The dual is therefore a finite-dimensional subquotient of compact induction of sigma*, so sections 1–3 apply. Strong irreducibility of sigma* is equivalent to that of sigma, and taking duals preserves virtual orbit cardinality. Thus for strongly irreducible sigma the same upper bound dim(W/N)/dim(sigma) on virtual orbit holds for all such weak-* continuous coinduction subquotients. In the general finite-dimensional inducing case there must again be a virtual constituent of sigma (dualizing the one obtained from sigma*) with finite orbit.

For finite-dimensional SUBMODULES alone the conclusion also follows directly by evaluation at the identity coset: some evaluation is nonzero (otherwise all vectors vanish), and translating allows use of the identity evaluation; that map is A-equivariant and its finite-dimensional image sits inside sigma. The duality argument is stronger and handles arbitrary relatively weak-* closed subquotients.

Together the restrictions show that a successful infinite-support induced approach without bounded virtual orbit would have to involve a genuinely nonclosed quotient kernel, not merely use unrestricted sections and then continuous finite-rank extraction. There is no construction of such a quotient here.
