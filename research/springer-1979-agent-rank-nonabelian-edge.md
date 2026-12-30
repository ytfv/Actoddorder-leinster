# Nonabelian-edge graph stages: free-factor trace variation and finite-twist obstruction

Status partial; no proof of NIU exclusion. This note treats two exact mechanisms on finite graph-of-groups stages, beyond the earlier rank-count and uniformly virtually residually-free criteria.

Let H≤SL₂(Q) be hypothetical NIU Springer group, with no finite quotients, and K_i an ascending cofinal family of finitely generated actual subgroups. Every finite-dimensional H-representation has rational character (composition factors are symmetric powers).

## 1. Trace variation across a free factor, even without residually free ambient group

**Lemma.** Let K=L*F≤SL₂(Q) be an actual faithful free-product embedding, F a nontrivial free group of finite rank. Fix the inclusion on L and vary the representation of F in SL₂(C). For any g∈K not conjugate into L, its trace is nonconstant on these representations.

Proof: use cyclically reduced free-product normal form and expand the F-syllables into individual reduced free generator letters. There is at least one free letter; if there are L-syllables each is nonidentity. Any such L coefficient is nonscalar: a scalar would be central in the actual K, whereas the center of a nontrivial free product is trivial (when L is trivial there are no coefficients).

For each free generator x_j choose a generic ordered pair of distinct eigenlines and associated invertible basis matrix P_j. Assign

    x_j ↦ P_j diag(t,t⁻¹) P_j⁻¹.

For a signed letter x_j^ε the leading coefficient at t→∞ is the rank-one projection Q_{j,ε} onto the chosen expanding eigenline v_{j,ε}, along the opposite line. Write Q=vℓ with ℓ(v)=1 and ℓ annihilating the opposite eigenline. The t^m coefficient of the trace, where m is the total number of free letters, is a cyclic product of transition scalars

    ℓ_{j,ε}(a v_{k,δ}),

one for each consecutive pair, with a the intervening L coefficient or identity. Each is generically nonzero. If j≠k, the line pairs vary independently. If j=k and signs equal, choose the opposite line different from a times the expanding line. If j=k and signs opposite, there must be a nonidentity L coefficient between those letters, as otherwise cyclic reduction cancels the pair; since a is nonscalar there exists a line it does not preserve, making the transition nonzero. The single-letter case is immediate. The eigenline parameter variety is irreducible, so the simultaneous finite collection of nonvanishing conditions has a point. The resulting Laurent polynomial has nonzero leading term of positive degree, proving nonconstancy. ∎

This works even if the projection K→F kills g: mixed words can acquire nonconstant trace by virtue of their noncentral L coefficients. No assumptions about residual freeness, finite presentation, or representation theory of L are required.

**Graph-of-groups consequence.** Suppose a finite graph of groups has a free vertex group B=D*F, and all incident edge images in B lie in D (after the chosen graph embedding conventions). Replacing B with D gives a smaller graph group L, and the original Bass–Serre presentation splits as L*F, since the F generators do not occur in any edge relation or other vertex relation. The same applies to HNN edge relations, and to multiple such unused free factors. It allows nonabelian edges of arbitrary rank; the relevant condition is that they miss the free factor.

If cofinal actual K_i have such decompositions K_i=L_i*F_i and one fixed g∈H is not conjugate into L_i for every member of a cofinal subsequence, the lemma gives a degree-two family with nonconstant trace at g for each stage. This contradicts Springer by countable polynomial compactness: every finite list of multiplication equations and forbidden rational trace values is realizable in some such stage; encode inequalities by slack variable inverses, take a maximal ideal quotient of the countable polynomial ring over Q, and embed the resulting countable field into C. The resulting H-representation has irrational trace at g. This excludes some stages not covered by uniform virtual residual freeness.

**Limitation.** In the actual p-adic tree with dense H, the edge subgroup has index p+1 in its whole vertex group. A proper finite-index subgroup of a nonabelian free group cannot lie in a proper free factor: if A=D*F with F≠1, then D has infinite index in A (powers of a nontrivial free letter have distinct cosets). Hence this free-factor condition can hold only at approximating stages, not for full edge images. Adding new free generators outside a finite witness edge can create unused factors, but does not force a fixed pinned g to cross them. Relations involving a fixed g and its conjugates have to be retained; they cannot be discarded to create artificial transverse crossings.

## 2. Uniform failure of virtually solvable finite-stage detectors

This is an exact limitation of covering/induction constructions that use bounded-dimensional virtually solvable twists.

