# Hecke orbit averaging kills decaying tree-path invariant quasimorphisms

2026-12-30. Following the global virtual-quasimorphism transfer theorem bc9b005, this note proves actual vanishing for a substantial natural class of invariant quasimorphisms: those obtained by counting finite-range oriented path potentials decaying at infinity on the residual p-tree quotient. The argument uses exact **averaging over all right-a cycles of a finite Hecke sphere**, rather than finding one cheaply conjugated axis avoiding support. It also provides an exact abstract unique-irrep group with nonzero scl, showing that a nonzero homogeneous quasimorphism is not by itself a contradiction to Springer without faithful rational inclusion.

Setting: finite-adelically-discrete branch, minimal support S, p∈S, A=H_S p-discrete; complementary G^S-density and real density of H. A has infinite-covolume action on T_p and finite critical mass by f2c2108 (in particular quotient vertex space infinite measure). For q outside S put B_q=H_{S∪{q}}, infinite-index over A by complementary density. This argument does **not** assume B_q p-discrete (unlike the tempered-factor bound).

## 1. Every prime Hecke spherical mean tends strongly to zero on the residual quotient

Use X=H\(G_p×G^S), where the diagonal H is discrete because restricting complement to K^S leaves p-discrete A. Its right K^S-invariant L²-space identifies with L²(A\G_p), as in 222d6f3. Fix q outside S. Let T_(q,k) be normalized K_q-spherical Hecke averaging of local norm q^k (tree distance 2k), other coordinates trivial.

There is **no nonzero eigenvector of T_(q,1) with eigenvalue one** in this K^S-fixed space. Indeed it is an average of finitely many right unitary translations on K^S-fixed vectors. If the average fixes a vector, equality in the Hilbert-space convexity/variance identity forces each translated vector to equal it. Along with K_q invariance this gives invariance under all of G_q (the local compact group and the length-two Cartan double coset generate SL₂(Q_q)).

In residual coordinates, G_q and the other compact-factor invariance makes the corresponding F∈L²(A\G_p) left B_q-invariant. For b∈B_q, left multiplication by b on X identifies (b_p x,1) with (x,b_comp⁻¹); the latter gives the same function value by right q-factor invariance and outside-q integrality. The equality holds almost everywhere in residual Haar coordinates (equivalently use the exact K^S-invariant quotient identification and unitary action). Invariance extends to the closure of the p-projection of B_q by local strong continuity of translations on locally square-integrable functions on G_p.

That closure is either discrete or all G_p: B_q is Zariski dense, so if the closed p-adic subgroup is nondiscrete its nonzero Lie algebra, normalized by B_q, is all sl₂(Q_p) by simplicity. Thus it is open, and it is unbounded since it contains infinite discrete A. For SL₂(Q_p) an unbounded open closed subgroup is full: conjugate a principal compact open by an unbounded Cartan sequence, take a convergent subsequence of the compact rotation factors, and obtain a whole conjugate of one root group; together with a neighborhood of identity in the opposite root group, the root/diagonal identities generate both full root groups. This is the usual unbounded-open subgroup criterion. In the dense case F is constant almost everywhere, hence zero by infinite A-covolume. In the discrete case the covering A\G_p→B_q\G_p has counting fibers of cardinal [B_q:A]=∞, so any nonzero B_q-invariant pullback has infinite L² norm. Again F=0.

For completeness, the spherical means T_(q,k) now tend strongly to zero. The local tree even-vertex representation can use the bipartite Hilbert space of K_q- and adjacent-vertex-compact-invariant vectors (other compact coordinates still fixed), and the normalized one-edge Markov operator P given by off-diagonal compact projections. It is selfadjoint of norm at most one. The local Hecke sphere polynomial s_n(P) satisfies

q s_(n+1)(t)=(q+1)t s_n(t)−s_(n−1)(t), s₀=1, s₁=t,

by the tree neighbor recurrence, and radius 2k restricts to T_(q,k) on the even summand. In particular s₂(P)=((q+1)/q)P²−I/q. The absence of eigenvalue one for T_(q,1) shown above excludes spectral atoms at ±1 of P on vectors in the even summand. For every |t|<1 the characteristic roots of the recurrence have modulus <1, so s_n(t)→0. The spherical averaging operators are contractions, and spectral dominated convergence proves

**T_(q,k)→0 strongly on L²(A\G_p).**

Unlike 222d6f3 this does not assert a uniform rate at a bad prime. It is simply strong convergence, enough for the next exact orbit averaging.

## 2. Invariant axis quasimorphisms from decaying segment potentials vanish

Let ℓ≥1 be fixed and φ a bounded real alternating-under-reversal function of oriented geodesic p-tree segments of length ℓ, invariant under A. Assume φ is C₀ on the discrete set of A-orbits of such segments: for every ε>0, only finitely many segment orbits have |φ|≥ε. This includes any finite support potential on the quotient and the ordinary tree-path finite-pattern Brooks counting potentials of compact support. It does not assert every quasimorphism of the infinite-rank free A has this form.

