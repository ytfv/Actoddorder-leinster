# Relative central states and ordinary/local versus exotic representations

**Status:** exact relative H-central constraints and a full finite-local-product averaging theorem, together with an abstract primitive countermodel. No proof of relative rigidity on the full exotic ideal.

Work projectively (PSL₂(Q)) throughout the averaging discussion; in SL₂(Q) the corresponding statements hold outside center, with possible central characters handled separately. In the actual maximal NIU branch M contains center. H is the full-Springer rational subgroup, normal in maximal M; H and gHg⁻¹ generate G for g∉M; H is dense at every finite joint set of local places; Λ a globally commensurated ZD detector.

## 1. H-bi-invariant states necessarily detect the exotic ideal

For a normalized positive-definite function φ, the condition φ(h)=1 for all h∈H is equivalent to its cyclic GNS unit vector v being H-fixed, and hence to H-bi-invariance with φ(e)=1. It is stronger than H-conjugation invariance.

If \(|\varphi(g)|=1\) for some g∉M, equality in Cauchy–Schwarz gives π(g)v a scalar multiple of v. Then both H and gHg⁻¹ fix v, so pair-generation forces v G-fixed and φ≡1. Thus any nonconstant H-bi-invariant function has strict modulus <1 outside M. For M-bi-invariant functions, the modulus-one stabilizer is exactly M.

Let A=C*(G), and I be the kernel of the ordinary full real-adelic multiplier representation, as in the previous local-weak-containment note. If an H-bi-invariant state factors through A/I, its coefficient can be approximated on each Γ_T by ordinary local/adelic unitary coefficients. The uniform endpoint theorem proved there applies (it uses only approximate H-invariance and locality, not other features of δ_M), forcing coefficient 1 on each rational element. Thus this state is augmentation.

More generally in the cyclic GNS representation of any H-bi-invariant state, split the Hilbert space into \(\overline{\pi(I)V}\) and its orthogonal complement. Both reduce G; the complement factors A/I and its projected cyclic vector is H-fixed, hence G-fixed by the preceding argument. Consequently every nontrivial cyclic H-spherical component is supported nondegenerately on I. For the actual quasi-regular state 1_M, its GNS representation is irreducible infinite-dimensional (M-fixed space is the singleton H-fixed line); it therefore acts nondegenerately on I, and the restriction of the state to I has norm 1. This identifies the exact exotic ideal where the remaining state must live; it does not show that ideal has no such states.

## 2. Relative Powers averaging on the reduced group algebra

Let g₁,…,g_m be finitely many nonidentity projective rational elements. On the real projective circle choose a nonempty open interval U disjoint from each g_j U (choose a point not fixed by any g_j, shrink). With a fixed boundary point ξ, partition G into C={a:aξ∈U} and D its complement. Since H is real dense, choose arbitrarily many h_i∈H taking the closed complement of U into pairwise disjoint intervals: real Möbius hyperbolics with repelling point in U and attracting points in designated disjoint intervals do so at large powers, and density gives rational H-elements satisfying the same open condition. Then g_j C∩C=∅ and h_iD pairwise disjoint.

On the regular representation let P be projection to ℓ²(C), Q_i projection to ℓ²(h_iD), P_i=1−Q_i. For u_i=λ(h_i g_j h_i⁻¹), P_i u_i P_i=0. The decomposition \(u_i=Q_i u_i+P_i u_i Q_i\) and orthogonality of the Q_i give
\[
\left\|\frac1N\sum_i u_i\right\|\le 2/\sqrt N
\]
simultaneously for all g_j. This is the standard Powers estimate with all conjugators in H.

Thus every H-conjugation-invariant state on C*_r(G) is regular trace: it agrees with arbitrary H-conjugate averages, whose norms tend to zero on each nonidentity element. In particular no H-bi-invariant state factors through the reduced algebra. This proof needs ZD/real density and boundary geometry, not full uniqueness. The full exotic ideal is not contained in the reduced algebra as a faithful representation, so this reduced-state fact cannot be transferred there.

## 3. Relative Powers averaging on a uniformly tensor-tempered local factor

The same partition proof works on the local group G_v=PSL₂(Q_v) using measurable subsets \(C=\{a\in G_v:a\xi\in U\}\) of its Haar space and H dense at that place. At any non-Archimedean place use disjoint clopen intervals in the projective line, hyperbolic contraction and the same argument. It also works tensoring local regular representation with an arbitrary unitary representation of the other factors: projections P_i,Q_i act only on the regular factor, and the support move is unaffected.

