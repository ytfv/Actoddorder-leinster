# Relative accessibility and the fixed core in actual finite-support stages

Status: new actual restrictions on possible geometric decompositions, and one useful uniform metric property of a chosen core. No cofinal bounded-cost free-factor vertex or bounded-index retraction produced.

Assume the hypothetical centerless full-Springer NIU H≤SL₂(Q). It is CSA: maximal abelian subgroups are malnormal, and all nonabelian subgroups are Zariski dense. Assume the exterior-cube branch when referring to A=H_S p-discrete, L=H∩U, H=<L,a> with a p-hyperbolic.

## 1. A fixed finitely generated core is eventually elliptic in every maximal-abelian/trivial-edge splitting

Let K≤H be any fixed finitely generated subgroup. Choose a finite generating set k_i and fixed list consisting of the k_i and their pairwise products. By the elementary Serre lemma for tree actions, if K has no fixed vertex in a simplicial tree without inversions, some element on this list is hyperbolic: either one generator is hyperbolic, or all are elliptic and a pair with disjoint fixed subtrees has hyperbolic product. If every pair fixes intersecting subtrees, the finite family has common intersection by the Helly property for subtrees.

Full Springer uniqueness and finite-stage character pinning imply that there is a finitely generated stage J₀ containing K such that all degree-two representations of every subgroup J with J₀≤J≤H have trace at each word of this list in its finite allowed set {natural trace,2}. This follows from countable polynomial compactness applied separately to the finite list; restriction propagates the conclusion to larger stages.

Claim: in every simplicial J-tree whose edge stabilizers are trivial or globally maximal abelian subgroups of J, K is elliptic. If not, choose a hyperbolic fixed-list word w. Retain one edge orbit crossed by its axis and collapse all other edge orbits. The resulting one-edge splitting still has w hyperbolic (its translation crosses positive many retained edges). We show that bending in this one-edge splitting produces a nonconstant trace for w, contradiction.

If the edge group C is nontrivial maximal abelian, diagonalize it over C. For any g∈J\C all four matrix entries in this eigenbasis are nonzero: a zero entry would map one C-eigenline to one C-eigenline. The conjugate torus then shares an eigenline with the old torus; NIU gives commutation, and CSA gives g in the normalizer, which equals C. Thus arbitrary syllables outside C have all entries nonzero.

- In an amalgam J=A*_C B, a hyperbolic w can be conjugated into a cyclically reduced alternating word with syllables outside C. Bend the B factor by D(z)=diag(z,z⁻¹). Its trace Laurent polynomial has a nonzero extreme coefficient: take successive rank-one diagonal projections from all D(z) and D(z)⁻¹ factors, and the coefficient is the product of the required off-diagonal entries of the alternating syllables. These entries are all nonzero. Therefore trace varies.
- In an HNN extension with relation t C₁ t⁻¹=C₂, bend the stable letter t to tD(z) with D commuting with C₁. A cyclically reduced hyperbolic word contains stable letters with signs ±. Choose at every D^{±} the positive extreme projection (onto coordinate 1 for +, coordinate 2 for −). For consecutive opposite signs the transition matrix is a vertex syllable in A (or its conjugate by t), outside the relevant edge centralizer by Britton reduction; required off-diagonal entry is nonzero. For consecutive equal signs the transition matrix is of the form a_i t or t⁻¹a_i, not in C₁ by stable-letter exponent, so its required diagonal entry is nonzero as well. The extreme coefficient is their nonzero product.
- If C=1, perform the same arguments in a generic eigenbasis for the bending one-parameter torus. Only finitely many transitions occur, all nonscalar by reduced-word conditions and centerlessness; every required entry can be made nonzero simultaneously by avoiding finitely many proper algebraic subsets of GL₂(C).

All bends preserve the splitting relations and define representations of J continuously/algebraically in z, starting at natural. Nonconstant trace contradicts the finite allowed trace set. This proves the claim.

Consequences: a fixed free nonabelian K is eventually contained in a conjugate of a vertex group in every free splitting and every splitting over globally maximal abelian subgroups. In particular a free-factor decomposition of the entire J that splits K internally cannot persist cofinally. This is a genuine actual restriction, but ellipticity is much weaker than being a free factor of the vertex group, precisely the missing ingredient of the low-cost criterion in 56c9f8475aafe2326d9e8cdb90e100fbc055a1c8. Edges that are proper subgroups of a larger abelian group (root extensions, etc.) are not covered: syllables outside the edge may centralize it, causing bending Laurent coefficients to vanish. The result extends to any graph-of-groups tree all of whose retained edge groups satisfy the stated maximality/triviality.

## 2. Accessibility and separability literature: what is available and what is not uniform

Guirardel–Levitt, *JSJ decompositions of groups*, https://arxiv.org/abs/1602.05139, gives abelian JSJ existence in suitable finitely generated torsion-free CSA groups, using acylindricity and relative trees of cylinders. The bound for acylindrical accessibility depends on rank of the ambient finitely generated group (Weidmann, *The Nielsen method for groups acting on trees*, DOI 10.1112/plms/85.1.93), which need not be bounded across stages. These theorems provide no guarantee that a fixed subgroup elliptic in the JSJ is a free factor of its vertex group, nor uniformly bounded incident edge cost of that vertex. Section 1 supplies an actual reason the core may remain trapped in a rigid vertex.

