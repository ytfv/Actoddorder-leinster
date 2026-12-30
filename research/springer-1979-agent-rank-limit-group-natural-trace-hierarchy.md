# Natural trace deformation in abelian hierarchies; commensurated dense edges and virtually special stages

## 1. Matrix lemma stronger than ordinary bending

Let H≤SL2(C) be torsion-free and NIU with faithful inclusion, and let c≠1 be semisimple. Then c has distinct eigenvalues (otherwise it is central or a nontrivial ±unipotent; a minus-unipotent squares to a forbidden unipotent). Choose its eigenbasis.

If two elements share an invariant line, their commutator is upper triangular with diagonal entries 1, hence equals identity by NIU. Thus any element a of H taking one c-eigenline to either c-eigenline makes aca^-1 commute with c, which forces a to permute the two eigenlines. Such a is diagonal or anti-diagonal. An anti-diagonal determinant-one matrix squares to −I and is torsion, impossible. Therefore:

**Every element outside C_H(c) has all four matrix entries nonzero in a c-eigenbasis.** In particular every diagonal entry of every H-element is nonzero. This also proves nontrivial maximal abelian subgroups are malnormal (CSA), since a normalizer of a nontrivial common torus must centralize it.

## 2. Precise local flexibility property

Use the following property P for a faithful torsionfree NIU representation:
* for every nontrivial group element g, its trace is nonconstant in every sufficiently small neighborhood of the natural representation;
* for every nontrivial maximal abelian subgroup M of finite rank, the eigenvalue-character restriction map, with the eigenline ordering chosen continuously at the natural point, is locally onto a neighborhood in Hom(M,C^×).

For cyclic M, the first statement implies the second: extract a complex analytic curve on a representation-variety component through the natural point along which trace varies; its nonconstant holomorphic trace map is open. The two eigenvalues have distinct values and can be ordered analytically near the point, so their trace determines each eigenvalue locally.

