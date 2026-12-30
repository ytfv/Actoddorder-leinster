# The noncentral split-stabilizer matching branch

Let H≤SL₂(Q) be Zariski dense, unipotent-free and transitive on P¹(Q), with a noncentral rational line stabilizer. By research/springer-1979-projective-orbit-criterion.md the partner pairing τ:P¹(Q)→P¹(Q) is a fixed-point-free H-equivariant involution, taking each x to the other eigenspace of any noncentral split member of H_x.

The following constraints do not yet exclude this branch under the Springer hypotheses.

## Group structure of block stabilizers

Fix a partner block B={x,τx}. Its pointwise stabilizer H_x=H_{τx} is a subgroup of the split diagonal torus, embedded via an eigenvalue subgroup W≤Q×. Transitivity and equivariance supply j∈H swapping x,τx, necessarily tr j=0 and j²=−I; in particular −I∈H. Pass to P=H/{±I}. The block stabilizer D of B in P is the generalized dihedral group Wbar⋊C₂, with Wbar=W/{±1} torsion-free abelian and the involution acting by inversion. Its pointwise part equals the centralizer of any nonidentity element of Wbar, and D is its normalizer.

For distinct partner blocks B,B', their stabilizers in P intersect in at most a group of order two. Indeed any nontrivial common element permutes both pairs; its square fixes all four distinct points and is identity. A projective involution lifted from SL₂(Q) has trace zero and eigenvalues ±i, so has no rational fixed point. It must swap both pairs. Two distinct common involutions would multiply to an element fixing all four individually, hence identity, contradiction.

An infinite-order projective element fixes at most one partner block (its two rational eigenlines, if split), and has no finite block orbit of length greater than one. Indeed a finite block orbit would yield a power fixing both endpoints individually, and powers of an infinite-order Möbius transformation have the same eigenspaces as the transformation itself. Thus that block must be setwise fixed or pointwise fixed already; swapping would force projective order two.

In particular Wbar is malnormal up to its own dihedral normalizer: its distinct block conjugates intersect trivially. None of this gives a finite-index subgroup: the block set Ω is infinite and P acts transitively on it.

## Matching cannot be promoted to a continuous symmetry

For any endpoint x take h∈H_x with x real attracting and τx repelling (invert a noncentral split element if needed). If z is outside this pair, h^n z→x and h^n τz→x. By equivariance τ(h^n z)=h^n τz→x, whereas τ(x)≠x. Thus τ is discontinuous at every rational x with respect to the real circle topology. It cannot be circular-order-preserving, monotone or the restriction of a circle homeomorphism. The same argument works p-adically at a prime where the split element has nonunit eigenvalue.

If H has dense projection to the real or any p-adic factor (as under Springer), the graph of τ is dense in the ordered distinct-point space of the corresponding local projective line: it contains the orbit of a distinct pair, and local SL₂ acts transitively on ordered pairs. The graph closure contains the diagonal too. Density therefore does NOT force τ to extend continuously; it is fully consistent with the discontinuity established above.

## Fixed multiplier and rational section

Choose a fixed noncentral diagonal element with eigenvalues λ,λ⁻¹. For each rational x, transitivity and abelianity of its stabilizer give a unique conjugate with eigenvalue λ on x: A_x=h A h⁻¹ for any h mapping the base line to x. Its eigenspaces are x,τx and A_{τx}=A_x⁻¹. In coordinates with base pair ∞,0, writing finite other x and y=τx,

A_x=λ⁻¹ I+(λ−λ⁻¹)/(x−y) [[x,−xy],[1,−y]].

Thus the matching is an H-equivariant section of the rational rank-one-projector orbit, not a polynomial section. For example tr(A A_x)=2+(λ−λ⁻¹)² x/(x−τx). This trace family by itself gives no unipotent: equality to 2 would require the prohibited shared endpoint (or λ=±1). Mixed powers produce further rational cross-ratio constraints but there is no proof that a required cross-ratio is attained. Algebraic density cannot replace exact attainment.

## Why the orientation character does not transfer automatically

Orient each unordered partner pair arbitrarily. The flip of these orientations under permutations of Ω defines a 1-cocycle ε:P→(F₂)^Ω, with the permutation module structure, not a homomorphism P→F₂. Its restriction to a fixed block is the nontrivial sign map D→F₂. This is exactly a coinduced-type sign cocycle. Perfectness kills homomorphisms to F₂ but does not kill such cocycles.

For finite block sets one could sum the flips to obtain a transfer homomorphism. Here Ω is infinite and there is no finite-support property: an involution may swap infinitely many blocks. Nor is a normalized invariant probability mean on Ω available: D is amenable, so existence of an invariant mean on P/D would imply P amenable (coamenability of an amenable subgroup), whereas a Zariski-dense rational subgroup contains a nonabelian free subgroup. Thus the usual invariant averaging argument for the infinite sign cocycle is unavailable. This does not exclude some different algebraic construction of a finite quotient.

## Literature and gap

Classification of projectively transitive subgroups of PGL₂(K) over infinite fields is itself part of Kourovka problem 11.70 (Neumann–Praeger). Zyubin's 2007 abstract explicitly treats classification for locally finite fields, not Q (https://www.pdmi.ras.ru/EIMI/2007/DKF/abs2.pdf, printed pp. 180–182). Finite-field Singer/dihedral classification cannot simply be imported into the rational case. The explicit integral Neumann-type example in the preceding note has trivial projective point stabilizers and does not settle this split-stabilizer branch.

The stronger relative Γ-orbit criterion in the preceding note still applies: under Springer, every H-orbit must split into infinitely many Γ-orbits. No implication from projective transitivity, this block pairing, perfectness or no finite quotients to bounded relative orbit count or a large W has been obtained here.


## Finite-dimensional semisimple permutation-function modules remain compatible with Springer

Suppose additionally H satisfies the Springer irreducible-representation hypothesis, so its irreducibles are the symmetric powers V_n=Sym^n(C²). Let F=Fun(P¹(Q),C) be all complex functions, with the natural permutation representation (h·f)(x)=f(h⁻¹x). Transitivity identifies the rational points with H/H_x.

Evaluation at the base line gives an elementary Frobenius reciprocity isomorphism

Hom_H(V_n,F) ≅ (V_n^*)^{H_x}.

Explicitly a fixed functional ℓ determines the intertwiner v↦f_v with f_v(hx)=ℓ(h⁻¹v), well-defined because ℓ is H_x-fixed. Conversely evaluation of an intertwiner at x gives such a functional.

Because H_x contains a noncentral rational split element of infinite order, its Zariski closure is the split torus T. Hence the fixed-space dimension is one when n is even (its zero-weight line) and zero when n is odd. Thus the finite-dimensional simple submodules of F, and their multiplicities, are exactly those expected for polynomial functions on the algebraic homogeneous space SL₂/T. This is compatible with the Springer hypothesis, not a source of an extra simple representation.

The partner involution τ induces an H-commuting involution of F, by f↦f∘τ. On the unique copy of V_n for n even, its scalar is (−1)^{n/2}: the element j swapping the base split eigenspaces acts on the zero-weight monomial X^{n/2}Y^{n/2} by this scalar, since its two off-diagonal entries have product −1. In particular the matching does not force an additional simple constituent merely by splitting the permutation representation into its ± eigenspaces.

This calculation concerns the semisimple finite-dimensional submodules only; no complete reducibility of arbitrary H-modules is assumed. It pinpoints why the obvious finite-dimensional functions of the rational projector section do not contradict uniqueness.