Recent primary result *Separability of unipotent-free abelian subgroups in linear groups*, https://arxiv.org/abs/2504.19995, proves separability of every such abelian subgroup in a finitely generated linear group. This is relevant to NIU stages and possible abelian-edge hierarchies. It is pointwise separability, not a uniform bound on the index of separating covers as the ambient stage grows; it also does not imply separability or virtual retraction of arbitrary nonabelian free Zariski-dense cores.

## 3. Commensurated residual subgroup gives finite but stage-dependent test cores

In the exterior branch let A=H_S p-discrete and commensurated in H. Suppose J is a finitely generated stage containing a nonabelian subgroup of A. Then A_J=J∩A is nonabelian and commensurated in J. For each generator s∈J choose two noncommuting elements x_s,y_s of A_J∩sA_Js⁻¹ (finite index in nonabelian A_J, hence Zariski dense). Let K(J) be the subgroup of A_J generated by these elements and their s⁻¹ conjugates, for all generators. It is finitely generated and K(J)∩sK(J)s⁻¹ contains the chosen noncommuting pair.

In any abelian-edge J-tree, if K(J) is elliptic then it fixes a unique vertex (fixing an edge would put nonabelian K(J) in an abelian stabilizer). The nonabelian overlap forces the vertex and its s-translate to coincide for every generator s. Thus J fixes a vertex. In particular every nontrivial abelian-edge splitting of J has this finite test core nonelliptic.

This is complementary to section 1: every stage admits a finite test core making abelian splittings impossible when elliptic, but the test core depends on J's generating set and overlaps. To combine with eventual ellipticity one would need a single fixed fg K whose nonabelian overlaps suffice for all stages. Commensuration of the whole infinite-rank residual A does not imply that for any fixed finite core. This is a precise uniformity gap, not an existence claim.

## 4. A genuine uniformly undistorted fixed free core in the exterior branch

Choose a p-Schottky free rank-two subgroup K≤A: A is p-discrete and nonelementary, so hyperbolic elements with independent axes, then sufficiently large powers, give a free group acting freely and cocompactly on its minimal subtree. Thus the K orbit map to T_p is a quasi-isometric embedding for its fixed free basis and any base vertex.

Exhaust H by stages J_i generated by the fixed K basis, fixed a, and larger finite subsets of L. Since L⊂U compact pro-p, choose a vertex v fixed by U. All newly added generators have displacement zero at v; the fixed generators a and those of K have fixed finite displacements. Let D be their maximum. For every i and every h∈J_i,
  d_T(v,hv) ≤ D·|h|_{J_i}.
For k∈K, its quasi-isometrically embedded orbit gives |k|_K ≤ c·d_T(v,kv)+c' with constants independent of i. Hence
  |k|_{J_i} ≤ |k|_K ≤ cD·|k|_{J_i}+c'.
So K is uniformly undistorted in these actual stages, even though their p-projections are dense.

If such stages were word-hyperbolic, K would be quasiconvex (fg undistorted subgroups of hyperbolic groups). If additionally virtually special, a quasiconvex subgroup is a virtual retract by Haglund–Wise. But retraction indices necessarily cannot stay bounded in a cofinal family: if a subgroup of index ≤M containing fixed K retracts to K, compose with one fixed finite quotient of K detecting a chosen g≠1 and induce the finite coset action to J_i. This detects g in symmetric group of uniformly bounded degree, yielding by finite-pattern compactness a forbidden finite quotient of H. Uniform undistortion by itself does not bound hyperbolicity constants, special-cover degrees, or the size of K's convex core in a chosen alternate cubulation. Uniform control of those quantities would be a meaningful additional target.

## 5. No congruence cover can separate the core eventually

Fix any finitely generated Zariski-dense K≤H. Strong approximation gives a finite exceptional prime set E such that its closure in the product of SL₂(Z_r) outside E is the full product (include denominator primes in E). In particular for any integer n supported outside E, K surjects onto SL₂(Z/nZ). This is simultaneous strong approximation, not merely surjectivity at separate primes.

For a cofinal family of finitely generated J containing K, the finite set of denominator primes S(J) eventually contains E. Indeed H is unbounded at every prime; for each r∈E some rational element is nonintegral there and eventually belongs to the stage. Every available ordinary congruence quotient of such J, at modulus n supported outside S(J), is therefore surjected onto by K. Consequently any congruence subgroup of J containing K equals J (its image in the relevant reduction quotient contains the full image), and any attempt to virtually retract or separate K by a congruence cover eventually fails altogether. This remains true for simultaneous prime-power moduli. Noncongruence covers are essential, not just covers of growing degree.

For arbitrary finite covers of bounded degree, no fixed element g can be detected cofinally: the finite permutation targets are fixed bounded groups, and a diagonal finite-pattern compactness argument gives an actual finite quotient of H. Thus a core-retraction cover, even noncongruence, must have index diverging if it exists in all large stages.

## Conclusion

The actual exterior branch supplies uniform undistortion of a fixed free p-Schottky core and stage-dependent finite overlap test cores. Full uniqueness forces any fixed fg core eventually elliptic in all trivial/maximal-abelian splittings; accessibility alone gives no free-factor placement or bounded incident cost. Ordinary congruence covers cannot even separate that fixed dense core cofinally, while bounded-degree arbitrary retraction covers are ruled out by no finite quotient. The missing geometric step would be an explicit alternate decomposition with uniformly controlled relative core despite these restrictions (or prove these restrictions contradictory). No such step or unipotent has been obtained.