For hyperbolic a∈A define q_φ(a) by the oriented sum of φ over the cyclic axis period of a (start positions of length-ℓ segments at each of the ℓ_p(a) successive vertices in one translation period). For finite order put q_φ(a)=0. This is the usual homogeneous path-potential quasimorphism: finite path sums have bounded defect from concatenation since oppositely traversed overlaps cancel and only length-ℓ patterns crossing junctions contribute O(ℓ||φ||∞); homogenization along axes gives the indicated period sum. The argument below merely needs that period identity and H-invariance, not this standard defect construction.

Assume q_φ invariant under every partial H-conjugation staying in A. Fix an infinite-order a∈A (hyperbolic at p by A-discreteness), let L=ℓ_p(a)>0, and pick a fundamental oriented axis segment I from o_a to a o_a. Define on left A-cosets of H

Φ(Ah) = Σ_{j=0}^{L−1} φ(h applied to the length-ℓ axis segment starting at vertex j of I).

It is well-defined by A-invariance. Consider any finite set of left A-cosets A\A g A in a complementary Hecke double coset. Right multiplication by a permutes this set, since a∈A. For each cycle choose h as starting representative and let m be its period. Then h a^m h⁻¹∈A, and its axis translation period consists exactly of the concatenation of h a^j I, j=0,...,m−1. Hence

Σ_{j=0}^{m−1} Φ(A h a^j)=q_φ(h a^m h⁻¹)=m q_φ(a),

where the last equality uses exact virtual conjugacy invariance and homogeneity. Thus **the average of Φ over every such Hecke sphere is exactly q_φ(a)**. No bound on the potentially huge period m is needed; unlike pointwise axis-return arguments, every coset in its cycle participates.

If φ has finite orbit support, a nonzero term in Φ requires that h o_a lie, modulo A, within distance L of one of finitely many starting-vertex orbits. Thus

|Φ(Ah)|≤L||φ||∞ F(Ah)

where F(Ax) on A\G_p is the indicator that A x o_a is in a specified finite set of quotient vertices. This is an L²-function, invariant by the right compact open stabilizer of o_a. Evaluation at identity in this subspace is a bounded functional: a fixed double coset has finite positive measure, and its value is the corresponding constant. The normalized Hecke average of F over the left A-cosets of norm q^k is exactly T_(q,k)F at identity (inversion exchanges left/right representatives; the spherical double coset equals its inverse). Strong convergence from §1 gives

average |Φ|→0.

Consequently q_φ(a)=0 by its exact orbit-average identity. For a general C₀ potential, truncate to the finitely many segment orbits with |φ|≥ε; the same bound holds up to Lε at every coset. Let k→∞ and then ε→0. Thus:

**Every H-invariant homogeneous quasimorphism on A represented by a bounded C₀ finite-range oriented p-tree path potential is zero.**

This includes compactly supported counting quasimorphisms, even if H-invariance is only a condition on their homogeneous cycle sums, rather than on the local counting function itself. It strengthens the earlier simpler statement that an H-invariant local segment pattern is trivial by p-density: no pointwise H-invariance of φ is assumed.

It also covers the closure of these path quasimorphisms in the translation-length weighted supremum norm. Explicitly, if an invariant q can for every ε>0 be approximated by a C₀ path quasimorphism q_φ with |q(b)−q_φ(b)|≤εℓ_p(b) for all infinite-order b∈A, the exact cycle identity for q forces its constant Hecke mean to differ from that of q_φ by at most εL (summing over finite cycles, divide by their lengths). The previous proof shows the latter means tend to zero, so q(a)=0. We do not claim this closure contains all homogeneous quasimorphisms of an infinite-rank free group.

The obstruction for arbitrary path potentials is genuinely at infinity: if an invariant q has a bounded finite-range potential but q(a)≠0, its potential cannot decay on segment orbits; the Hecke cycle averages persist while the means escape every finite region. Ordinary virtual character vanishing or transfer alone does not exclude such nonlocal potentials.

## 3. Link to full abstract uniqueness: exact countermodel with nonzero q and scl

Even finding a nonzero invariant q and transferring it to H does not itself contradict the **abstract** Springer representation-count hypothesis. There is a countable perfect, no-finite-quotients group with full irreducible uniqueness and nonzero homogeneous quasimorphism.

By Hyde–Lodha–Rivas, *Two new families of finitely generated simple groups of homeomorphisms of the real line*, https://arxiv.org/abs/2102.02419, published Journal of Algebra (2023), Corollary 1.0.7, there exists a finitely generated infinite simple group J admitting a nontrivial homogeneous real quasimorphism. This is a primary existence theorem, not an assumption about all simple groups.

