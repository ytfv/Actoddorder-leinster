# Continuous boundary maps of full-limit commensurated slices cannot change commutator traces

Status: exact barrier to a possible deformation mechanism in the minimal mixed-discrete nonlattice case. No assertion that arbitrary exotic representations admit such boundary maps.

Let K <= SL2(Q) be real dense. Suppose A <= K is a non-elementary real-discrete subgroup whose real projective limit set is the whole RP1, and is commensurated by K. These are precisely the available real slices in the minimal mixed-discrete branch containing the real factor (subject to the previously stated existence assumptions). Every finite-index subgroup of A has the same limit set. We use only this commensuration and full-limit geometry, not finite generation of A.

The natural fixed pairs of hyperbolic elements of any such finite-index subgroup are dense in the set of ordered distinct boundary pairs. For completeness, individual attracting endpoints are dense by the elementary limit-set dynamics of a non-elementary Fuchsian group; one can also see minimality by taking powers of hyperbolic elements attracting into any open arc and choosing repellers different from the point under consideration. Given two disjoint open arcs, choose hyperbolics a,b with a^+ in the first, b^- in the second, and disjoint endpoint sets (in a discrete Fuchsian group hyperbolics sharing an endpoint preserve the same pair; choose a different endpoint in the open arc). Large powers a^n b^n have attracting/repelling endpoints in those arcs, by the usual two-sided contraction or rank-one leading-term calculation. Thus ordered pair density follows. Only individual endpoint density and minimality will be needed in the higher-degree argument.

## 1. Degree two: any nonconstant continuous equivariant boundary map is enough

Suppose rho:K -> PSL2(C) is an abstract projective representation and f:RP1 -> CP1 is a NONCONSTANT continuous map satisfying

    f(a x) = rho(a) f(x)  (a in A).

No injectivity, faithfulness, discreteness of rho(A), or quasi-Fuchsian assumption is made.

For each finite-index A0 <= A, choose a hyperbolic a in A0 whose two fixed endpoints have distinct f images. Such an a exists by ordered pair density and nonconstancy/continuity. The image rho(a) fixes these two distinct points. It must be loxodromic: it cannot be parabolic with only one fixed point, and if elliptic or identity then the convergence f(a^n x)->f(a^+) for all x away from a^- forces all f images into the at-most-two fixed points, contrary to a nonconstant connected image. More explicitly choose x with f(x) not either fixed point and x != a^-; iteration of an elliptic with eigenvalue ratio of absolute value 1 cannot converge to either fixed point. Thus rho(a) has two different modulus eigenvalues.

Every NONCONSTANT continuous A0-equivariant map for the same projective representation sends a^+ to the attracting point of rho(a). Indeed its image cannot lie in the two-point set; choose x != a^- whose image is not the repeller of rho(a), and take the limit of a^n x. The identical argument applies to every conjugate b a b^-1 with b in A0. The attracting points b a^+ are dense by full-limit minimality. It follows that any two nonconstant continuous A0-equivariant maps are EQUAL everywhere.

For g in K, set A0=A intersect g^-1 A g (finite index by commensuration). Then

    f_g(x) = rho(g)^-1 f(g x)

is again nonconstant continuous and A0-equivariant, since g A0 g^-1 <= A. Both f and f_g therefore coincide by uniqueness. This holds for every g, so f actually intertwines the ENTIRE K action.

Pick three x_i with pairwise distinct f(x_i), possible since the continuous image is connected and nonconstant. If g_j tends to I naturally in SL2(R), then rho(g_j) maps the ordered triple f(x_i) to f(g_j x_i), which converges to the same triple. Three-point normalization in CP1 proves rho(g_j)->I in PSL2(C). Hence the projective homomorphism extends continuously from real-dense K to SL2(R): approximate a real matrix by elements of K, the image sequence is Cauchy in the group uniformity by continuity at I and lies eventually in a translate of a compact neighborhood; convergence and independence follow. Continuity of f extends its equivariance to this full real group.

