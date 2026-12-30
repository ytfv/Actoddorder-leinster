# Actual rational IRS and reduced-trace rigidity; limits of charmenability transfer

2026-12-30. This note audits primary character-rigidity theorems and gives exact new constraints for invariant random subgroups and induced positive-definite functions in the faithful rational setting. It does not prove charmenability or classify all full group C*-characters of the Springer candidate.

To avoid the finite central ambiguity, work with the projective image H≤PSL₂(Q), faithfully linear by the adjoint embedding. H is Zariski dense, has no finite quotients, dense real and finite local projections, and in the residual branch has full complementary density G^S with A=H_S=H∩K^S. No hidden arithmetic/lattice assumption is made.

## 1. C*-simplicity and reduced unique trace do apply, but not full character rigidity

The amenable radical of projective H is trivial. Indeed an amenable normal subgroup has rational Zariski closure normalized by H, hence normal in PSL₂ by density. It cannot be Zariski dense: a Zariski-dense subgroup has a finitely generated Zariski-dense core and contains a nonabelian free group by the Tits alternative. Thus its algebraic closure is trivial projectively.

Primary result: Breuillard–Kalantar–Kennedy–Ozawa, *C*-simplicity and the unique trace property for discrete groups*, https://arxiv.org/abs/1410.2518 (published PMIHÉS 2017), Theorem 1.6, states that a linear group is C*-simple iff its amenable radical is trivial. Their unique-trace theorem therefore also applies. Consequently **projective H is C*-simple and its reduced group C*-algebra has exactly the regular tracial state**. For the determinant-one group the amenable radical is contained in its finite center; one must use the projective version for simplicity.

This statement is about traces weakly contained in the regular representation, not all positive-definite central functions on H. The trivial character of nonamenable H is already a character of the full group C*-algebra that is not reduced. Thus the theorem cannot classify all H-characters or force charfiniteness.

The primary charmenability results of Bader–Boutonnet–Houdayer–Peterson, *Charmenability of arithmetic groups of product type*, https://arxiv.org/abs/2009.09952, Theorem A and arithmetic corollaries, apply to irreducible **lattices** in products and to specified arithmetic/S-arithmetic groups. They do prove regular/trivial extreme characters for SL₂(Q) projectively. Theorem 5.8 uses lattice/dense-projection boundary dynamics of an ambient product. Similarly Bader–Boutonnet–Houdayer, https://arxiv.org/abs/2112.01337, treats higher-rank lattices. Our H may be thin/infinite covolume in a product with dense projections; the lattice assumption is exactly missing and cannot be supplied by local density or commensuration. H is not being asserted arithmetic. Nor are charmenability/charfinite theorems hereditary to arbitrary subgroups (SL₂(Q) contains nonabelian free subgroups with abundant nonregular characters). Peterson–Thom whole-PSL₂(Q) character rigidity likewise uses the elementary unipotents, not arbitrary subgroups.

Even hypothetical charmenability gives a dichotomy involving amenable GNS von Neumann algebras, not automatically finite-dimensional ones. Full irreducible uniqueness rules out finite-dimensional nontrivial *unitary* reps, not all amenable infinite-dimensional factor representations. Thus neither implication may be assumed.

## 2. Every nontrivial IRS is locally dense at each real/finite place

An invariant random subgroup (IRS) means conjugation-invariant Borel probability on Sub(H). Let B be an IRS sample.

First, B is almost surely either trivial or Zariski dense. The algebraic closure of a rational subgroup is Q-defined (linear equations for vanishing polynomials have rational coefficients), so possible algebraic closures form a **countable** set (finitely generated ideals over Q). The map is measurable: containment of the subgroup in a fixed rational algebraic subgroup is a closed condition in Sub(H), and equality of Zariski closure is expressed by excluding the countable proper Q-defined subgroups underneath it. Conjugation-invariant probability on this countable set is supported on finite H-orbits. Since H has no finite quotients, such an orbit is a singleton. A singleton algebraic subgroup is normalized by Zariski-dense H, hence normal in PSL₂, so is trivial or the whole group. This proves the claim in the projective setting.

Fix any local factor G_v=PSL₂(Q_v) with dense H-projection (including v=∞). Push the IRS law by taking the local topological closure C_v of the rational sample B. This map is measurable because closure meets an open set exactly when B does; conjugation on the Chabauty space of closed subgroups is continuous. The pushed probability is H-invariant, hence G_v-invariant by density.

We eliminate two possible proper closure types on the nontrivial event.

