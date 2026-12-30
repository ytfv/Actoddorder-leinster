# Springer 19.79: finite-adelic-discrete branch, recurrence and finite amalgam audit (2026-12-30)

**Status:** partial obstructions only. The actual missing implication is that the faithful rational rank-two image satisfying Springer contains a nonidentity unipotent. Wang's verified arithmeticity applies only afterward.

## 1. Explicit abstract Chabauty degeneration

Let `H <= SL_2(Q)` be unipotent-free (NIU) and discrete in the finite adelic group. Put u = E(1), K_f = product SL_2(Z_p). Then, in the **abstract discrete subgroup Chabauty space** `Sub(SL_2(Q))`,

    u^n H u^(-n) -> H ∩ {±I}.

Proof: For any fixed rational g, every u^(-n) g u^n lies in compact K_f g K_f. A discrete subgroup of a Hausdorff locally compact group is closed, and its intersection with a compact set is finite. If g belongs to infinitely many u^n H u^(-n), two of these conjugates of g coincide; hence g commutes with u^k for a nonzero integer k. Computation of the centralizer of a nontrivial unipotent in SL_2(Q) gives g=±E(t). It then commutes with u, and membership means g∈H. If t≠0, either g or g² is a nonidentity unipotent, impossible. Thus every noncentral rational g is eventually absent, while central elements have unchanged membership. The claim follows.

The same argument applies to any subgroup of H and in every finite-S arithmetic ambient group containing u and the subgroup. Projectively the limit is trivial. Consequently the proposed finite-adelic-discrete Springer counterexample is **not confined** in the abstract projective arithmetic ambient group and cannot be recurrent/boomerang even in this single integral unipotent direction. This is not a statement about topological Chabauty convergence of closed subgroups of the finite adelic group: u^n stays in the compact group K_f, where subsequential limits yield conjugates of H, not trivial.

Primary source audit:
- Bader–Gelander–Levit, *Spectral gap for products and a strong normal subgroup theorem*, https://arxiv.org/pdf/2411.07033, Thm 8.4 (confined subgroup of an irreducible lattice of a higher-rank standard semisimple group has finite index). This does not imply arbitrary H is confined, and the abstract degeneration above explicitly supplies unconfinedness. Intro Thm 1.5 asks for coamenability and density in a factor of every conjugate limit, also not automatic.
- Glasner–Lederle, *Strong subgroup recurrence and the Nevo–Stuck–Zimmer theorem*, https://arxiv.org/abs/2208.14758, main theorem has higher **Q-rank** rather than higher S-rank and requires boomerang recurrence. These hypotheses are not provided by Springer. Here recurrence in the indicated direction actually fails.
- Fisher–Mj–van Limbeek, *Commensurators of normal subgroups of lattices*, published J. Éc. polytech. Math. 2024, https://www.numdam.org/item/10.5802/jep.274.pdf, Question 1.6 explicitly asks whether a discrete subgroup with dense projections in a product of two semisimple local groups is a lattice; Prop. 1.7 extracts a discrete commensurated vertex subgroup, generally infinitely generated. Their proved Theorem 1.4 concerns normal subgroups of a lattice, not general thin groups. Brody–Fisher–Mj–van Limbeek, 2026 Expositiones Math. https://doi.org/10.1016/j.exmath.2025.125736, still states the general question conditionally. No new theorem covering the exact NIU rational thin case emerged.

## 2. Infinite-index edge alone does not give a finite-dimensional detector

Finite relators in the two-factor Bass–Serre setup can be witnessed in an amalgam of finite rank free groups with one infinite-index edge inclusion. This condition is not by itself enough to infer residual finiteness, virtual specialness or a compact detector of every nonidentity element.

Merladet Uriguen–Minasyan, *Property (VRC) and virtual fibering for amalgamated free products*, https://arxiv.org/pdf/2511.21293, Remark 7.7 specifically warns that the amalgam of free groups along virtual retracts can fail to be residually finite, with Burger–Mozes infinite simple examples A *_E B (E finite index in both). Their positive residual and VRC results (Cor. 1.5 / Thm 1.3 / Cor. 7.6) impose a virtually cyclic edge. Hall's theorem giving virtual free factors of individual finite rank free groups does not patch general amalgams.

In fact, add a free generator at each vertex of a Burger–Mozes example:

    (A * Z) *_E (B * Z) ≅ (A *_E B) * F_2.