Elementary identification of the extension: let T_b be translations on the real affine line, and D the dilation x->4x, so D T_1 D^-1=T_1^4. The element rho(T_1) has infinite order, for if some positive power were identity then f(x+nN)=f(x) for all integers n and finite x, forcing f(x)=f(infinity) by continuity. In PSL2(C) an infinite-order element conjugate to its fourth power must be parabolic: a diagonalizable eigenvalue ratio lambda would satisfy lambda^4=lambda or lambda^4=lambda^-1, giving finite order. Let q be its unique fixed point; necessarily f(infinity)=q. Move q to infinity in the target. Commuting translations rho(T_b) then all have affine form z->z+k(b), with k continuous and additive, hence k(b)=k b for some k in C*, since rho(T_1) nontrivial. A finite x cannot map to infinity, as equivariance under all translations would then make f constant. Thus

    f(x+b)=f(x)+k b,

so f is the restriction to the real projective line of one projective linear map P. The projective representations rho(g) and P g P^-1 agree on infinitely many boundary points for each g and hence coincide. In particular every actual determinant-one lift differs from the natural rep by a sign character, and the traces agree on every commutator of K (even if K itself is not perfect). For a GL2 lift the scalar character works identically.

This already excludes all continuous-boundary (including quasi-Fuchsian or quasiconformally conjugate slice) degree-two deformation mechanisms, even if the image boundary map was initially allowed to collapse intervals.

## 2. Arbitrary fixed degree, strong irreducibility and one proximal element

Let rho:K -> GL_d(C) now be any finite-dimensional representation. Suppose:

* Its restriction to A is strongly irreducible (every finite-index subgroup acts irreducibly).
* There is a natural hyperbolic a in A such that rho(a) is proximal: a simple eigenvalue of strictly largest absolute value.
* There is a continuous A-equivariant projective line map f:RP1 -> CP^(d-1).

Then rho is a scalar character times an algebraic representation of the natural SL2, up to complex conjugation by an invertible matrix. In particular its traces on any commutator, such as the fixed hyperbolic commutator witness, are among the symmetric-power sum traces. In fact strong irreducibility implies the algebraic representation here is irreducible.

Proof: the linear span of f(RP1) is nonzero and A-invariant, hence full by irreducibility; the same holds for any other continuous A0-equivariant line map for the same projective representation, where A0 is finite index. A nonzero power a^m belongs to A0, is still naturally hyperbolic and proximal in rho. The complement of its repelling projective hyperplane contains some f(x) by spanning, and the set of such x is open, so one can avoid the sole natural repelling endpoint. Taking powers proves f((a^m)^+) equals the unique attracting eigenline of rho(a^m). Doing this for every A0-conjugate and using minimality proves uniqueness of continuous A0-equivariant projective line maps, exactly as above. Thus f_g=f for all g in K and f is globally equivariant.

The image contains a full projective frame of d+1 points: it is not contained in any finite union of proper linear projective subspaces. Otherwise its Zariski closure would have finitely many irreducible components each lying in some proper linear subspace; A permutes these components, and a finite-index subgroup would stabilize the proper nonzero linear span of a component, contradicting strong irreducibility. Choose d image lines forming a basis and one further line outside their d coordinate hyperplanes. These are a projective frame.

As g_j->I naturally, rho(g_j) maps this frame to one approaching the same frame by equivariance and continuity of f. Continuous projective frame normalization proves the projective images tend to I in PGL_d(C), so the projective representation again extends continuously to SL2(R).

For the final higher-degree identification use classical finite-dimensional Lie representation theory: continuous homomorphisms of Lie groups are smooth, and the differential sl2(R)->pgl_d(C)=sl_d(C) extends complex-linearly to a finite-dimensional representation of sl2(C). Every such representation is a direct sum of irreducibles Sym^n(C^2) and integrates to an algebraic representation of SL2(C). Its restriction to the connected real group has exactly the same projective differential as the extended homomorphism, hence agrees projectively (a neighborhood of identity from the exponential generates the connected group). Back on K, the given rho differs from that algebraic representation by a scalar homomorphism chi:K->C*. Thus chi(h)=1 for every commutator h. Any proper invariant subspace of the algebraic representation would be invariant for rho on A, so in the stated strongly irreducible case there is just one symmetric power.

