# Centerless hypothetical Springer image: CSA constraints, local free radicals, and countermodels

Assume H≤SL2(Q) nontrivial Zariski-dense, unipotent-free (NIU), with −I absent, no nontrivial finite quotient, and the unique irreducible complex representation in each positive dimension, as in the remaining Springer case. No proof of local indicability, residual freeness, or the desired unipotent is obtained. The following are exact additional constraints and distinctions.

## 1. CSA structure and rational torus restrictions

Every nonidentity element of H is semisimple with distinct eigenvalues (trace −2 noncentral would square to a nonidentity unipotent). Finite-order elements have order 3 only, since the other nonidentity possibilities in SL2(Q) have orders 2,4,6 and contain −I among their powers. Thus if H has torsion it cannot be locally indicable or residually free.

Two matrices sharing a complex invariant line have upper-triangular commutator with diagonal 1, so commute by NIU. Hence if g maps one eigenline of a nonidentity c∈H to either eigenline of c, gcg^-1 commutes with c; g normalizes the two-line torus, and must centralize it (anti-diagonal determinant-one normalizer squares to −I, excluded). It follows that maximal abelian subgroups are precisely torus centralizers and are malnormal: H is CSA. Nonabelian solvable subgroups cannot occur (triangular/torus-normalizer classification of proper algebraic subgroups). Any proper nontrivial algebraic closure of a subgroup is solvable or finite; here finite subgroups cyclic ≤3, and solvable NIU subgroups lie in tori. Consequently any nonabelian subgroup is Zariski-dense.

Each maximal abelian subgroup lies in a rational split torus Q^× or the norm-one multiplicative group of a quadratic number field. The latter multiplicative group is finite roots of unity times a free abelian group (units by Dirichlet, and principal fractional ideals a subgroup of a free abelian group on primes; the extension splits since that quotient is free). Every abelian subgroup thus has free abelian torsion-free quotient and its finite torsion is either trivial or C3. In particular there is no infinitely divisible nonidentity element. The free rank can be countably infinite in H; in a finitely generated rational ambient subgroup finite denominator support restricts the relevant torus to an S-unit group of finite rank.

**Infinitely many independent torus fields.** H is dense in SL2(Q_p) at every prime by the earlier local-density result. Given finitely many quadratic fields, choose a prime splitting their compositum by Chebotarev. The open regular-semisimple nonsplit locus of SL2(Q_p) meets H. Its element's discriminant tr(g)^2−4 is a local nonsquare, so its global quadratic eigenvalue field is not contained in that compositum. Iterating produces infinitely many independent discriminant squareclasses in Q^×/(Q^×)^2. Thus even the rational torus types, not merely conjugacy classes of maximal abelian subgroups, cannot form a finite list.

## 2. Actual normal subgroup restrictions

For any nontrivial N⊲H, CSA excludes abelian normality, hence N is Zariski-dense. Moreover its closure at every prime is a noncentral closed normal subgroup of SL2(Q_p), since H projects densely. Simplicity modulo center and absence of a proper index-two subgroup imply this closure is all SL2(Q_p). Thus N is unbounded at EVERY prime. It cannot be contained in any finitely generated rational subgroup, which has only finitely many denominator primes. In particular no nontrivial normal subgroup of H is finitely generated.

Any nontrivial irreducible finite-dimensional representation of H/N would pull back to one of H. Every nontrivial Sym^n of the inclusion is faithful on H because the only possible central kernel in SL2 is ±I and −I is absent. Thus H/N has no nontrivial finite-dimensional irreducibles; all finite-dimensional representations of H/N have trivial composition factors. Since the quotient is perfect (H is perfect), such a representation has trivial image as a perfect subgroup of a unipotent upper triangular solvable group. Therefore H/N has no nontrivial finite-dimensional representations at all. This need not imply N=H.

## 3. Full Springer gives an actual ascending free-radical obstruction

For each nonidentity g∈H there is a finitely generated subgroup J_g containing g such that EVERY homomorphism from J_g to a free group kills g.

Suppose not. Take countable ascending exhaustion J_i containing g. For each i choose a homomorphism from J_i to a free group retaining g (its image is finitely generated). The trace function of the nontrivial retained word on the free group's SL2(C) representation variety is nonconstant (compare trivial representation and Schottky), so its image is cofinite in C by constructibility. Thus possible degree-two trace(g) values for each J_i contain a cofinite set. Pick t outside their countable exceptional union and outside {2, tr_H(g)}. Every finite subsystem of H's group multiplication equations with determinant-one matrix variables and trace(g)=t is realizable in C via a stage. The countable polynomial compactness argument (proper ideal, countably generated residue field embedded into C over Q(t)) gives a global SL2(C) representation with that trace. Perfectness of H implies any reducible representation has trivial diagonal characters and trace 2 everywhere, so our representation is irreducible. Its trace differs from natural, contradiction.