Both edge inclusions now have infinite index. The original infinite fg simple group embeds by normal form and is killed by every finite-dimensional complex representation (a nontrivial representation would embed this infinite simple fg group; Malcev implies a nontrivial finite quotient). Hence infinite-index edge even on both sides does not alone give a bounded compact rep detecting arbitrary core. This example does NOT supply rational-faithful images of the invisible core.

## 3. Uniform bounded-degree compact detection cannot depend only on vertex ranks and translation length

For each d, there is a **residually finite** amalgam of finite rank free groups, with both edge inclusions infinite index, and a nonidentity core word of syllable length two, with natural rational matrix image of translation length two on one BT tree, killed by every unitary representation of degree ≤d. Vertex ranks are constant across the family. This construction has unipotents in the rational image and varies the rational core; it is not a counterexample to a stronger uniform NIU detector for a fixed prescribed rational core.

### 3.1. Uniform bound on compact representation restrictions

Write J_p=SL_2(Z[1/p]), let D=24d, and put M=3 lcm(1,...,8D). Choose a prime p≡1 mod M, using Dirichlet. Thus p≠3.

Serre, *Le problème des groupes de congruence pour SL₂*, Ann. Math. 92 (1970) 489–527, https://annals.math.princeton.edu/1970/92-3/p06, proves trivial congruence kernel for this real-field, |S|≥2 case. Larsen–Lubotzky, *Representation growth of linear groups*, https://arxiv.org/pdf/0805.0396 Prop. 1.1, gives the proalgebraic completion as the rational SL₂(C) factor times the profinite congruence factor. In particular every finite-dimensional unitary representation of J_p has finite congruence image: on a finite-index subgroup it agrees with an algebraic representation of SL₂(C), but any such representation taking the nontrivial powers of both upper and lower unipotent integral generators into U(D) must kill them (an algebraic representation takes unipotents to unipotents; unitary unipotents are identity). Algebraic density of each infinite cyclic root subgroup in its root group then shows the algebraic factor trivial. Consequently a unitary representation of degree ≤D extends through a finite quotient of product_{r≠p} SL₂(Z_r).

We bound the orders of elementary root images independently of p and r. For each local factor r, U(1) has finite-image order r^k. If k>0, some eigenvalue has order exactly r^k. Conjugation by diag(a,a^(-1)) for a∈Z_r^× changes U(1) to U(a²), so the eigenvalue set contains the orbit of that primitive eigenvalue under all squared units modulo r^k. The index of the square subgroup of (Z/r^k)^× is at most four (at most two for odd r), so φ(r^k)≤4D and therefore r^k≤8D. The same applies to lower F(1). Continuity shows each root factors through reduction modulo its respective order; for r>8D both roots are trivial, so the whole SL₂(Z_r) image is trivial. For every remaining factor, p≡1 mod r^k for both root orders by our choice of M. In SL₂(Z_r), the identity

    w(t)=E(t)F(-1/t)E(t),     D(t)=w(t)w(1)^(-1)

for t a unit gives that D(p)=diag(p,1/p) maps to identity, since p and p^(-1) are 1 modulo both root orders. Hence *every degree ≤D unitary representation of J_p kills D(p)*.

### 3.2. Free vertex groups and bounded syllable length

Let L_p=ker(J_p→SL₂(F_3)). Index is 24. Serre's tree amalgam theorem (Trees II §1.4) gives

    J_p = A *_C B,

where A=SL₂(Z), B=diag(p,1) A diag(p,1)^(-1), and C=A∩B (one p-congruence parabolic). Reduction mod 3 of C is surjective by CRT, since C contains the integral principal congruence subgroup of level p. Reduction of both vertices is also surjective. Therefore L_p has a single edge quotient graph in the same Bass–Serre tree, yielding

    L_p = A_3 *_{C_3} B_3

with A_3=A∩L_p, B_3=B∩L_p, C_3=C∩L_p. Both vertex groups are conjugate to the fixed integral level-3 principal congruence subgroup, which is torsionfree free of finite rank. Freeness follows from the action of PSL₂(Z)=C_2*C_3 on its tree and the absence of torsion in level 3; explicitly finite rational torsion has trace -2,-1,0,1,2, and a finite-order nonidentity matrix congruent I mod3 would have t=-1 and satisfy A²+A+I=0. Writing A=I+3B gives 3I+9B+9B²=0, contradiction mod3 after division by3 (trace2 implies identity for finite order). Thus rank is independent of p.

