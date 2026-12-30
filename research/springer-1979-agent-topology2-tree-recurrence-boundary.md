# Recurrence of a residual tree quotient is impossible under mixed local density

Status: new unconditional necessary condition in the finite-adelically-discrete branch. It strengthens the tree-orbit escape estimates to convergence of a critical orbital series, but does not prove the existence of a nonidentity unipotent.

## Theorem

Use projective groups to remove the finite central kernel. Let H be a subgroup of PSL2(Q) whose projections to PSL2(Q_p) and PSL2(R) are dense. Suppose A ≤ H is Zariski dense, is commensurated by H, and acts discretely on the Bruhat–Tits tree T_p. Then simple random walk on the quotient graph A\T_p is transient. In particular, for every vertex o,
 
    sum_{a∈A} p^{-d(o,a o)} < ∞.

At the standard lattice vertex this is equivalently

    sum_{a∈A} ||a||_p^{-2} < ∞,

where the norm of a determinant-one representative is the maximum of its four p-adic entry norms. The exponent 2 comes from the Cartan distance formula.

More generally, the same argument works if the destination real action is replaced by a nonelementary action through PSL2(Q_q), q different from p, provided H projects densely to both local factors.

No representation uniqueness or NIU is needed in this theorem itself. Those hypotheses in the Springer problem provide the actual commensurated discrete subgroup A in the hard branch.

## 1. Orbit recurrence and finite-index passage

The tree has degree p+1. The hitting probability from o of a vertex v at distance r is p^{-r}; indeed the radial distance to v moves down by one with probability 1/(p+1) and up by one with probability p/(p+1) before hitting zero. The expected total number of visits to v is therefore G(o,v)=p/(p-1) · p^{-d(o,v)}.

Projection of simple random walk on T_p to A\T_p is a well-defined irreducible Markov chain. Its Green sum at the image of o is the sum of G(o,v) over the orbit A o. Discreteness gives a finite vertex stabilizer, so the Green sum diverges exactly when the series in the theorem diverges. For an irreducible countable Markov chain this is equivalent to recurrence. In that case the original walk hits the orbit A o almost surely from every vertex and visits it infinitely often.

Recurrence passes to finite-index subgroups A_0≤A: decompose A into finitely many right cosets A_0 a_i; the distances d(o,b a_i o) and d(o,b o) differ by at most d(o,a_i o), so the orbital series are comparable up to constants.

We may choose A_0 finite index and torsionfree. Indeed the rational projective vertex stabilizers are cyclic of orders 1, 2 or 3 (finite subgroups of PSL2(R) are cyclic; rational determinant-one traces allow these orders). The graph of finite groups for the discrete tree action admits a map into Sym(6) injective on every vertex stabilizer: give each vertex its free action on six points, match edge restrictions by conjugating along a spanning tree and choose matching stable-letter permutations on the remaining edges. The kernel acts freely on the tree. This works even for a countably infinite graph of groups. Since A_0 is finite index, it stays Zariski dense and commensurated by H. We henceforth assume its quotient is recurrent and derive a contradiction.

## 2. Induced random walk with visual Poisson boundary

Let X_n be simple random walk on T_p starting at o. Write Ω=A_0 o; each point a o of Ω is uniquely labelled by a∈A_0. Let T_0=0, and T_{j+1} be the first visit to Ω strictly after T_j. Recurrence makes all of these stopping times finite almost surely.

By the strong Markov property and the isometric A_0-action, the labels a_j defined by X_{T_j}=a_j o form an ordinary random walk on A_0, with independent identically distributed increments of law μ (the first-return distribution). Its support generates A_0 as a semigroup: the tree path from o to a o, followed with positive probability by simple random walk, has finitely many visits to Ω and gives a path of the induced chain from 1 to a.

Let ν be the uniform visual measure at o on ∂T_p=P¹(Q_p). The usual Poisson boundary of simple random walk on a homogeneous tree is its end with this hitting measure. Equivalently, every bounded harmonic function is the Poisson extension of a bounded measurable end function; its values along almost every path converge to that end function. This also follows directly by harmonic exit measures on increasing spheres: the ratios of exit measure from a fixed vertex v to those from o converge to the positive boundary kernel p^{-β_ξ(v,o)}; bounded harmonic functions have bounded boundary functions by weak-* compactness, and the harmonic martingale gives uniqueness.

The first-return chain has exactly the same bounded harmonic functions, in the following sense. Restriction to Ω preserves harmonicity by bounded optional stopping. Conversely, if f on Ω is bounded and first-return harmonic, extend it to T_p by expectation of its value at the first hit of Ω (allow time 0). This is harmonic off Ω by the Markov property and on Ω by first-return harmonicity. Uniqueness follows by optional stopping at the a.s. finite hitting time. Thus ν is μ-stationary, and bounded μ-harmonic functions on A_0 are canonically represented by bounded functions on this visual boundary. No moment assumptions on μ are necessary; recurrence, rather than finite mean of return times, was used.

For any finite-index B≤A_0 the same construction works using B o. The induced B-walk is a subsequence of the induced A_0-walk, and both share the same tree end and visual measure class.