**Lemma.** If H has no finite quotients and is perfect, then for every d and finite set T⊂H there is a stage K_i such that every homomorphism π:K_i→GL_d(C) with virtually solvable image kills T pointwise. The same holds at all larger stages.

Use the uniform Malcev–Platonov/Jordan–Lie–Kolchin theorem: a virtually solvable subgroup of GL_d(C) has a normal simultaneously triangularizable subgroup of index ≤c(d). Its derived length is bounded by some l(d) (upper triangular matrices are abelian modulo upper unitriangular, whose nilpotency class is ≤d−1). See Breuillard–Green–Tao, *Linear approximate groups* (arXiv:1001.4570), Appendix B, https://arxiv.org/abs/1001.4570 and https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/LinearApproximateGroups.pdf; the appendix proves the stated uniform bound.

For each h∈T, perfectness gives a finite iterated commutator expression of depth l(d), with leaves in H: at each depth express every current leaf as a finite product of commutators (allow inverses). Collect all leaves into finite T'. For the fixed finite group S_{c(d)}, no-finite-quotient H implies there is a common stage at which every homomorphism to S_{c(d)} kills T'. Otherwise there are arbitrarily late maps nontrivial on one fixed leaf, and one fixed image by finite pigeonhole; a diagonal subsequence on a countable enumeration, taking values in the finite target, produces a nontrivial hom H→S_{c(d)}, contradiction. Include all iterated-commutator witnesses in the stage.

For π with virtually solvable image, the finite quotient by its triangularizable normal subgroup acts faithfully by permutations on its at most c(d) cosets. The leaves are therefore in that triangularizable subgroup. The depth-l(d) expressions evaluate to identity in it. Hence π(h)=I for all h∈T. ∎

This proves more than just the finite-image case. In particular infinitely large finite Hall covers do not resolve the problem by somehow yielding low-degree virtually solvable constituents: such constituents eventually kill the pinned core.

## 3. Application to twisting/bending nonabelian edges

Consider a true rational amalgam H=A*_E B along Zariski-dense E, approximated by finite actual amalgam stages A_i*_{E_i}B_i in which E_i is eventually Zariski dense. Let the base representation be

    ρ_i = S_n(inclusion) ⊗ π_i

with fixed n and fixed dimension t of π_i, and π_i finite-image. Bend by conjugating the B_i action with any invertible C_i centralizing ρ_i(E_i). This gluing indeed preserves the edge relations.

The kernel of π_i on E_i is finite index and Zariski dense. Consequently

    C_i ∈ I_{n+1} ⊗ GL_t(C),

by irreducibility and Schur's lemma, as it must commute with S_n(E_i∩ker π_i)⊗I. Fix any g with finitely many syllables from A and B. Once the actual witnesses contain those syllables, Lemma 2 makes each π_i(syllable)=I, uniformly over π_i. Thus C_i commutes with the untwisted matrix on every syllable. Bending does not change ρ_i(g) at all, not merely its trace. This remains true for any fixed finite set of syllables.

A similar statement holds when π_i is virtually solvable of bounded dimension: the Zariski closure of the joint action of E_i in SL₂×GL_t projects onto SL₂ and onto a virtually solvable algebraic group. Its connected component projects onto SL₂ and has solvable second projection. Algebraic Goursat (or the perfectness/simplicity of the SL₂ Lie algebra) implies the joint connected closure contains SL₂×1, so again the centralizer is contained in I⊗GL_t. The uniform killing lemma applies to the fixed syllables. For clarity, in the Lie algebra proof the kernel over the second projection is an ideal of sl₂ (it is normalized by the surjective first projection); if zero, the joint Lie algebra would inject into the solvable second algebra and hence could not surject onto sl₂. Thus it is all sl₂, giving the claimed connected subgroup.

This addresses the particular idea of creating a larger edge centralizer by tensoring a natural representation with finite permutation representations of bounded degree. Nonabelian edge density together with eventual killing of fixed syllables prevents these bends from producing the desired pinned trace variation. It does not address unbounded-degree twists or non-virtually-solvable exotic stage representations.

## 4. Gap

Actual finite denominator stages with nonabelian edge groups may have neither a pinned visible unused free factor nor uniformly bounded virtual retractions detecting it. Full finite-index edge structure prevents naive collapse to a free quotient. Large Hall covers alone do not give useful fixed-degree virtually solvable detectors. The positive free-factor trace criterion and the negative twist lemma refine the target; no argument establishes their necessary hypotheses for actual cofinal stages in the NIU case.