**Discrete closure.** If C_v is discrete, it equals the projected B itself and is contained in the countable rational subgroup. If b is any fixed nonidentity rational element, there is a local g with g b g⁻¹ outside that countable set (noncentral local conjugacy class uncountable). Restrict the invariant law to the invariant event that C_v is discrete. Then probability of b∈C_v equals probability of gbg⁻¹∈C_v, which is zero. Countability of H implies B trivial almost surely on this event. In particular one cannot form a nontrivial IRS in H by a probability law on conjugates of an infinite discrete rational subgroup at a dense local factor.

**Compact closure.** At a finite p, a compact subgroup of PSL₂(Q_p) fixes vertices of the locally finite tree (no edge inversions). For a nontrivial compact subgroup C its fixed subtree is convex and has at most two boundary ends, since any nonidentity element fixes at most two projective boundary points. If the fixed subtree is bounded, its center vertex or edge gives a measurable equivariant assignment to a countable set with infinite G_p-orbits, impossible for an invariant probability. If unbounded, its boundary is nonempty by local finiteness and at most two points; assign the uniform probability on those points, giving a G_p-invariant probability on P¹(Q_p), also impossible (diagonal dynamics force support at its two endpoints, conjugation moves them). The bounded/unbounded alternatives are invariant. These assignments are measurable: vertex membership in the fixed subtree is the Borel containment condition C≤vertex stabilizer, and boundary cylinder intersection follows by existence of arbitrarily far fixed vertices along that cylinder. In the real case a nontrivial compact subgroup of PSL₂(R) fixes a unique point of the hyperbolic plane, giving invariant probability on that noncompact transitive space, impossible. Thus compact nontrivial closures cannot carry the pushed invariant probability. Faithfulness of the rational embedding eliminates trivial closure for nontrivial B.

A remaining nontrivial sample B is Zariski dense, and its local closure is nondiscrete and unbounded. It is then the full local group: the Lie algebra of a nondiscrete closed subgroup is nonzero and normalized by Zariski-dense B, hence an ideal of the simple local Lie algebra; thus the closure is open. For finite p an unbounded open closed subgroup of PSL₂(Q_p) is all (standard root-contraction argument using a Cartan-unbounded sequence, its compact rotation subsequence, and a fixed open principal congruence neighborhood). In the real connected group openness suffices.

**Therefore every nontrivial projective IRS sample is locally dense at every real and finite place, almost surely.**

This in particular excludes all nontrivial amenable IRS (a Zariski-dense rational subgroup is nonamenable). It strengthens the mere amenable-radical/C*-simplicity conclusion, but still allows a proper dense-subgroup IRS. No claim that all IRS are trivial/full is made.

## 3. Complementary density and infinite residual intersection of every proper noncentral IRS

In the residual branch push the IRS law also to closed subgroups of the complementary restricted product G^S. It is G^S-invariant since H dense there. The same countability argument excludes discrete closures of nontrivial samples: nonidentity rational elements have uncountable conjugacy classes already in a supported local factor, and the complementary rational projection is faithful.

Consequently B∩A is infinite almost surely for nontrivial B. Indeed otherwise, since K^S is open, the closure of B intersects K^S in the closure of the finite B∩K^S, isolating the identity of the full complementary closure and making it discrete. The infinite group B∩A is commensurated by B (preimages of commensurable compact opens), so is Zariski dense because B is. The usual strong approximation plus distinct-pro-prime splitting lemma (3c7bd91) now applies to B: it has a Zariski-dense integral complementary core and dense individual projections at all q outside S, so its closure in G^S is full. In particular its residual section B∩A is dense in K^S.

This gives an exact cofactorization: since K^S open and B dense in G^S, each H/A coset has a B representative. Therefore

**H=B A=A B,   [H:B]=[A:A∩B].**

For a proper B the index on the right is infinite, since a finite-index subgroup of H would give a finite permutation quotient, excluded. Thus a proper nontrivial IRS almost surely has a Zariski-dense congruence-dense **infinite-index** subgroup B∩A in the residual virtually free A; it cannot be an elementary or small subgroup of A.

Also H and A give the same conjugacy orbit of each such B: write h=a b and b normalizes B. This is not normality of B; it does not turn the IRS into a conjugation-invariant probability on a countable orbit. The subgroup space is uncountable even though H is countable.

The same argument in the full finite-adelic-dense branch (S empty) shows every nontrivial IRS sample B is itself fully finite-adelic dense and has infinite congruence-dense integral intersection, not merely individually p-dense. This does not establish that B=H.

## 4. Bounded-at-a-prime subgroups are never confined