## 3. The other local action gives a unique boundary map on every finite-index core

The rational Zariski-dense A_0 acts nonelementarily on the real hyperbolic plane: an elementary real subgroup lies virtually in a point or pair stabilizer, all proper algebraic subgroups. The generating μ above is nonelementary. By Maher–Tiozzo, *Random walks on weakly hyperbolic groups*, arXiv:1410.4173, Theorem 1.1 and Proposition 4.16, a random walk with any nonelementary law on a countable group of hyperbolic isometries converges almost surely to the Gromov boundary, with unique nonatomic stationary hitting measure. This part of their theorem requires no moment hypothesis. Thus a_j o_R converges to a random real endpoint η with nonatomic law η_*P=m.

There is an A_0-equivariant measurable map φ:∂T_p→∂H² taking ν to m. Here is a direct argument avoiding any identification of the real Poisson boundary. For a continuous real-boundary test f, the function a↦∫f(a y)dm(y) is μ-harmonic. Extend it to T_p by the hitting prescription in §2. Its values along X_n converge to a measurable function of the tree endpoint ξ. Along the subsequence X_{T_j}, the same values are conditional expectations of f(η) given the induced walk path so far, hence converge to f(η). Take a countable separating family of test functions. It follows that η is measurable with respect to ξ, giving φ. Equivariance follows from starting the walk at b o for b∈A_0, since the walks and stopping rule are A_0-equivariant and visual measures at different vertices are equivalent.

Moreover φ is the unique B-equivariant measurable map ∂T_p→∂H² for every finite-index B≤A_0 (almost-everywhere with respect to ν). To see this, use first returns to B o, which form a subsequence of the A_0 returns. Its real endpoint is the same η, so its stationary hitting measure is m. Visual ν is stationary for the B first-return law. If ψ is any B-equivariant measurable map, then ψ_*ν is stationary in the target; Maher–Tiozzo uniqueness gives ψ_*ν=m. The Poisson extensions of f∘ψ and f∘φ agree on B o: at each b o their values both equal ∫f(b y)dm(y). By recurrence/hitting uniqueness they agree on every tree vertex; uniqueness of the bounded boundary function now gives f∘ψ=f∘φ ν-a.e. A countable separating family of f gives ψ=φ ν-a.e.

For h∈H, put B=A_0∩h^{-1}A_0h. This has finite index in A_0 since A_0 is commensurated. The map

    ψ_h(x)=h_R^{-1} φ(h_p x)

is B-equivariant. All p-adic Möbius transformations preserve the visual measure class, so ψ_h is well-defined modulo null sets. The uniqueness just proved thus gives ψ_h=φ a.e. Since H is countable, φ is H-equivariant on a common conull set (or equivalently modulo null sets for each h).

## 4. Local continuity contradiction

Take any sequence h_n∈H tending to identity in PSL2(Q_p). Eventually h_n lies in the compact stabilizer of o, which preserves normalized visual ν. Its actions on the compact boundary tend uniformly to the identity. For any measurable φ into a compact metrizable space, Lusin's theorem and measure preservation then give φ(h_n x)→φ(x) in ν-probability. Applying H-equivariance and φ_*ν=m gives

    h_{n,R} y → y in m-probability.

For a nonatomic probability m on the real projective circle, this forces h_{n,R}→1 in PSL2(R). Indeed an unbounded subsequence admits, by Cartan decomposition and compactness of rotations, a further subsequence contracting every point except one to a single boundary point. This contradicts convergence in probability to the identity under a nonatomic measure. A bounded subsequence converging to a nonidentity Möbius transformation would likewise force that transformation to fix m-almost every point, impossible because it has at most two fixed points. Hence the real inclusion of H is continuous for the p-adic topology.

Density of the p-adic image extends this homomorphism continuously to PSL2(Q_p)→PSL2(R): a continuous group homomorphism is uniformly continuous for the group uniformities, and the target locally compact group is complete. One can also see this sequentially: the images of a Cauchy sequence are Cauchy, eventually lie in a compact translate of a neighborhood, and have a unique limit.

But every such continuous homomorphism is trivial. A compact open pro-p subgroup maps to a compact subgroup of PSL2(R), conjugate to a subgroup of SO(2); its image, a continuous quotient of a profinite group, is itself profinite and hence finite (the only infinite closed subgroup of the circle is the circle). The kernel therefore contains an open subgroup. Being normal, it then contains a neighborhood of the identity in the upper unipotent root group; diagonal conjugations extend that to the full upper root group, and Weyl conjugation gives the lower one. The two generate PSL2(Q_p). This contradicts the dense, nontrivial real projection of H.

For a destination PSL2(Q_q), q≠p, the same continuity argument applies (the Cartan contraction property and at most two fixed boundary points are equally valid there). The image of a pro-p group is a compact pro-p group meeting the open pro-q congruence subgroup trivially, hence is finite; the identical open-normal-kernel argument gives the contradiction. This version requires A_0's action in the destination to be nonelementary, as it is whenever A is Zariski dense and unbounded there.

This completes the transience theorem.