Since p≡1 mod3, h_p=D(p) belongs to L_p. Write W=[[0,-1],[1,0]], W_p=diag(p,1)W diag(p,1)^(-1). Then h_p=W_p W^(-1). Pick c∈C reducing to W^(-1) modulo3 (surjectivity). We have

    h_p = (W_p c)(c^(-1)W^(-1)),

where factors lie in B_3 and A_3 respectively and both are outside C_3 (because W_p,W move the opposite endpoint). Thus reduced cyclically syllable length two; the geometric p-translation length is also two. Every degree ≤d unitary representation of L_p induces to a unitary representation of J_p of degree ≤24d, and contains the original representation upon restriction; by §3.1 its value at h_p is identity.

Now take

    P_p=(A_3*Z) *_{C_3} (B_3*Z) ≅ L_p * F_2.

Both free vertices have fixed rank, edge finitely generated and infinite-index in both, group residually finite (free product of RF groups), h_p still two syllables and nontrivial. The restriction of any U(d) representation to L_p kills h_p. P_p has a rational matrix representation via its retraction to L_p≤SL₂(Q), detecting h_p and injective on the original vertices; extra generators are killed. The rational image contains unipotents, so this is not an NIU stage. The actual p varies, rational core varies, and immersion complexity of C_3 grows with p. This excludes only uniform bounds using coarse syllable/translation length and vertex rank alone, not bounds using actual rational core/edge immersion complexity or extra NIU proper-product geometry.

## 4. Precise remaining opportunity

A positive compact-detection theorem for the actual finite relator witnesses must use the rank-two rational NIU nature of the original map or some additional geometric control of edge immersions, not just infinite-index edge. If one edge inclusion is an actual retract E→A, every representation of B extends to the amalgam by composition with that retraction. For virtual retracts, compatibility of finite-index covers on both sides is needed; the counterexample in §2 rules out automatically gluing Hall retractions. A uniform bound for compact detection depending on fixed core rational matrix plus effective edge immersion data remains possible in principle, but no such bound was established by this audit.

## 5. Positive conditional compact detector from malnormality

If E0 is finitely generated and malnormal in BOTH finite rank free vertex groups A0 and B0, then the amalgam is hyperbolic (Bestvina–Feighn combination, or Gitik's malnormal quasiconvex amalgam lemma) and is virtually compact special by Wise's quasiconvex hierarchy theorem. See the primary Haglund–Wise combination paper https://annals.math.princeton.edu/2012/176-3/p02 and Wise's *The Structure of Groups with a Quasiconvex Hierarchy*, AMS 2021, for the actual malnormal/quasiconvex hypotheses. In this situation every infinite cyclic subgroup is quasiconvex and virtually retracts: choose finite-index P'≤P containing <h> and a retraction to <h>, compose with h↦−1 to get a unitary character whose induction to P has degree [P:P'] and satisfies ||ρ(h)−I||=2 (the induced restriction contains the original character). Thus if such certificates of uniformly bounded retraction index existed for the fixed core in cofinal finite-relator witnesses, they would contradict Springer compact detection. The existence of some virtual special cover does not give a uniform index. Actual full edge E is commensurated of finite index at each vertex, so malnormality of finite E0 cannot simply be presumed or forced by enlarging E0 to malnormal closure (the enlargement may leave E).

Hall covers also require a compatibility condition: to glue regular representations of finite vertex quotients, normal subgroups N_A,N_B must give the SAME kernel on E0. If they do, restrict their regular representations to the regular representation of their common E0-image with multiplicities, then match dimensions by direct sums. Hall virtual-free-factor covers individually do not ensure such equality; taking normal cores may shrink the kernels incompatibly. The failure of residual finiteness in §2 shows there is no general compatible-filtration theorem for arbitrary finitely generated free-group edges. In actual K with dense local p-projection, the full Iwahori edge E is even profinitely dense in K: for any finite quotient, the closure of its kernel in the locally simple p-adic factor is full, since that kernel has finite index and a proper finite-index closed subgroup is impossible. Thus it meets every relevant open coset of E, and E surjects in the finite quotient. One cannot use separability of E in ambient K to build a compatible canonical cover.