Hence for ordinary representations of a product whose one designated local factor is tempered, the H-conjugate averages can simultaneously have norm ≤2/√N. If on that factor a uniform n-fold tensor power is tempered, the estimate becomes
\[
\left\|\frac1N\sum_i\pi(h_i g_j h_i^{-1})\right\|
\le (2/\sqrt N)^{1/(2n)}.
\]
Indeed for unit vectors v,w, absolute mean coefficient to the power 2n is bounded by the mean of absolute coefficients to power 2n (Jensen), which is a coefficient of \((\pi\otimes\bar\pi)^{\otimes n}\) on tensor vectors. That representation is tempered on the chosen factor by absorption, and the other-factor twist arbitrary. Taking supremum gives the bound. Type-I decomposition of the local factor and weak containment permit the estimate on all relevant direct integrals/amplifications.

A finite union of such families, possibly with different chosen factors and exponents, can be handled by successive H-conjugation averages. At each stage apply the estimate simultaneously to the finite list of conjugate group elements occurring in the current average. An already-small norm in an earlier family cannot increase under subsequent convex conjugation averaging.

## 4. p-adic near-trivial endpoint model (complements the earlier real endpoint)

Let T be the (q+1)-regular tree of PGL₂(Q_p), q=p, root vertex o. For 0<r<1 use the positive kernel \(r^{d(x,y)}\) on vertices, with GNS vectors δ_x. Positivity follows, for example, by assigning to edges independent unit pairs of vectors with inner product r and taking tensor products differing along finite root paths (the inner product is r to the size of symmetric difference of paths). All δ_x are unit vectors. Use the orthonormal basis
\[
e_o=\delta_o,\qquad e_x=(\delta_x-r\delta_{\operatorname{parent}(x)})/\sqrt{1-r^2},\quad x\ne o.
\]
Orthogonality follows from the distance identity outside a subtree, and analogous cancellation for nested subtrees. Recursion gives totality. Identify all r-models with the same ℓ² vertex-basis space.

A fixed tree automorphism g acts by \(e_x\mapsto e_{gx}\) whenever the edge orientation relative to the root is not reversed (all but finitely many x on the path [o,g⁻¹o]). On a reversed edge one has
\[
g e_x=\sqrt{1-r^2}\,\delta_{gx}-r e_{g\operatorname{parent}(x)};
\]
also \(ge_o=\delta_{go}\to e_o\), by the finite recursion for δ_{go}. Thus the representation converges in **operator norm for each fixed g** as r→1: the difference from the endpoint operator is zero on the complement of a fixed finite-dimensional coordinate space and tends to zero on its basis. Endpoint is trivial plus the signed permutation representation of unoriented edges. For SL₂(Q_p), which preserves vertex types, orient edges canonically by types and absorb the signs by a fixed basis change; the edge permutation representation is tempered (induction from compact open edge stabilizers, subrepresentation of the regular representation). Even on PGL₂ the sign twist of compact edge stabilizers is tempered.

We verify that the spherical complementary family near trivial occurs inside these r-models. Put K= PGL₂(Z_p), let \(f_n\) be normalized radial sums of e_x at distance n from o (f₀=e_o), and let T₁ be compression of a neighbor translation to the K-fixed space (normalized adjacency Hecke operator). For q=p direct counting of branches gives
\[
T_1 f_0=r f_0+b f_1,\quad
T_1 f_1=b f_0-\frac r{q+1}f_1+c f_2,\quad
T_1 f_n=c(f_{n-1}+f_{n+1})\ (n\ge2),
\]
where \(b=\sqrt{1-r^2}/\sqrt{q+1}\) and \(c=\sqrt q/(q+1)\). In the second identity precisely one reversed edge contributes the first two terms, the q others the third; on deeper spheres the branch toward the translated root has proportion 1/(q+1), yielding the stated normalized coefficients. For \(r>q^{-1/2}\) the vector
\[
w=f_0+\frac b r\sum_{n\ge1}(\sqrt q r)^{-(n-1)}f_n
\]
is square summable and satisfies \(T_1 w=\lambda w\), \(\lambda=(qr+r^{-1})/(q+1)\), by the displayed recurrence. On the even-vertex SL₂ action its normalized radial distance-two Hecke generator is \(T_2=((q+1)T_1^2-1)/q\) on these radial coefficients (two-step random-neighbor walk returns with probability 1/(q+1)). Thus w has eigenvalue \(\lambda_2=((q+1)\lambda^2-1)/q\).

The cyclic SL₂-subrepresentation from w is irreducible spherical: K'=SL₂(Z_p) fixed space of its cyclic span is generated by the Hecke translates of w, a line since the even-distance Hecke algebra is generated by T₂. A commuting projection is scalar on this cyclic line. Spherical representations are determined by this eigenvalue (equivalently the radial recurrence gives their coefficient); see [Casselman, Analysis on the tree](https://personal.math.ubc.ca/~cass/research/pdf/Treeanalysis.pdf) and [Lubotzky, Discrete Groups, Expanding Graphs and Invariant Measures, chapter 5](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/Lubotzky_Discrete%C2%B0groups_Expanders.pdf).