For J_i define RF(J_i)=intersection of kernels of all maps to free groups. These are normal subgroups with RF(J_i)≤RF(J_{i+1}) by restriction; their union is H. Once J_i is Zariski-dense and contains a nontrivial such radical element, the radical itself is Zariski-dense (normal subgroup of ZD group, or CSA argument). Thus the obstruction is not only torsion; for every infinite-order g, it eventually lies in a nonabelian free radical. If stages were cofinally residually free this is impossible. Local indicability alone only supplies some infinite cyclic quotient of each fg subgroup, not detection of each nonidentity element, so it does not bridge this gap.

For comparison a nonabelian CSA residually free group is fully residually free by an elementary iterated-commutator argument: given nonidentity g_1,...,g_n, construct nonidentity w_i=[w_{i−1},k_i g_i k_i^-1]. If no conjugating k_i makes this nontrivial, the normal closure of g_i lies in the abelian centralizer of w_{i−1}, contradicting malnormality in a nonabelian CSA group. A free quotient retaining w_n retains all g_i. Hence a fg residually free centerless NIU rational subgroup is a limit group. Known limit-group local retractions and our fixed-word degree-two criterion therefore apply, but no argument makes the general stages residually free.

## 4. Unconditional singleton-support condition involving actual stabilizers

Let J≤SL2(Z[1/p]) be fg ZD NIU and suppose its vertex stabilizer A=J∩SL2(Z) (up to a rational conjugation fixing the chosen vertex) is finitely generated. Then J is discrete in real SL2 or in SL2(Q_p).

If the p-projection is bounded, conjugate to preserve a rational S-integral lattice, or simply use trace integrality at all primes to put J in a conjugate of SL2(Z), so it is real-discrete. If J is unbounded and nondiscrete at p, its closure is full (ZD closed nondiscrete open subgroup and unboundedness). Its intersection A with an open compact is infinite; A is commensurated by J because vertex stabilizers have finite-index intersections in the locally finite Bruhat–Tits tree. If A were virtually abelian, its infinite abelian component would force all J to normalize a common torus by commensuration (finite-index subgroups of A remain infinite in that torus), contradicting ZD.

Thus A is nonabelian fg discrete Fuchsian. If J is also nondiscrete real, its real projection is dense (proper nondiscrete closed subgroups not ZD). The proven finitely generated real case of Greenberg's commensurator theorem then makes A a real lattice, since J commensurates A and is dense. As A⊂SL2(Z), covolume multiplicativity forces finite index, hence A contains nontrivial unipotents, contradiction.

For torsionfree such J, the singleton discrete projection makes it free or an orientable surface group, hence locally indicable and residually free. For torsion stages the earlier uniform virtually free/surface and fixed-word character flexibility still applies. In particular any all-locally-nondiscrete fg singleton-support NIU stage would necessarily have infinitely generated integral vertex stabilizers. The general multi-prime problem lacks the required inherited finite-generation and arithmeticity control; this theorem does not simply induct without those conditions.

## 5. Exact split rational torsion-generated CSA example (but finite quotients)

This example shows that one cannot infer local indicability, residual freeness, or a mod-3 torsion-orientation homomorphism from centerless split rational NIU and CSA alone. The missing no-finite-quotient hypothesis is essential.

Take order-3 matrices

    A=[[0,−1],[1,−1]], B=[[0,−9],[1/9,−1]]=diag(3,1/3) A diag(1/3,3).

Their projective actions are A(x)=−1/(x−1), A²(x)=1−1/x, B(x)=81/(9−x), B²(x)=9−81/x. Let

    X_A=[−1/3,1/3] ∪ [2/3,4/3],
    X_B={|x|≥5}∪{∞} in RP¹.

Both nonidentity powers of A send X_B strictly inside X_A; both of B send X_A strictly inside X_B. The common test point x0=9/2 lies outside both, with A x0=−2/7, A² x0=7/9, B x0=18, B² x0=−9. Thus every nonidentity reduced free-product word moves x0 into the fixed domains, proving discreteness and injectivity of C3*C3. A cyclically reduced mixed word starting with A and ending with B sends X_A into the interior of one of its interval components (A maps connected X_B into one component); the inverse maps the closed RP¹ interval X_B into its interior. Hence two distinct fixed points, so hyperbolic. All conjugates of finite factor words are order3. This is an exact all-word NIU proof.

The projective hyperbolic orbifold is a convex-cocompact disk with two cone points of order3 and one geodesic boundary (its group C3*C3, with boundary word AB). Here tr(AB)=−73/9. Put

    J=AB−tr(AB)/2 I,
    C=J B^-1 J^-1, D=J A^-1 J^-1.

J is a rational invertible trace-zero matrix of negative determinant and its projective action is reflection in the axis of AB (it commutes with AB and reverses orientation). Double the orbifold along its geodesic boundary by this reflection. Hyperbolic gluing gives the faithful cocompact projective group of the closed orbifold (0;3,3,3,3), generated by the two original and two mirrored cone rotations. Actual SL2 rational matrices satisfy A³=B³=C³=D³=I and ABCD=I since J commutes with AB. Thus the presentation of the projective orbifold lifts faithfully (projection of the lift is the faithful doubled group); −I is absent. The group contains no parabolic/unipotent because compact Fuchsian, and its only torsion has order3.