## 5. Consequence for the hard Springer branch and limitation

In the finite-adelically-discrete branch, choose a finite set S of minimal cardinality such that A=H∩SL2(Z[1/S]) is infinite. Such a set exists since H is a union of these subgroups and rational finite subgroups have uniformly bounded orders. A is commensurated by H: outside S, rational conjugation changes the integral compact-open condition at only finitely many places and the resulting compact opens have finite mutual indices. It is Zariski dense, since the positive-dimensional identity component of its Zariski closure is preserved by every commensuration and hence normalized by the Zariski-dense H; it must be the whole simple algebraic group. For each p∈S, its p-integral intersection H∩SL2(Z[1/(S\{p})]) is finite by minimality of S, so its action on T_p is discrete. Applying the theorem for each of these p yields

    sum_{a∈A} ||a||_p^{-2} < ∞   for every p∈S.

This strengthens pointwise zero-density of orbit balls: summability of the normalized sphere orbit counts holds. In particular any proposed minimal-support construction with recurrent quotient, including recurrent infinite covers of cocompact graphs, fails independently of character uniqueness.

The theorem leaves transient infinite-rank quotients entirely possible. There is no argument here that Springer uniqueness forces recurrence, or a contradiction to simultaneous convergence at the finitely many critical local exponents. This is an additional necessary condition, not closure of the unipotent-existence gap.

Primary result used: Joseph Maher and Giulio Tiozzo, *Random walks on weakly hyperbolic groups*, J. Reine Angew. Math. 742 (2018), arXiv:1410.4173, Theorem 1.1 (convergence, uniqueness and nonatomic hitting measure, no moment condition) and Proposition 4.16 (boundary property).


## Separate obstruction: cross-local boundary kernels cannot exist

Let H be countable and dense diagonally in PSL2(R) × PSL2(Q_p) (the previously established joint-density property of the candidate Springer image). Give X=P^1(R) and Y=P^1(Q_p) their usual compact metrizable topologies and local visual probability classes. There is **no** measurable H-equivariant map

    κ: X → Prob(Y),

and likewise none from Y to Prob(X). In particular neither individual local boundary action of H, with its visual measure class, is Zimmer amenable. This is not a statement about the rational countable orbit action, nor about the joint product of the local boundaries.

Proof. Write ν for real visual probability and m=∫κ(x)dν(x). By joint density choose h_n∈H with h_n→1 in PSL2(R) and p-Cartan lengths tending to infinity. Along a subsequence, compactness of the two Cartan factors gives p-attractor α and repeller β in Y, with h_n y→α uniformly on compact subsets outside {β}.

As real h_n→1, they act uniformly near the identity on X, and their conformal Radon–Nikodym derivatives relative to ν converge uniformly to 1. Lusin's theorem (applied to the compact metric probability space Prob(Y)) then gives κ(h_n x)→κ(x) in ν-probability. In detail, choose compact sets of arbitrarily high ν-measure on which κ is continuous; uniform control of the derivatives makes the ν-measures of their h_n-preimages equally high. Uniform continuity on each compact set gives convergence in probability. Integrating continuous test functions against the kernels, which are bounded, and using equivariance, proves (h_{n,p})_*m→m weakly.

Let U be an arbitrarily small neighborhood of α, and take a continuous f:Y→[0,1] supported in U with f(α)=1. From convergence away from β and Fatou's lemma,

    m(U) ≥ ∫f dm = lim_n ∫f(h_n y) dm(y) ≥ 1 - m({β}).

Shrinking U gives m({α})+m({β})≥1. For each fixed h∈H, run exactly the same argument for hh_nh^{-1}. The real images still tend to the identity while the p-attractor and repeller become hα and hβ, hence m({hα})+m({hβ})≥1 for every h. There are only finitely many atoms of mass ≥1/3. By density in PSL2(Q_p) we can choose h moving both α and β away from this finite set: the sets of matrices taking either specified point into a given finite set are closed with empty interior. For this h the sum of atomic masses is <2/3, a contradiction.

The reverse direction exchanges real and p, using the same Cartan dynamics. When h_n→1 in PSL2(Q_p), eventually h_n belongs to the compact open vertex stabilizer, so preserves its visual probability on Y exactly; the Lusin argument applies unchanged.

For the amenability consequence use Bader–Furman, arXiv:1802.09931, Section 3 (definition of amenability via invariant measurable sections of compact convex bundles): the trivial bundle X×Prob(Y)→X has the diagonal affine action, so amenability would give κ. The direct kernel obstruction above is elementary and independent of the abstract amenability equivalence. Reference: https://arxiv.org/pdf/1802.09931#page=6 .

This rules out attempting to produce a cross-local boundary kernel just from amenability of rational point stabilizers. Even the full SL2(Q) has these nonamenable single-local actions, so the obstruction alone does not distinguish an NIU subgroup from the full group. It combines with the tree-recurrence theorem, where the induced random walk would in fact produce such a cross-local Dirac-valued kernel. To close the Springer gap a new NIU-specific or uniqueness-specific mechanism forcing this kernel (or recurrence) would still be needed.
