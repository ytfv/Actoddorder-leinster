# Virtual irreducibility: factorial reduction, profinite adjoint part, and a faithful noninjective countermodel

Status: rigorous clarification of the VI obstruction; no proof of VI for the particular singular norm-tail representations.

Let G=PSL₂(Q), H full Springer, Λ globally commensurated integral Zariski-dense subgroup, and φ an H-central normalized positive-definite function in the proposed nontrivial high-prime compact tail. The desired condition is
\[
\text{(VI)}\qquad A_\tau\cap\pi_\tau(L)'=\mathbb C\quad(L\le_f\Lambda),
\quad \tau=\phi|_\Lambda,\quad A_\tau=\pi_\tau(\Lambda)''.
\]

## 1. One can make a factorial reduction on H without losing extension to the tail

Let π,v be the GNS representation of φ on G. On the closed H-cyclic subspace W_H, the restriction is the trace GNS for σ=φ|H; identify this with L²(Nσ,σ). The commuting right H action defined by H-centrality on the full GNS implements conjugation together with left H; their diagonal action fixes v.

For any nonzero central projection p of Nσ, the vector pv lies in W_H and is fixed by diagonal H (since p is central). Therefore
\[
\phi_p(g)=\langle\pi(g)pv,pv\rangle/\|pv\|^2
\]
is another H-central positive-definite coefficient, still carried by the very same tail representation, with restriction to H the normalized conditioned trace σ on central support p. This argument makes no claim that φ is a sum of these coefficients on all of G (mixed coefficients off H may be present).

Disintegrate σ over the center of Nσ into factor traces. Since H is countable, its tracial state space is compact metrizable in pointwise topology. For any extreme factor trace in the support of this disintegration measure, take central measurable subsets where the first finitely many prescribed group coefficients are arbitrarily close to the target, with positive measure, and condition as above. Weak-* compactness of the state space of the tail C*-algebra gives an H-central state with restriction that target trace. If φ|Λ is nonregular, at least one factor trace in the support has nonregular Λ-restriction (the original trace is the integral of these restrictions and regularity is a closed linear condition). Thus a surviving singular tail can be studied with Nσ a factor.

This does not imply that its restriction to Λ is a factor, much less VI.

## 2. The actual finite-index relative commutant is a finite adjoint type, not a left type