It is centerless CSA and generated by four order3 elements. All four rotations have the same orientation (mirror conjugation reverses it, inversion restores it) and their product is identity, so no general homomorphism recording elliptic orientation mod3 can exist. Its abelianization is C3^3. Local indicability and residual freeness fail due torsion; no conflict with the hypothetical H, which has no finite quotient. A torsionfree nonlocally-indicable or nonresidually-free rational NIU group would require the nondiscrete-at-all-active-factors class, since torsionfree discrete projections give free/surface groups. No such explicit rational counterexample is located.

## 6. Strong countermodel over C: locally free perfect NIU CSA with no finite quotients and cyclic centralizers

Even adding local indicability, residual freeness of every fg subgroup, and cyclic centralizers to CSA + no finite quotients + faithful NIU complex linearity does not itself yield contradiction. Rationality and full uniqueness are indispensable.

Take free rank-two stages F_i=<a_i,b_i> and map into F_(i+1) by

    a_i ↦ [a_(i+1)^(i!), b_(i+1)^(i!)],
    b_i ↦ [a_(i+1)^(2i!), b_(i+1)^(2i!)].

These form a malnormal free rank-two subgroup. For completeness the subgroup M=<a^k b^k a^-k b^-k : k≥1> of F(a,b) is free on the indicated loops and malnormal (also see Delgado–Ventura, Stallings automata examples, https://enric-ventura.staff.upc.edu/ventura/files/58t.pdf Example4.4). Its folded core graph is two rays labelled a and b from base, with each private path labelled b^k then a^-k from the kth a-ray vertex to kth b-ray vertex. All private paths are disjoint except endpoints; the rays form a spanning tree, so the loops are a free basis. Every nontrivial cyclic reduced loop must traverse a private corner with b^k a^-k or its reverse. This turn cannot occur at another type of vertex, and maximal adjacent runs identify k uniquely; hence identical-label cyclic loops pass through the same corner at that phase and coincide by folded determinism. The off-diagonal fiber product has no cycles, proving malnormality. The selected two commutators are a free factor of M, hence malnormal in F(a,b).

Therefore the stage inclusions are injective malnormal, and their direct limit P is torsionfree locally free CSA. Every stage lies in the commutator subgroup of the next, so P perfect. Any finite quotient kills the image of every sufficiently late stage's two generators because factorial powers of the next generators vanish in the finite quotient. Hence no nontrivial finite quotients. Moreover every nontrivial element's centralizer in the union is exactly its cyclic centralizer in the stage where it first occurs: malnormality is transitive, and a later element commuting with an old one lies in the old stage. In particular no infinite root towers, matching an important rational-torus restriction rather than using divisible abelian groups.

P admits a faithful all-word NIU embedding in SL2(C): assign countably many matrix variables M_h, determinant-one and all group multiplication equations, plus inverse variables requiring tr(M_h)^2−4≠0 for every h≠1. Each finite subset of equations is realized by a faithful Schottky embedding of a containing free stage. Hence polynomial ideal is proper; a maximal-ideal residue field of the countably generated Q-algebra is countable of characteristic zero and embeds into C. This realizes all equations at once, faithful and NIU. It is not shown to embed into SL2(Q).

The Springer uniqueness property fails: for any nonidentity h, trace(h) has cofinite possible values on every sufficiently late free stage (nonconstant polynomial trace). Choose t from intersection of these countably many cofinite sets and not 2; compactness realizes t on P. Perfectness makes every reducible SL2 rep trace identically 2. Thus uncountably many irreducible degree-two characters. This is an exact obstruction to treating local indicability/residual freeness together with CSA and no finite quotient alone as a contradiction; only the full representation uniqueness and/or rational arithmetic can be decisive.

## 7. Literature and remaining gap

The CSA / commutative-transitive literature (e.g. Gildenhuys–Kharlampovich–Myasnikov, CSA-groups and separated free constructions) shows these properties are much weaker than being a limit group or residually free. Classic finite CSA groups are abelian, but finite quotients of a CSA group need not remain CSA. Frobenius kernel theorems for malnormal subgroups are finite/locally finite phenomena and cannot be applied to arbitrary infinite CSA groups; see de la Harpe–Weber, Malnormal subgroups and Frobenius groups: basics and examples, https://www.numdam.org/item/10.5802/cml.13.pdf .

No primary theorem located implying that torsionfree NIU subgroups of split SL2(Q) are locally indicable or residually free. Under Greenberg–Shalom all fg NIU stages would have singleton discrete projection and the indicated virtual free/surface properties, but that is conditional. The actual H has the strong free-radical, normal-subgroup and rational torus constraints above; none yet forces a unipotent or a local splitting over abelian groups.