## 3. Application and exact remaining gap

In the minimal mixed-discrete real+finite case, the compact complementary slice A is first-kind real-discrete and is commensurated by the real-dense K, even though A is infinitely generated. The argument does not require finite rank, a lattice quotient, nonzero ordinary cohomology, or deformation through smooth points of a character variety. It proves that trying to deform this slice by an honest continuous projective boundary conjugacy (degree two) or by a continuous equivariant proximal line map (strongly irreducible higher degree) cannot produce a nonstandard trace of the fixed commutator h after extending across K.

Hence any successful representation-theoretic obstruction in this branch must, in degree two, produce an abstract representation admitting NO nonconstant continuous equivariant map for the full-limit slice. In higher degree it must fail at least one of the strong irreducibility/proximality/continuous-map conditions. This does not imply such exotic representations exist; nor does it exclude wildly discontinuous, non-proximal, or finite-stage varying representations. When the minimal discrete product has only finite places, the real-slice boundary argument is not applicable as stated. No general proof or counterexample of the Springer problem follows.

## 5. Addendum: finite-place slices admit no such nonconstant boundary map at all

The entire continuity argument through projective frame normalization also works with a p-adic factor in place of the real one. Assume K is dense in SL2(Q_p), and A is a commensurated p-adically discrete non-elementary subgroup whose limit set is the whole P1(Q_p), as in the minimal all-finite mixed-product branch. The boundary of the Bruhat–Tits tree replaces the real projective circle. The action of every finite-index subgroup of A on this boundary is minimal and its ordered hyperbolic endpoint pairs are dense: the same boundary contraction argument using two hyperbolics with disjoint endpoint sets applies to the tree. A nonidentity unipotent cannot lie in a discrete p-adic rational subgroup (its p-power iterates approach identity); two hyperbolics sharing one endpoint either commute or have such a commutator. This supplies the needed disjoint-endpoint choice; alternatively use the standard non-elementary tree limit-set dynamics.

In degree two a nonconstant continuous equivariant map f:P1(Q_p)->CP1 must have infinite image. If the image were finite, a finite-index subgroup of A would fix every image point, so f would be invariant under that subgroup's minimal boundary action and hence constant by continuity. The same applies for every finite-index A0. Thus the proof of loxodromic image for a hyperbolic with distinct mapped endpoints and the uniqueness comparison still works: there is always a mapped point outside the two fixed endpoints and away from the single natural repeller, since the image is infinite. In higher degree use exactly the strong irreducibility/proximal hypotheses, which do not require connected domain.

Therefore commensuration again makes f globally K-equivariant and a three-point/projective-frame normalization proves the projective homomorphism continuous in the p-adic topology of K. It extends by density to a continuous homomorphism SL2(Q_p)->PGL_d(C).

But EVERY such continuous homomorphism is trivial. The target is a real Lie group and has a neighborhood of the identity containing no nontrivial subgroup (the no-small-subgroups property, immediate locally from the injective matrix exponential after using an adjoint matrix realization). The preimage of this neighborhood contains a sufficiently deep principal congruence compact-open subgroup of SL2(Z_p), so that whole subgroup lies in the kernel. Normality then gives both full one-parameter root subgroups: the kernel contains U_+(p^n Z_p) and U_-(p^n Z_p), and conjugating by powers of diag(p,p^-1) expands each over all Q_p. The upper and lower elementary unipotents generate SL2(Q_p), so the kernel is the full group.

This would make f invariant under the minimal natural A action, forcing it constant; in the higher-degree case this also contradicts spanning irreducibility. Hence in the minimal all-finite product branch, any degree-two projective representation of K admits NO nonconstant continuous equivariant boundary map for such a slice. Likewise no strongly irreducible proximal higher-degree representation can admit the continuous line map. This is stronger than real-place conjugacy, but still does not produce an exotic trace: the natural rational representation itself is highly discontinuous with respect to the p-adic topology and accordingly has no such map.