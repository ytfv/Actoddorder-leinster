# Local indicability, cyclic hierarchies, and finite-stage bending detectors

**Scope:** Remaining NIU gap in Springer 19.79. The target is faithful rational \(H\le\mathrm{SL}_2(\mathbb Q)\), perfect with no finite quotients and unique irreducible in every dimension. This note works in the torsion-free NIU branch where specified. It develops actual finite-stage trace consequences for substantive locally indicable graph-of-groups classes; local indicability alone is insufficient.

An elementary hierarchy by amalgamations over infinite cyclic subgroups and HNN extensions over infinite cyclic subgroups of locally indicable groups is locally indicable, by Howie's one-relator-product theorem (each additional cyclic relation is a cyclically reduced non-proper-power relator in a free product, including the stable-letter relation in an HNN extension). See Howie, *On locally indicable groups*, Math. Z. 180 (1982), 445–461, Theorem 4.2, and the precise application to cyclic amalgams in [Virtually free-by-cyclic groups](https://doi.org/10.1007/s00039-024-00687-6). Such locally indicable groups need not be residually free. The following representation-theoretic arguments apply to their cyclic splittings regardless of residual freeness.

## 1. Dominant trace extension through a finite tree of free groups

Let \(K\) be the fundamental group of a finite **tree** of finitely generated free groups, with every edge group infinite cyclic embedded injectively at its endpoints. Choose any root vertex group \(B\).

**Proposition.** The restriction map
\[
 \operatorname{Hom}(K,\mathrm{SL}_2(\mathbb C))
 \longrightarrow\operatorname{Hom}(B,\mathrm{SL}_2(\mathbb C))
\]
has image containing a Zariski-open dense subset of the target. In particular the trace of any nonidentity \(h\in B\) is nonconstant on some irreducible component of the representation variety of \(K\).

**Proof.** In a finite-rank free group \(F_r\), the representation variety is \(\mathrm{SL}_2(\mathbb C)^r\), irreducible. For any nonidentity word \(w\), its trace is a nonconstant regular function: at the trivial representation it is 2, and at a faithful real Schottky representation it is not 2. Its image, even restricted to any nonempty Zariski-open subset, is a dense constructible subset of \(\mathbb A^1(\mathbb C)\), hence cofinite.

Process the rooted tree bottom-up. At each leaf all representations of its free vertex are initially allowable. Inductively suppose for every child vertex there is a dense open subset of its free representation variety whose members extend to its entire descendant subtree. The trace of that child's incoming edge generator takes a cofinite set of values there. Require of the parent representation that each outgoing edge generator have trace in the corresponding cofinite set and outside \(\{2,-2\}\). Each is a nonempty open condition because the corresponding parent edge word is nontrivial. Their intersection is dense open in the parent's irreducible free variety. For any representation therein, choose each allowable child representation matching the edge trace; both determinant-one edge matrices are regular semisimple, so conjugate over \(\mathbb C\). Conjugate the entire represented child subtree to make its incident edge matrix match exactly. The tree structure ensures independent gluing at all children without loop constraints.

The resulting root allowable set is open dense and every element extends to \(K\). The trace of \(h\ne1\) is nonconstant there. Since \(K\) is finitely presented and its representation variety is finite type with finitely many irreducible components, at least one component has nonconstant trace on \(h\). \(\square\)

This gives a trace variation criterion even for cyclically pinched one-relator groups which are not limit groups. Full-Springer finite-stage character pinning therefore rules out cofinal stages of this form when a fixed nontrivial core element belongs to a vertex group.

### Optional extension to graphs with cycles

For a finite graph with no self-loop edges, let the tuple of trace functions of all incident cyclic edge words at a free vertex define a map to an affine space of dimension equal to the number of incident edges. If this map is **jointly dominant at each vertex**, the same conclusion holds. Each joint map has image containing a dense open subset by Chevalley. Choose one independent trace variable per unoriented edge (avoid \(\pm2\)). Their assignments satisfying every vertex's permissible open conditions form a nonempty open subset of the full edge-variable space: incident-edge projection is surjective linear, and the intersections are finite. Its projection onto the root's incident trace variables contains a dense open subset. Joint dominance of the root map gives a dense open set of root representations whose incident traces lie there. Choose the other vertex representations with the compatible trace assignment. Glue using conjugations along a spanning tree, and then choose stable-letter conjugating matrices for the remaining edges. This realizes the root representation.

One sufficient joint-dominance condition is that the incident edge words use pairwise disjoint subsets of a free vertex basis, with each word nontrivial. Individual trace nonconstancy then gives independent dominant coordinates. Without joint dominance, graphs with cycles can impose trace equalities on a root and the tree argument cannot simply be repeated. Self-loops may directly constrain traces on the same vertex.