As r rises from q^{-1/2} to 1, λ₂ rises continuously from the top of the tempered spherical interval to 1. Every irreducible with parameter sufficiently near trivial is K'-spherical with eigenvalue near 1 (average over compact K' and distance-two Hecke kernel in the definition of Fell convergence), and is thus realized by this construction for r near 1, or is itself trivial. In particular these near-trivial representations embed in Hilbert models which converge in operator norm on each fixed group element to trivial ⊕ tempered. This is exactly the p-adic analogue needed below; it is an embedding into the full tree model, not a claim that its spherical cyclic summands alone converge in operator norm on fixed Hilbert spaces.

## 5. Finite ordinary local products: relative centrality implies a G-central trace

**Theorem.** Fix a finite set S of local places and let Q_S be the completion of the rational group algebra in the supremum of norms of restrictions of all continuous unitary representations of \(\prod_{v\in S}\mathrm{PSL}_2(\mathbb Q_v)\). Every H-conjugation-invariant state on Q_S has on G the form
\[
a\cdot1+(1-a)\delta_e,\qquad 0\le a\le1.
\]

Proof. Approximate the state by unit-vector coefficients in direct sums of ordinary local representations (universal direct sum is faithful on Q_S), and diagonalize on the countable G to obtain a sequence. We may take the approximants to be finite sums of irreducible local product coefficients: local type-I direct integrals allow each finite list of bounded coefficients to be approximated by a finite convex combination of fiber coefficients, and product irreducibles are tensor products. This removes any measurable-choice issue in endpoint embeddings. For each place v and integer k choose a decreasing near-trivial window N_v(k) consisting of trivial and complementary representations with endpoint parameter within 1/k (restrict initially to sufficiently small windows). The complement has Fell closure excluding trivial (a sufficiently close coefficient, averaged over K or K', gives a spherical vector with eigenvalue near trivial). It is therefore uniformly tensor-tempered: in the real case this follows from standard complementary matrix-coefficient estimates already used in the real endpoint note; in the p-adic case from [Gorfine, A spectral gap absorption principle, Theorem 3.7](https://doi.org/10.1007/s00208-026-03471-z) on closed dual sets excluding trivial, using that these spherical windows contain a Fell neighborhood of trivial, and tensor-power L^p criterion. The spectral projections for these type windows commute with the product representation and one another.

Pass to a subsequence on which weights of the finitely many places' N_v(k) projections converge for every integer k. As k→∞ these limiting weights decrease to an endpoint mass. Choose a slowly increasing cutoff k_n→∞ so the N_v(k_n)-weights converge to those endpoint masses simultaneously. Split each coefficient vector into its joint near-window component and its orthogonal complement. For fixed k, the latter can be truncated to vectors with at least one factor outside N_v(k); the discarded middle squared mass is bounded by the sum of differences between the fixed-k weights and endpoint masses, tending to zero as k→∞. There are finitely many disjoint away blocks by first away factor, each uniformly tensor-tempered at that place (bound depends on k, but fixed).

For the joint near-window vectors, replace each local factor by its endpoint model: the real norm-continuous \(1\oplus D_2^+\oplus D_2^-\) of the previous note; the p-tree embedding from §4. At each fixed rational g the coefficient error tends to zero because k_n→∞ and finitely many factors. Enlarging to the tree models is legitimate (isometric embedding preserving original coefficients before replacement). The endpoint replacements split into finitely many mutually invariant tensor blocks: one all-trivial block of squared weight tending, after subselection, to a∈[0,1]; each other block tempered at some place.

Fix a nonidentity g and tolerance. First choose k so the middle mass is below tolerance. Use §3 to choose a finite convex H-conjugation average of g with uniformly small norm on every fixed-k away block and every nontrivial endpoint block, by successive averaging across the finitely many places. This uses only finitely many fixed rational conjugates; therefore the near-window endpoint replacement errors on that average still tend to zero (no dependence of the cutoff k_n on growing conjugators). The state is H-central, so its value on g equals its value on this average. In the limiting coefficient sum the all-trivial block contributes exactly a, the other controlled blocks arbitrarily little, the middle arbitrarily little by choice of k. Orthogonal reducing block decompositions guarantee no cross terms. Let tolerances tend to zero. The value is a for every g≠e; a was chosen from the same endpoint subsequence independently of g. QED.

In particular a finite-place ordinary H-central spherical state cannot be the noncentral indicator 1_M, consistently with the earlier stronger H-bi-invariance local-norm argument.

## 6. Why the full adelic tail is a genuine extra issue

The preceding theorem is for a **fixed finite collection of local factors**, not arbitrary representations of the entire restricted product or their norm supremum over varying places. In an approximating sequence, nontrivial compact representation types can escape to primes tending to infinity, while every fixed factor becomes trivial. Finite-factor endpoint decompositions do not eliminate this tail.

The compact congruence gap of Λ₀ supplies Hilbert–Schmidt contraction for the conjugation representation of every finite modular quotient. It does not automatically provide a uniform *operator-norm* averaging bound on traceless matrices in arbitrarily high dimension. Multiplying an HS bound by the dimension-dependent norm comparison destroys uniformity. Nor does H-centrality of a limiting state allow averaging by elements chosen separately in each varying finite quotient; the conjugating elements must be fixed rational H-elements before taking the limit. Thus no full ordinary-adelic **central** state classification is claimed. (The H-*bi*-invariant case is already solved using our previous local weak-containment theorem, which uses a different finite-test mechanism.)

## 7. Abstract primitive countermodel to general relative rigidity

There is a countermodel matching essentially all previously used **abstract** primitive properties, though not faithful rational rank two or ambient simplicity.

Let K=SL₂(Q), L=SL₂(Z), I₀=K/L. Let F=A₆ act naturally on the six-point set S; its point stabilizer F₀=A₅ is maximal, self-normalizing and nonabelian simple. Put
\[
A=\bigoplus_{i\in I_0}F_i,\quad G_* = A\rtimes K,\quad
H_*=M_*=\left(\bigoplus_{i\in I_0}(F_0)_i\right)\rtimes K.
\]
K permutes the lamp indices. G_* acts on finitely supported configurations S^{(I₀)} relative to a chosen constant base configuration, with point stabilizer M_*.

Both G_* and H_* have full abstract Springer representation uniqueness, perfection and no finite quotients: any finite-dimensional representation kills all lamps. Distinct lamp factors have commuting images, and nontrivial images of the simple nonabelian lamps would produce a strictly descending chain of matrix centralizer algebras (the next image is in the previous centralizer but has noncommuting elements). Transitivity of K would force infinitely many nontrivial images if one exists, contradiction in finite End. Thus all finite-dimensional reps factor K. The natural unique 2D representation is not faithful, since it kills the lamp group.

M_* is maximal proper, so the action is primitive. Indeed an intermediate subgroup contains K and corresponds to a K-invariant lamp subgroup A' containing ⊕F₀. If an element has a coordinate outside F₀, commute it with a suitable single-coordinate F₀ element; self-normalization of F₀ ensures a resulting single-coordinate element outside F₀. Maximality gives that full F-factor, and K-transitivity yields all lamps. Then A'=A. The action is faithful (lamps act faithfully on configurations, K acts faithfully on indices modulo at most its center), and basepoint stabilizer is nonnormal, hence self-normalizing. H_*=M_* is normal in M_*, and any distinct conjugate pair generates G_* by maximality. H_* has only one finite orbit, the base configuration: K moves every nonempty finite support in infinitely many ways (otherwise finite union of its translates would be a nonempty finite K-invariant index set).

Let
\[
\Lambda_*=(\bigoplus_{i\in I_0}(F_0)_i)\rtimes L .
\]
It is globally commensurated: K-conjugation changes L to a commensurate subgroup; conjugation by a finitely supported lamp changes F₀ at finitely many coordinates, and restrict L to the finite-index pointwise stabilizer of these finitely many indices (L has finite orbits on K/L). Such restricted L commutes with that lamp, giving finite-index overlap. Λ_* detects every finite-dimensional rep closure by projection to the ZD commensurated L in K and the earlier all-representation detection theorem. Its orbits on the primitive set are finite by commensuration and containment in M_*.

Nevertheless \(1_{M_*}\) is H_*-bi-invariant positive-definite, not G_*-central (M_* nonnormal); its GNS quasi-regular representation is irreducible infinite-dimensional by the singleton finite H_*-orbit. This countermodel has full abstract uniqueness, maximal primitive action, pair-generation, commensurated detecting finite-orbit subgroup, and the problematic state. It does not have faithful rational rank-two inclusion or simple ambient G (the lamps are normal). It therefore isolates those additional ingredients as indispensable: abstract relative character rigidity from the above primitive/representation properties alone is false.

## Remaining gap

In the actual faithful rational Springer branch, ordinary finite-place H-central states are completely constrained, and every nontrivial H-spherical state lives on the exotic ideal I. But no argument yet eliminates H-bi-invariant states on that ideal from the special simple rational subgroup geometry. The abstract primitive countermodel prevents a general inheritance/relative-character theorem without that geometry, and the ordinary-adelic tail issue remains for H-centrality alone.