J has no nontrivial finite-dimensional complex representation: any nontrivial representation would be injective by simplicity, and a finitely generated complex linear group is residually finite (Malcev's theorem), impossible for an infinite simple group. J is perfect and has no nontrivial finite quotient.

Set

G_abs=SL₂(Q)×J.

It is countable, perfect, and has no nontrivial finite quotient. Every finite-dimensional complex representation kills J, so the unique irreducibles in each dimension are exactly those of SL₂(Q), its natural symmetric powers. (Their classification by elementary unipotent logarithms and Gauss extension was proved directly in 14b48ea.) Pullback of the nontrivial homogeneous quasimorphism from J gives a nontrivial one on G_abs. In particular scl is nonzero somewhere by Bavard duality; more directly a homogeneous nonzero q on a perfect group gives a positive stable commutator length lower bound on an element where q is nonzero by the defect inequality on commutators.

This model is not faithfully embedded in rational SL₂ (the unique two-dimensional irreducible kills J). It does not model the residual free A or its local arithmetic. It **does** rigorously separate the global quasimorphism conclusion from abstract irreducible uniqueness, no finite quotients, and perfectness. Any successful contradiction from a nonzero quasimorphism in the Springer problem must use the faithful rational rank-two image or further specific arithmetic constraints.

## Status

The global virtual-quasimorphism transfer theorem now yields an actual vanishing result for an important class of local candidates, by an exact Hecke cycle average that bypasses the previously uncontrolled conjugator depths and cycle lengths. It does not show arbitrary homogeneous quasimorphisms on the residual free A have C₀ path potentials or are approximable in the stated weighted norm. Nor does abstract representation uniqueness exclude nonzero global q, as the simple-group product example shows. Neither existence of an invariant nonzero q in the actual rational H nor general vanishing is proved.


## 4. Every quasimorphism admits pointwise finite-edge truncations; any nonzero invariant one must survive in the tails

The free/virtually free structure of A gives a sharper way to formulate precisely the approximation obstruction. Let A₀ be a torsionfree finite-index normal subgroup (exists for a discrete rational tree group as in the recurrence note). The quotient graph Y₀=A₀\T_p has fundamental group A₀. Choose a maximal subtree, and enumerate the remaining unoriented edges; oriented residual edges give a free basis (choose base paths in the tree). For a finite initial edge set F_N, the retraction r_N:A₀→the free factor on those edges kills all other basis elements.

For any homogeneous quasimorphism q on A of defect D define q_N^0=q|_(A₀)∘r_N, of defect ≤D. It converges pointwise to q|_(A₀), since each word uses finitely many basis edges. Average over the finitely many conjugations by representatives of A/A₀ to make q_N^0 A-invariant (normality of A₀ and homogeneous conjugacy invariance ensure this finite average is invariant), preserving defect ≤D and pointwise convergence. Transfer this average to A and homogenize as in §1 of bc9b005 (ordinary finite-coset averaging formula for quasimorphisms); call the result q_N. Then q_N→q pointwise on A, with defects bounded uniformly by 2D. To see pointwise convergence on A, evaluate on a fixed positive power of each element lying in A₀.

For each fixed N, there is a constant C_N such that |q_N(b)| for every hyperbolic b∈A is bounded by C_N times the number of times its projected oriented axis period traverses a particular **finite edge set in A\T_p**. Here is the count. A hyperbolic element of A₀ has conjugacy class described by a cyclic period in Y₀. The free basis word of its conjugacy class can be read by deleting maximal-tree edges in that period (basepath tree edges do not add any letters). The retraction r_N keeps only traversals of the finite chosen F_N edges, with cancellation possibly reducing that word. On a word of length m in a *fixed finite alphabet*, |q|≤m(max absolute generator value+D) by successive use of defect. Homogeneous conjugacy invariance permits using that cyclic representative and gives the claimed bound for q_N^0. After averaging over the A/A₀ deck transformations, the finite supports still project to one finite set in A\T_p. To evaluate q_N on b∈A take b^d∈A₀ with fixed d=[A:A₀]; its period repeats that of b exactly d times in A\T_p, and divide by d. This gives the asserted bound, without assuming q_N itself is represented by a finite-range potential.

For any fixed a∈A infinite-order, repeat the finite Hecke sphere cycle computation from §2. For the right-a cycle of length m based at A h, define its q_N mean value as q_N(h a^m h⁻¹)/m; this is constant along the cycle by A-conjugacy. The finite-edge estimate bounds its absolute value by C_N times the mean number of support traversals along the fundamental segments h a^j I. Summing over all cycles gives an upper bound by a compactly supported base-vertex Hecke mean, hence

**for each fixed N, the Hecke sphere mean of q_N(h a^m h⁻¹)/m tends to zero as the sphere radius tends to infinity.**

For an H-invariant q the same mean for q is exactly q(a) at every radius. Therefore, if q(a)≠0, for every N there are arbitrarily large Hecke spheres containing a cycle element b=h a^m h⁻¹ with

**|q(b)−q_N(b)|/ℓ_p(b) ≥ |q(a)|/(2ℓ_p(a)).**

This follows by subtracting the two sphere means and using ℓ_p(b)=mℓ_p(a); one summand must have absolute value at least half the nonzero limiting mean difference.

Thus all quasimorphisms have explicit pointwise finite-edge approximations with uniformly bounded defects, but a nonzero invariant one necessarily has substantial values in arbitrarily remote Hecke cycles that cannot be captured by **any fixed finite free-factor truncation**. The obstruction is precisely nonuniformity in moving long conjugacy classes. It would be invalid to interchange pointwise approximation and radius→∞. Proving a uniform weighted approximation from the full Springer hypotheses would now imply vanishing, but no such proof is supplied.