## 2. Bending detects hyperbolic elements of cyclic splittings in a rational NIU group

Assume now \(K\le\mathrm{SL}_2(\mathbb Q)\) is torsion-free and NIU. Every nonidentity \(c\in K\) is semisimple with distinct eigenvalues: trace \(2\) would be unipotent, and trace \(-2\) would give an involution or a nontrivial unipotent square. Choose a complex eigenbasis of \(c\).

Two elementary consequences of NIU in this basis:

- If \(a\in K\) preserves either eigenline of \(c\), the matrices \(a,c\) are simultaneously triangular and their commutator is unipotent. Therefore they commute. In particular any \(a\notin C_K(c)\) has both off-diagonal entries nonzero.
- In fact every \(a\in K\) has **both diagonal entries nonzero** in this eigenbasis. If \(a\) maps one eigenline of \(c\) to its other eigenline, \(aca^{-1}\) and \(c\) share that line. Their commutator is unipotent, hence trivial. Since both have distinct eigenvalues, they have the same unordered eigenline pair. Thus \(a\) exchanges the two lines, is anti-diagonal in the basis, and satisfies \(a^2=-I\), contrary to torsion-freeness.

### 2a. Cyclic amalgam bending

Suppose \(K=A*_{\langle c\rangle}B\) and \(C_A(c)=C_B(c)=\langle c\rangle\). For every hyperbolic Bass–Serre element \(h\), take its cyclically reduced alternating representative
\[
 h=a_1b_1\cdots a_k b_k,\qquad a_i\in A\setminus\langle c\rangle,\
 b_i\in B\setminus\langle c\rangle,\quad k\ge1.
\]
Let \(D(t)=\operatorname{diag}(t,t^{-1})\) in the eigenbasis of \(c\), \(t\in\mathbb C^\times\). Keep the inclusion representation of \(A\) and conjugate \(B\) by \(D(t)\). They agree on the edge group, so give a representation \(\eta_t\) of \(K\). In this eigenbasis the upper-right entry of \(D(t)b_iD(t)^{-1}\) is \(t^2(b_i)_{12}\), its lower-left entry is \(t^{-2}(b_i)_{21}\), and its diagonals are constant. Thus the coefficient of \(t^{2k}\) in the Laurent polynomial \(\operatorname{tr}(\eta_t(h))\) is
\[
 \prod_{i=1}^k(b_i)_{12}\cdot
 \operatorname{tr}(a_1 e_{12}a_2 e_{12}\cdots a_k e_{12})
 =
 \prod_{i=1}^k (b_i)_{12}(a_i)_{21}\ne0.
\]
The final equality is elementary rank-one matrix multiplication; nonvanishing follows from the self-centralizer premise and NIU. Hence trace variation is forced.

### 2b. Cyclic HNN bending

Let \(K=\langle A,s\mid s^{-1}cs=d\rangle\) with \(C_A(c)=\langle c\rangle\), \(C_A(d)=\langle d\rangle\). For a hyperbolic cyclically reduced word, rotate it cyclically to
\[
 h=s^{\epsilon_1}a_1\cdots s^{\epsilon_k}a_k,\quad
 \epsilon_i\in\{+1,-1\},\quad k\ge1,
\]
where no cyclic pinch occurs. Bend \(s\mapsto D(t)s\), fixing \(A\), valid since \(D(t)\) centralizes \(c\).

After cyclic regrouping the trace is the trace of a product of \(k\) factors \(D(t)^{\epsilon_i} b_i\). According to successive signs \((\epsilon_i,\epsilon_{i+1})\), the intervening matrix \(b_i\) is respectively
\[
 (+,+):sa_i;\qquad (+,-):sa_i s^{-1};\qquad
 (-,+):a_i;\qquad (-,-):a_i s^{-1}.
\]
Write \(j_i=1\) if \(\epsilon_i=+1\), \(j_i=2\) otherwise. The leading Laurent coefficient at \(t^k\) is
\[
 \prod_{i=1}^k (b_i)_{j_i,j_{i+1}}
\]
(cyclic subscripts), by taking the expanding diagonal projection at every \(D(t)^{\epsilon_i}\). All these factors are nonzero. For same signs they are diagonal entries, nonzero by the second NIU observation above. For mixed signs a zero off-diagonal would make the intervening matrix commute with \(c\). In the \((+,-)\) case this would make \(a_i\) commute with \(d\), so \(a_i\in\langle d\rangle\), giving the forbidden pinch \(s a_i s^{-1}\); in the \((-,+)\) case it makes \(a_i\in\langle c\rangle\), the other forbidden pinch. Hence trace varies.