The property holds for free groups since their representation variety SL2(C)^r is irreducible and each nontrivial word trace is a nonconstant regular function (compare trivial representation and a Schottky embedding). It holds for closed orientable surface groups of genus≥2 even for *dense* faithful NIU natural representations: their SL2(C) representation variety is irreducible (Goldman; Rapinchuk–Benyash-Krivetz–Chernousov, https://faculty.as.virginia.edu/sites/uva-as-faculty/files/Repr_varieties_0.pdf). The group is residually free, so for each nontrivial word there is a representation with real hyperbolic image (factor through a free group and its Schottky representation); compare the trivial representation. A nonconstant regular function on an irreducible complex variety cannot be locally constant on any analytic neighborhood. Maximal abelian subgroups in a closed hyperbolic surface group are cyclic. Property P also holds for finite-rank free abelian groups with faithful NIU semisimple representation by independently varying their eigenvalue characters.

## 3. Property P persists under finite centralizer extensions

Consider

    G = A *_C (C × Z^r),

where C is a nontrivial maximal abelian subgroup of A of finite rank, r≥1, and there is a faithful torsionfree NIU representation of G. Assume P for its restricted A representation.

Every sufficiently small deformation of A extends: the image of C remains commuting and has a noncentral semisimple element, so it has a common moving ordered eigenbasis. Give the added abelian generators their original eigenvalues in that basis.

For a cyclically reduced mixed word g=a1 b1 ... ak bk, a_i∈A\C, b_i∈(C×Z^r)\C, choose an integer vector w whose dot product with every nonzero new-coordinate vector of b_i is nonzero. Vary the j-th added generator's eigenvalue by a factor s^(w_j). In the fixed c-eigenbasis, each b_i becomes a diagonal matrix with entries proportional to s^(n_i) and s^(-n_i), n_i!=0. In the product trace, the unique selection maximizing its exponent chooses the first or second diagonal state of each b_i according to the sign of n_i. The coefficient of s^(sum |n_i|) is the product of the corresponding entries of the a_i and nonzero diagonal constants. It is nonzero by Section 1. Thus trace(g) is nonconstant. A word conjugate into A uses its deformation extension; a word in the new abelian factor but not in C varies directly by a nontrivial new-coordinate exponent.

For openness of maximal abelian characters, any such subgroup elliptic in the amalgam tree is conjugate into a vertex group. In A it is a maximal abelian subgroup different from C, and its openness extends as just described; the new maximal abelian factor B=C×Z^r has open character variation by the openness of C in A plus free choices of the new eigenvalues. A maximal abelian subgroup containing a tree-hyperbolic element is cyclic: the action is 2-acylindrical because at any A-vertex different incident edge stabilizers have trivial intersection by malnormality of C. The centralizer acts on the axis by translations with trivial kernel, hence is cyclic. Its trace variation already gives local character openness.

Therefore P holds for the whole extension. Inductively this covers all **ICE groups** (finite iterated extensions of centralizers starting from a free group), for every faithful torsionfree NIU representation, not just a chosen generic component. It also covers the analogous construction starting from a closed orientable surface or abelian group. This is a fixed-word result for the natural component, not just existence of another representation.

Caution: every limit group embeds as a finitely generated subgroup of an ICE group (Kharlampovich–Miasnikov), but an arbitrary natural representation of that subgroup need not extend to a faithful NIU representation of the ambient ICE group. The theorem is not automatically inherited by arbitrary subgroups.

## 4. Maximal-abelian amalgams, free products, and HNN bending

Suppose G=A*_C B with C nontrivial maximal abelian of finite rank on both sides, with faithful torsionfree NIU representation, and P for both restricted vertex maps.

An arbitrary small deformation of A gives a nearby ordered eigenvalue character of C. P for B supplies a nearby B representation with that same tuple of eigenvalues. Conjugate it by a matrix close to identity so the common ordered eigenbases agree. Hence every small A deformation extends to G. The same for B. A mixed cyclically reduced word varies by conjugating A by diag(s,s^-1) in the C-eigenbasis; the highest trace coefficient is the product of upper entries of its A-syllables and lower entries of its B-syllables, nonzero by Section 1. Maximal abelian subgroups are vertex-elliptic or cyclic hyperbolic (the tree is 1-acylindrical). Thus P is preserved. The analogous argument for free products uses independent vertex deformations, generic conjugation for mixed words, and cyclic hyperbolic centralizers. This gives P on all finite trees of such gluings, including principal cyclic doubles with maximal cyclic edges and locally flexible vertices.

For an HNN extension

    G=<A,t | t C_- t^-1=C_+>,

assume C_- and C_+ maximal abelian in A. For any cyclically reduced Britton word containing stable letters, bend t→t diag(s,s^-1) in the ordered eigenbasis of a nontrivial c in C_-. Expand positive letters as t diag and negative letters as diag^-1 t^-1. The top Laurent exponent comes from choosing diagonal state 1 at all positive letters and state 2 at all negative ones. Between equal signs, the needed diagonal matrix entry of a t or t^-1 a is nonzero by Section 1. Between opposite signs, the required offdiagonal entry of a or t^-1 a t is nonzero: Britton reduction excludes membership in the corresponding edge subgroup, and maximal centralizers in A then exclude commuting with c. The unique highest coefficient is nonzero.

This proves fixed-word variation for tree-hyperbolic words in these HNN splittings. It **does not** automatically extend a deformation of vertex A: a vertex variation must preserve the matching of the two edge eigenvalue tuples in the same vertex. Individual local openness of each edge restriction is not joint openness or compatibility. This is a real remaining obstacle for arbitrary generalized doubles/limit group hierarchies with HNNs and universally elliptic core words.

## 5. Graphs with locally independent edge characters

A useful sufficient general graph criterion is the following. Assume a finite connected graph of groups with nontrivial finitely generated abelian edges admits a faithful torsionfree NIU representation. Assume:
* every edge group is maximal abelian in the whole represented group (so its centralizer equals the edge);
* no loop has both ends in the same vertex, and at each vertex the ordered joint eigenvalue-character map for all incident edges is locally onto the product of their character neighborhoods;
* every vertex has fixed-word trace variation.

Then every small deformation of any one vertex extends to the whole graph. Prescribe its changed incident edge characters, and choose old characters on all other edges. At every other vertex pick a nearby representation with all these incident values by joint local openness. Choose a spanning tree and successively conjugate vertex representations near identity to match edge matrices on its edges. Adjust the non-tree stable letters near their old values to match their two edge eigenbases. This is an honest nearby representation.

A cyclically reduced word hyperbolic in the graph tree remains hyperbolic in some one-edge collapsed splitting (choose an edge occurring in its cyclic path). The corresponding edge is globally maximal abelian, so amalgam or HNN bending above applies. Vertex-elliptic words vary by the extension argument. Thus fixed-word variation holds.

For surface vertices with noncentral semisimple boundary images, all boundary-trace coordinates are jointly submersive at an irreducible natural representation. Indeed for V=sl2 with the adjoint local system,

    H¹(surface;V) → H¹(boundary;V) → H²(surface,boundary;V)
    H²(surface,boundary;V) ≅ H⁰(surface;V)^* =0.

Each boundary H¹ has dimension one and trace derivative nonzero, so the first map gives independent all-boundary trace parameters, equivalent locally to ordered eigenvalues. Abelian vertex incident edge characters are independently open if their exponent vectors are linearly independent (torus monomial submersion). In surface graphs with a cyclic hub identifying several boundary components, treat the hub as carrying a shared eigenvalue variable; if no surface vertex has multiple boundaries identified to the same hub, arbitrary deformations of one surface vertex propagate by prescribing these hub values and matching all other surface boundaries. Global maximal-abelian and collapsed-edge assumptions still need checking. If a surface has several boundary curves identified to the same hub/self-loop, arbitrary vertex deformation may fail compatibility; it is not covered merely by separate boundary submersions.

## 6. Every nonabelian limit group has some natural nonconstant trace

Sela, *Diophantine geometry over groups I*, Publ. Math. IHES 93 (2001), Definition 3.1 and Theorem 3.2, https://www.numdam.org/item/PMIHES_2001__93__31_0.pdf , proves that every freely indecomposable nonabelian limit group admits a principal cyclic splitting, in particular an essential cyclic splitting with noncyclic vertex sides in the amalgam case.

For a faithful torsionfree NIU representation:
* a nontrivial free product bends;
* in an essential cyclic amalgam, if both sides are nonabelian, choose a syllable outside the cyclic edge's centralizer on each side and bend their product; if one side is abelian of rank≥2, vary its eigenvalue character in a nontrivial direction fixing the edge;
* in an HNN splitting, bend the stable letter itself; trace is nonconstant because its diagonal entries in the source-edge basis are nonzero.

Thus the natural character of a nonabelian limit group is never isolated in this setting. This is **some-word flexibility**, not prescribed-word flexibility when that word is universally elliptic in a relative rigid JSJ vertex. The latter gap is addressed by Sections 3–5 for their particular hierarchies; the general limit group case is not established.

For the original global Springer uniqueness condition the unrestricted component version is easier: for any residually free stage and prescribed nontrivial g choose a homomorphism to a free group retaining g, then vary its degree-two character (free representation variety is irreducible and the word trace nonconstant). This does not require the natural component and already rules out cofinal residually-free stages by polynomial compactness, since only finitely many global degree-two semisimple characters are possible.

## 7. Zariski-dense commensurated edges cannot be virtual retracts at infinite index

Let H≤SL2(Q) be any group and C≤H a commensurated, Zariski-dense subgroup. Suppose C is a virtual retract: there is a finite-index H0≤H containing C and a homomorphism r:H0→C with r|C=id. For k∈ker r and c∈C∩k C k^-1 write c=k d k^-1 with d∈C. Applying r gives c=d; hence k commutes with this finite-index subgroup of C, which is still Zariski-dense. Therefore ker r lies in {±I}. In the torsionfree case it is trivial, and generally |ker r|≤2 implies H0/C has at most 2 cosets. Thus C has finite index in H.

This directly excludes a nontrivial finite-index amalgam/HNN over a finitely generated ZD commensurated edge in groups where such edge subgroups are virtual retracts. In particular all finitely generated subgroups of limit groups are virtual retracts by H. Wilton, *Hall's theorem for limit groups*, https://arxiv.org/abs/math/0605546 . For a hyperbolic virtually compact special group it applies whenever the edge is quasiconvex (the standard quasiconvex virtual retract theorem). In an actual p-tree dense action, vertex stabilizers are commensurated and infinite index; if such a stabilizer is finitely generated and virtual retract, that situation is impossible.

Also a torsionfree nonabelian CSA group which is residually free is fully residually free: given finitely many nontrivial g_i, inductively form a nontrivial iterated commutator w=[w_previous,k g_i k^-1] by choosing k; otherwise the whole normal closure of g_i would lie in the abelian centralizer of w_previous, impossible because a nontrivial abelian normal subgroup of a nonabelian CSA group cannot exist. Any free quotient retaining w retains all g_i. Thus a finitely generated torsionfree residually free NIU rational group is a limit group and Wilton applies.

This does not prove a general flexible ZD-edge amalgam theorem. Indeed bending over a dense edge is trivial because its centralizer is finite, and finite-index restriction images of two character varieties may have small intersection; local matching openness is an extra requirement, not a consequence of virtual specialness.

## 8. Uniform finite-cover criterion for virtually special stages beyond residual freeness

Suppose cofinal finitely generated stages K_i of a hypothetical no-finite-quotient H have finite-index subgroups L_i with [K_i:L_i]≤M admitting embeddings in right-angled Artin groups, possibly with varying defining graphs. Fix an infinite-order g in the initial core. Put w=g^(M!), which belongs to every L_i and is nontrivial. Impose the weak but genuine additional condition that the RAAG word representing w has length at most L in standard RAAG generators, uniformly over these embeddings.

A word of length≤L involves at most L generators. Retract each RAAG to the subgroup on those vertices (induced subgraph RAAG), preserving this nontrivial word. There are finitely many graph types on ≤L vertices and finitely many words of length≤L. By residual finiteness of RAAGs, there exists a uniform bound C(L) on the order of a finite quotient detecting any of these nontrivial words. Restrict such a quotient to L_i. Its kernel has index ≤C in L_i, hence ≤MC in K_i. The coset permutation representation of K_i in a fixed symmetric group S_(MC) detects w (pad unused points). By countable diagonal subsequence/compactness of maps into this single finite group, the compatible values on any increasing exhaustion of H give a homomorphism H→S_(MC) retaining w. This contradicts no finite quotients.

Thus fixed bounded RAAG word complexity of just one core word, together with uniformly bounded virtual-special index, suffices; one does not need the stages themselves to be virtually residually free. Neither uniform hypothesis follows from arbitrary virtual specialness. Bounded RAAG rank alone is also insufficient: words x^(i!) in the rank-one RAAG evade every bounded-order finite quotient.

Similarly, if a fixed ambient virtually special group and fixed virtual cyclic retraction can be used for embeddings of all the stages preserving the chosen word, the same bounded-index detection works. But the common ambient and uniform control are substantive assumptions, not known for the hypothetical rational NIU stages.

## 9. Exact countermodel to a purely abstract virtually-special rigidity theorem

Take a closed orientable hyperbolic 3-manifold fibering over the circle with closed orientable surface fiber (a pseudo-Anosov mapping torus). Its torsionfree uniform lattice in PSL2(C) lifts faithfully to SL2(C) because orientable 3-manifolds admit spin structures. All elements are NIU (uniform lattice has no parabolic elements). The natural character is locally rigid by Weil–Mostow rigidity, and the group is virtually compact special by Agol's virtual special theorem. Its HNN edge is the entire fiber surface group, which is finitely generated, normal, infinite index, and Zariski-dense (nontrivial nonabelian normal subgroup of a Zariski-dense lattice). Thus neither virtual specialness nor coherence nor a graph-of-groups description with finitely generated Zariski-dense edges suffices abstractly for natural trace variation. It also illustrates why such an edge is not automatically a virtual retract. This example lies in SL2(C), not SL2(Q); precisely the real split rational hypothesis must enter any stronger positive theorem. No split rational countermodel is produced.