If Aτ is a factor, then for every finite-index subgroup L≤Λ the relative commutant \(A_\tau\cap\pi_\tau(L)'\) is finite-dimensional. One way to see it is the standard finite-index bound: L²(Aτ) is generated as a right πτ(L)''-module by at most [Λ:L] group coset vectors; the finite-index inclusion has finite-dimensional relative commutant. Equivalently first pass to a normal finite-index subgroup L₀: the relative commutant D₀ is acted on by the finite group Λ/L₀ by conjugation, with fixed algebra \(\mathbb C\) because Aτ is a factor. Such an ergodic finite-group action on a finite von Neumann algebra has finite-dimensional algebra: for a nonzero projection p of D₀, finite-group averaging gives
\[
\sum_{q\in\Lambda/L_0} q\cdot p=|\Lambda/L_0|\operatorname{tr}(p)1.
\]
One summand is p, so every nonzero projection has trace≥1/|Λ/L₀|. Therefore no diffuse part and only finitely many minimal projections, giving finite-dimensionality. D_L⊂D₀.

In particular failure of VI gives a nontrivial **finite-image adjoint representation** of Λ, on the traceless part of a finite-dimensional D₀. Conversely a nonzero traceless finite-image adjoint type in Aτ is fixed by its finite-index kernel and witnesses failure of VI. This is the precise compact-type issue.

It is not a finite-dimensional subrepresentation of the *left* trace GNS representation. A finite-dimensional subspace \(D_0\subset A_\tau\) normalized under conjugation yields bounded intertwiners between the left representation and its finite-dimensional twists, acting by left multiplication. These intertwiners are not generally Hilbert–Schmidt operators on the infinite left Hilbert space. The Bourgain–Varjú argument excluding finite-dimensional left types therefore does not exclude them. Turning an arbitrary bounded intertwiner into a Hilbert–Schmidt one would be a substantive extra step, and in general is false (the regular representation already absorbs finite-dimensional twists).

## 3. The global relative commutant has compact profinite Λ-action, but H-action need not be compact

In the factorial H-trace representation define the weakly closed algebra
\[
D=\bigvee_{L\le_f\Lambda}(N_\sigma\cap\pi_\sigma(L)').
\]
It is H-normalized by commensuration; its H-fixed algebra is scalar. The H-action on L²(D) has no finite-dimensional nonconstant invariant subspace, by actual Springer finite-dimensional uniqueness (unitary finite-dimensional representations of H are trivial).

Nevertheless the restriction of this action to Λ has compact **profinite** closure in the strong topology on L²(D). Every vector represented by an element of the directed union is fixed by a finite-index L, and hence has finite orbit under Λ; the span of these vectors is dense in L²(D) by finite-trace bounded strong approximation. On finitely many such vectors the action factors through a finite quotient (intersect their finite-index normal cores). The closure is therefore contained in the inverse-limit compact product of these finite orbit actions, and is itself profinite. Thus any nontrivial D yields an ergodic action of H whose nonconstant part is weakly mixing for H while profinite for Λ.

This is a precise finite-dimensional extraction target, but the contrast is not itself contradictory: quasi-regular unitary representations of a group on cosets of a commensurated subgroup exhibit finite subgroup-orbits with potentially infinite global orbits. A proof must use the von Neumann trace structure or additional adelic continuity, not just profinite restriction.

If the relative commutants \(N_\sigma\cap\pi_\sigma(L)'\) have uniformly bounded finite dimension then D is a finite-dimensional directed union and must be scalar; this gives strong VI. If only the smaller relative commutants inside Aτ have bounded dimension, that does not establish this global uniform bound.

## 4. Faithful, weakly mixing, noninjective factorial traces can fail VI even on the actual virtually free rational subgroup

Here is an explicit group-theoretic countermodel to the inference from faithful/weakly mixing/noninjective alone. It satisfies neither the specific tail weak containment nor the H-central extension requirement, and is not a counterexample to Springer.

Pass to a finite-index torsion-free normal subgroup F of the actual integral Λ, by intersecting with a torsion-free congruence subgroup of PSL₂(Z). It is a nonabelian free group of finite or countably infinite rank, and remains Zariski dense and globally commensurated. Choose free basis letters a,b. Let σ:F→U(2) be the standard irreducible representation of S₃, mapping a to a transposition, b to a 3-cycle, other generators to identity. Let N₀ be the tracial free product of diffuse abelian probability algebras, one for each free generator. In each take a unitary u_j with diffuse distribution supported on a sufficiently short circular arc centered at 1 (say arguments |θ|<π/12), generating that abelian algebra. They are freely independent and generate N₀≅L(F). Let π₀:F→U(N₀) send each basis element to u_j, and define
\[
\pi(j)=u_j\otimes\sigma(j)\in N_0\overline\otimes M_2.
\]

**Generation of the full factor.** For j=a,b, the arcs supporting the spectral distributions of u_j multiplied by the distinct eigenvalues of σ(j) are pairwise disjoint. Spectral projection of π(j) onto the corresponding arcs recovers each \(1\otimes P_{\sigma(j),\zeta}\), hence recovers \(1\otimes\sigma(j)\). The two matrices σ(a),σ(b) generate M₂ by irreducibility and Burnside's theorem. We then recover every u_j⊗1 from π(j), including the remaining basis generators. Thus
\[
\pi(F)''=N_0\overline\otimes M_2,
\]
a noninjective II₁ factor.

**Faithfulness and weak mixing.** Every nontrivial reduced word π₀(w) is nonscalar: center each cyclic-power factor in the reduced free-product Hilbert space, obtaining a nonzero top-length tensor orthogonal to scalars, as in the earlier diffuse free-product trace proof. Hence π(w) is not scalar either. The trace coefficient σ_F(w)=(tr₀⊗tr₂)(π(w)) satisfies |σ_F(w)|<1 for w≠e. The left representation has no finite-dimensional constituents because already u_a⊗σ(a) has diffuse spectral distribution, hence no point spectral projections or left-representation eigenvectors. The trace is nonregular: a² is nonidentity, σ(a²)=I and tr₀(u_a²)≠0 for this short arc. Since F is ICC it is also nondecaying.

**Failure of VI.** For L=kerσ≤_f F the algebra π(L)'' lies in N₀⊗1, so its commutant within π(F)'' contains \(1\otimes M_2\). This is the actual nontrivial finite adjoint type, despite faithfulness, factoriality, noninjectivity and lack of finite-dimensional left types.

One can also transfer a countermodel to Λ if Λ has torsion. Replace L by its normal core in Λ and form the finite-index induced trace: average the finite set of conjugates of σ_F on F, extend by zero to Λ. Its representation restricted to F is contained in a finite sum of the conjugate factor representations and generates a finite direct sum of their distinct factor images (if some are equivalent combine copies). The map to the original factor is a central summand quotient of this finite von Neumann algebra. Its relative commutant of the normal core of L therefore contains a copy of M₂ on that summand. In the full induced von Neumann algebra this M₂ still commutes with the normal core, so the relative commutant is nonabelian. Choose a factor component of the induced trace on Λ where this commutant remains nonabelian (if all components were abelian the direct integral commutant would be abelian). More explicitly the center of the induced algebra is finite-dimensional, because its finite-index F algebra has finite-dimensional center and the extension is generated by finitely many coset unitaries: relative commutant of the F algebra is a finite-index commutant on each factor block. Thus one may take a nonzero central summand. Its restriction to F contains the faithful noninjective factor representation or a conjugate, and remains weakly mixing. Any normal group kernel intersecting F trivially is finite, because F has finite index; a Zariski-dense projective rational Λ has no nontrivial finite normal subgroup. Hence the component remains group-faithful. It is noninjective because its F von Neumann subalgebra has a noninjective summand and admits the trace-preserving expectation. It is nonregular because VI holds for the regular trace by infinite twisted conjugacy orbits (finite-index Zariski-dense core centralizers are trivial). This remains only an abstract trace on the actual subgroup, not a trace asserted to be in the high-prime tail.

## Exact gap

VI is now an isolated genuine finite-index **adjoint** statement. Its failure is compatible even with a faithful noninjective factorial trace of the actual free integral core, not merely a generic arbitrary group. The requisite extra input would be:
* force the local finite adjoint types to give a finite-dimensional H-invariant space (currently only compact profinite Λ-action is obtained);
* or use the particular congruence norm-tail C*-algebra to exclude finite adjoint types directly (uniform HS spectral gap controls actual matrix conjugation, not arbitrary singular trace GNS adjoints);
* or bypass VI by a finite-index/projective bimodule support theorem.

No valid argument deriving that input from the current hypotheses is known here.