Let D≤H have bounded projection at some finite prime q. Its closure fixes a tree vertex v. For a finite set F of nonidentity projective H-elements choose a boundary ray avoiding their finitely many fixed ends. Far enough along the ray no f∈F fixes a vertex (otherwise it would fix the ray end). Choose such a vertex of the same parity as v. The dense local H-action realizes a conjugator moving v there because the vertex orbit is open and transitive at that parity. The corresponding conjugate of D fixes that vertex and hence avoids F.

Thus D is nonconfined: the trivial subgroup is in the closure of its H-conjugacy orbit. In particular **every finitely generated subgroup is nonconfined**, because its rational denominator support is finite and it is bounded at another prime. This independently excludes any nontrivial URS containing a finitely generated subgroup; the IRS theorem above also excludes nontrivial IRS samples bounded at any prime.

There can still be infinite-rank subgroups dense at every local factor, so this does not prove general URS rigidity.

## 5. Exact partial trace ubiquity for representations induced from A

Charmenability's first axiom is that every nonempty compact convex H-invariant subset of normalized PD functions contains a character. For a useful natural family of states in the residual branch this holds directly.

Let σ be any unitary representation of A and take a normalized vector coefficient of Ind_A^H σ. For a finitely supported vector in the coset model, the coefficient is supported in a finite union of sets u_i A u_j⁻¹. Choose q outside S and all denominator supports of the finitely many u_i; at that q every such set is contained in K_q, hence all elements in the coefficient support fix the standard vertex. Given finite F⊂H\{1}, use the preceding fixed-vertex escape to find conjugators h with h⁻¹ F h entirely outside K_q. Its conjugated coefficient then vanishes on F. For an arbitrary vector approximate by finite-support vectors (coefficient approximation is uniform by the Hilbert norm), and take a diagonal sequence over larger F.

Thus **the regular character lies in the pointwise closure of conjugates of every normalized vector coefficient induced from A.** In particular regular is weakly contained in every nonzero Ind_A^H σ (conjugated vector states are states of the same representation). The same proof applies to zero extensions of positive definite functions on any bounded-at-a-prime subgroup, after choosing conjugators at that prime. These natural states therefore cannot witness a failure of trace ubiquity; their orbit closure already contains a regular trace. This does not treat arbitrary states on the full group C*-algebra.

## 6. Coinduction of residual random subgroups does not yield a nontrivial IRS

A natural attempt to create an exotic IRS from a free residual A is to take a nontrivial pmp action A↷(Y,ν) and coinduce to H acting on the product Y^(H/A) with independent coordinates and the usual A-valued Schreier coordinate twists.

Every nonidentity h∈H moves infinitely many complementary cosets. At any complementary q, restricting to spheres of norm q^k, the fixed-point fraction tends to zero (noncentral h may not be integral, in which case it does not fix the base vertex, but still a fixed-vertex fraction tending to zero holds: choose local tree base o, a nonidentity tree isometry fixes a proper subtree with at most two boundary ends, and the visual sphere proportions of that subtree tend to zero by decreasing cylinder approximation, or use the integral projective residue calculation when h integral, choosing q outside its finite denominator support). Such q can always be chosen for fixed h. H/A contains the whole spheres by complementary density. Hence infinitely many moved coset pairs, and one can select infinitely many pairwise disjoint pairs (x,hx) from a permutation with infinite support.

For each such pair, fixing a product configuration requires y_(hx) to be a specified measure-preserving A-transform of y_x. The variables are independent, and the probability of that equality is at most the maximal atom mass c<1 of the nontrivial base probability (zero if nonatomic). The infinitely many disjoint-pair constraints are independent and have joint probability zero. Countability of H proves the coinduced pmp action is essentially free projectively.

Thus this obvious induction of a nontrivial residual IRS cannot produce an exotic H-IRS: for nontrivial iid base action the resulting stabilizer law is regular/trivial subgroup. The single-point base action gives the trivial action instead. Other non-iid invariant laws are not excluded.

## Status

Reduced C*-simplicity/unique trace of projective H is established by the applicable primary linear-group theorem. At the level of full characters, existing charmenability/charfinite theorems do not apply without the missing lattice/arithmetic hypotheses. The new IRS constraints force every possible proper nontrivial IRS to be locally dense everywhere and, in the residual branch, to have a congruence-dense infinite-index intersection with A. Natural induced states already have regular traces in their conjugation orbit closures, and ordinary iid coinduction yields only free actions. These are genuine obstacles to constructing a contradictory invariant state/IRS by the proposed residual mechanisms. They do not rule out exotic non-induced states or proper dense IRSs, and no full charmenability/character-rigidity theorem for the actual candidate has been proved.