The HNN criterion does not require that the two cyclic subgroups be nonconjugate, only that they be self-centralizing in the base. It also does not require the base to be free.

## 3. Full detection for finite trees of maximal-cyclic free splittings

Combine §§1 and 2 in the following precise special class.

**Theorem.** Let \(K\le\mathrm{SL}_2(\mathbb Q)\) be torsion-free NIU, and suppose it is the fundamental group of a finite tree of finitely generated free groups with infinite cyclic edge groups maximal cyclic in both adjacent vertex groups. Then **every nonidentity element \(h\)** of \(K\) has nonconstant trace on an irreducible component of \(\operatorname{Hom}(K,\mathrm{SL}_2(\mathbb C))\).

Proof. Each edge cyclic group is self-centralizing in the whole total group. To see this directly, pick a lift of the edge in the Bass–Serre tree and its generator \(c\). The fixed subtree of \(c\) contains that edge. At either adjacent vertex \(c\) is a generator of its own maximal cyclic centralizer. Whenever a further adjacent edge is fixed by \(c\), its stabilizer is maximal cyclic in the vertex stabilizer, so equals \(\langle c\rangle\), and the same generator property holds in the next vertex. Moreover at any fixed vertex there is at most one fixed edge above each adjacent quotient-edge orbit: distinct lifts correspond to distinct cosets of a maximal cyclic subgroup in a free group, and that subgroup is malnormal, so cannot have a nontrivial common element in two distinct conjugates. Consequently the projection of the fixed subtree to the finite quotient tree is locally injective and therefore injective. Any element centralizing \(c\) preserves its fixed subtree and the quotient projection, so fixes the chosen edge, hence is in \(\langle c\rangle\). Thus the self-centralizer condition of §2 holds in each factor of every edge cut.

If \(h\) is elliptic in the full Bass–Serre tree, it is conjugate into a free vertex group; §1 gives trace variation. Otherwise its axis crosses some edge orbit repeatedly. Collapse all other edge orbits: the axis's projection remains an infinite path in the one-edge tree (collapsing connected subtrees of a tree cannot cancel a retained edge against itself), so \(h\) is hyperbolic for that cyclic amalgam. Apply §2a. Trace varies in the corresponding algebraic family; its image lies in an irreducible component or closure of an irreducible family, so some irreducible component has nonconstant trace. \(\square\)

This is not equivalent to residual freeness: the proof requires no laws about free-group solutions in the total group. These groups are locally indicable by Howie, and the theorem supplies the additional finite-stage character variation that local indicability by itself does not.

A related criterion applies to a finite cyclic graph that is 1-acylindrical at edges (e.g. maximal cyclic images with distinct incident edge orbits having nonconjugate images in each free vertex). Each edge generator then has fixed subtree a single edge, giving self-centralizers in cut factors. Cutting an edge crossed by a hyperbolic element gives an amalgam or an HNN splitting and §2 applies. For elliptic elements in graphs with cycles, use §1's joint-dominance condition when available. Neither condition is automatic for arbitrary cyclic graph hierarchies.

## 4. Bounded-index transfer of arbitrary complex trace variation

This strengthens the earlier positive-Schottky induction argument for virtually residually free groups: no positivity or real family is needed.

Fix \(h\in H\) of infinite order and an index bound \(N\ge1\), and put \(M=N!\). Apply the established finite-stage character pinning to the fixed elements \(h^{Mk}\) for \(1\le k\le N\) and all degrees \(\le2N\). There is \(K_0\) after which all those induced trace values lie in finite sets.

Let \(K\ge K_0\) be finitely generated and \(J\le K\) of index \(n\le N\). Suppose an irreducible algebraic family of degree-two representations \(\sigma:J\to\mathrm{SL}_2(\mathbb C)\) has nonconstant trace on \(h^M\in J\). Every conjugate of \(h^M\) lies in \(J\), since the action on \(n\) cosets has permutation order dividing \(M\). Induce \(\sigma\) to \(K\), obtaining dimension \(2n\). For coset representatives \(t_i\), \(t_1=1\), set \(z_i=\operatorname{tr}\sigma(t_i^{-1}h^M t_i)\). The induced trace on \(h^{Mk}\) equals
\[
 \sum_{i=1}^n P_k(z_i),
\]
where \(P_k\) is the degree-\(k\) monic polynomial expressing trace of the \(k\)-th power in determinant-one dimension two (\(P_0=2,\ P_1=T,\ P_{k+1}=T P_k-P_{k-1}\)). These sums are finite-valued regular functions on the irreducible family by pinning, hence constant. By induction on \(k\) their monic leading terms give constant power sums \(\sum_i z_i^k\) for \(1\le k\le n\). Newton's identities then give a fixed multiset of roots \(z_i\); each \(z_i\) is a finite-valued regular function, hence constant. This contradicts the chosen variation of \(z_1\).

Thus no such family exists at sufficiently late bounded-index subgroups. In particular there cannot be a cofinal family of torsion-free NIU stages admitting virtual decompositions of uniformly bounded index into the finite maximal-cyclic tree groups of §3. The same method applies to any splitting/hierarchy which detects the fixed power by trace variation, even if the groups are not residually free. Unbounded index is not covered; degree pinning yields no uniform bound for inducing from arbitrary finite index.

## 5. What local indicability alone cannot accomplish in the actual arithmetic tree branch

The prior abstract direct-limit example of locally free perfect groups without finite quotients shows immediately that local indicability does not rule out a countable increasing perfect union. A sharper finite-stage limitation follows just from perfection and no finite quotients, independent of representation uniqueness.

Fix a finite subset \(F\subset H\), a derived depth \(r\), and an index bound \(N\). Because \(H\) is perfect, express each \(h\in F\) by a finite nested product of commutators of depth \(r\). Collect their finitely many leaf elements \(L\subset H\). Since \(H\) has no finite quotient, for every fixed finite group the homomorphisms of sufficiently late stages into it kill \(L\). Otherwise take an increasing countable exhaustion by finitely generated stages; there are finitely many restrictions on each stage, and a diagonal subsequence of offending homomorphisms with fixed nontrivial leaf image gives a homomorphism of \(H\) to that finite group, contradiction. In particular this applies to all symmetric groups of degree \(\le N\).

For every sufficiently late \(K\) and every subgroup \(J\le K\) of index \(\le N\), the leaf elements lie in the kernel of the permutation action on \(K/J\), hence in \(J\). Therefore
\[
 F\subset J^{(r)}
\]
where \(J^{(r)}\) denotes the \(r\)-th derived group. Thus no bounded-index, bounded-depth solvable quotient detects a fixed core at late stages. Even if all these stages were locally indicable, their nontrivial abelian characters could always arise in directions outside the previously fixed core. To obtain a contradiction one needs uniform trace variation on a fixed core (as in §§1–4), not just a nontrivial homomorphism to \(\mathbb Z\) somewhere in each stage.

The tree-action criteria for local indicability do not automatically give this variation in the hard rational branch. For a finitely generated nonabelian Zariski-dense \(K\le\mathrm{SL}_2(\mathbb Q)\), an unbounded nondiscrete local closure at a prime is open, since the nonzero Lie algebra of the closure is normalized by the Zariski-dense \(K\) and hence is all of \(\mathfrak{sl}_2\). An open unbounded subgroup is the full local group (one may use the standard rank-one local theorem). In particular for the p-dense one-prime stages, the p-tree local action on the \(p+1\) neighbors is the full \(\mathrm{PSL}_2(\mathbb F_p)\) action, nonnilpotent for every \(p\) (for \(p=2,3\) it is \(S_3,A_4\)). Every finite-index subgroup remains locally dense, since the local group has no proper finite-index subgroup. Thus results about virtual indicability from **nilpotent local action** do not apply here, even after finite index; see Caprace and Le Boudec, [Indicability, residual finiteness, and simple subquotients of groups acting on trees](https://arxiv.org/abs/1708.04590).

Likewise the actual edges in the p-tree have finite index in their vertex stabilizers. When those stabilizers are nonabelian free groups, their edge groups are not cyclic, so Howie's cyclic hierarchy theorem and the preceding bending argument do not apply to that particular splitting. A new alternate splitting or relative character deformation criterion is needed.

As a rational split contrast illustrating the missing NIU condition, a torsion-free finite-index principal congruence subgroup of \(\mathrm{SL}_2(\mathbb Z[1/p])\) (level \(\ell\ge3\) prime to \(p\)) is an irreducible lattice in \(\mathrm{SL}_2(\mathbb R)\times\mathrm{SL}_2(\mathbb Q_p)\), and has finite abelianization by the Margulis normal subgroup theorem for S-rank two (the derived subgroup is noncentral by Zariski density, hence finite index). It has a finite p-tree graph of finitely generated free integral vertex stabilizers with finite-index edges, is torsion-free, linear and residually finite, but is not even indicable. This is not NIU because it contains powers of integral elementary unipotents. Thus neither free vertices nor finite-index edge embeddings nor split rational linearity alone gives local indicability.

**Status:** cyclic-tree dominant extension and NIU bending furnish substantial new trace detectors for locally indicable hierarchies, including hyperbolic elements and bounded-index transfer. The actual finite-index-edge Bruhat–Tits stages have not been shown to admit these alternate hierarchies, and local indicability without a fixed-core detector remains insufficient. No NIU resolution is obtained.
