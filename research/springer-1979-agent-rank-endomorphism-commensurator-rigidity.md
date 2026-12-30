# Endomorphism and abstract commensurator rigidity of a hypothetical centerless Springer image

Status: conditional structural restrictions, not a proof of the remaining unipotent assertion. Let H ≤ SL₂(Q) be centerless, Zariski dense, with the unique irreducible complex representation in every positive dimension and no finite quotient, as in the reduction of 19.79. Assume NIU (no nonidentity unipotent).

## 1. Every nonzero endomorphism is rational conjugation

For any abstract homomorphism f:H→SL₂(Q), its degree-two complex representation is either irreducible or reducible. Reducible means upper triangular; diagonal characters vanish by perfectness and the residual unipotent image is abelian, so f is trivial. Otherwise f is equivalent to inclusion by uniqueness. If f(h)=XhX⁻¹ with X complex invertible, choose four elements h_i spanning M₂(Q). Conjugation sends them into M₂(Q), so maps M₂(Q) into itself, hence onto by dimension. Skolem–Noether gives x∈GL₂(Q) with the same inner automorphism; equivalently solve the rational linear equations f(h_i)x=xh_i, whose complex solution space is a one-dimensional line with invertible nonzero solutions. Thus any nontrivial such f is injective and preserves all traces and all local translation lengths.

In particular End(H) consists of the trivial map plus conjugations by x∈PGL₂(Q) with xHx⁻¹⊂H, and Aut(H)=N_{PGL₂(Q)}(H). A fixed noncommuting pair a,b∈H is a finite determining set for every nontrivial endomorphism: its common centralizer in PGL₂(C) is trivial by Zariski density (the NIU eigenline argument ensures every nonabelian subgroup is dense). The same pair distinguishes trivial maps. Hence End(H) is countable and discrete in the pointwise-convergence topology, and no nontrivial locally inner outer automorphism exists. Proper self-embeddings, should they exist, are not ruled out by this; they must be rational conjugations. If a conjugator has finite projective order then its semigroup inclusion is equality, so no proper self-embedding arises from torsion in PGL₂(Q).

This is stronger than Hopficity (automatic from the nontrivial injectivity), but does not prove co-Hopfianity. Infinite-generation alone cannot prove uncountable automorphism groups: even PSL₂(Q) has countable abstract automorphism group (the usual projective-linear/field-automorphism formula), although this example is not NIU.

## 2. No nontrivial splitting over an abelian subgroup

Suppose H=A *_C B is a nontrivial amalgam with C abelian. If both A,B are nonabelian then both are Zariski dense. Conjugate the inclusion of A by a nonscalar matrix t centralizing C, keep B fixed. Such t exists in SL₂(C), since C is either trivial or simultaneous diagonalizable in the NIU setting. The amalgam relation is preserved. The resulting representation is irreducible because B stays dense; it is not equivalent to inclusion, since a global intertwiner centralizes B and hence scalar, whereas t does not centralize A. Contradiction.

If A is abelian and B nonabelian, C⊊A by nontriviality. Choose a nontrivial complex character of the nonzero abelian quotient A/C (characters into C× separate points of every abelian group, by divisibility/injectivity). Simultaneously diagonalize A, then multiply its diagonal character by this character of A/C and the other diagonal character by its reciprocal. This alters A but fixes C and B; the same irreducibility/non-equivalence argument applies. If both A and B are abelian and C nontrivial, CSA implies A and B belong to one torus, contrary to density. If C=1 and both are abelian, H=A*B has nontrivial abelianization. Thus all cases are excluded. HNN splittings, over any subgroup, are excluded by the exponent homomorphism to Z.

For any action of H on a simplicial tree without inversion, quotient graph must be a tree (perfectness). Every edge whose removal gives a nontrivial reduced amalgam therefore has nonabelian, Zariski-dense stabilizer. This does not establish property FA: every countable non-finitely-generated group acts on an ascending coset tree with no fixed vertex and no such reduced splitting. In the known p-adic tree actions compact-open edge stabilizers already have dense intersection with H, so the new statement is consistent with those actions.

## 3. The residual free group's abstract commensurator

Let A≤H be a nonabelian commensurated virtually free subgroup, as in the residual finite-support branch (A of infinite rank up to a finite index subgroup). Write i:H→Comm(A) for conjugation on finite-index overlaps. If i(h) is identity, h centralizes a finite-index subgroup of A. This subgroup remains Zariski dense, so h=1. Thus i is faithful.

For any α∈Comm(A), choose a representative α:A₀→A₁ between finite-index subgroups. For a∈A₀ the identity
  α i(a) α⁻¹ = i(α(a))
holds as virtual conjugations. It immediately implies that the centralizer of i(A) in Comm(A) is trivial: if α commutes with all i(a), faithfulness gives α(a)=a on its domain.

More generally suppose α i(H) α⁻¹⊂i(H). It induces an injective endomorphism f of H. Section 1 supplies x∈PGL₂(Q) conjugating H into itself. For a∈A₀ the displayed identity shows x a x⁻¹=f(a)=α(a). In particular x commensurates A and represents α itself. Conversely, any rational x commensurating A and conjugating H into H supplies such a commensuration. Consequently
  {α∈Comm(A): α i(H) α⁻¹⊂i(H)}
  = {virtual conjugations by x∈Comm_{PGL₂(Q)}(A): x H x⁻¹⊂H}.
For equality of conjugate H images this gives exact equality of normalizers. For commensurability of conjugate H images, no proper finite-index subgroup of H exists, so commensurability implies equality. Hence the abstract relative commensurator of i(H) in Comm(A) is exactly its countable rational normalizer within this ambient group.

When A is virtually free of infinite rank, choose a finite-index free subgroup F of countably infinite rank; Comm(A)≈Comm(F) by restriction. Aut(F) injects into Comm(F), since any automorphism trivial on finite-index F₀ fixes powers of every element and free groups have unique roots. Permutations of a free basis give continuum many elements. Therefore i(H) has uncountable index in its ambient abstract commensurator and continuum many distinct conjugate copies: its normalizer is countable, whereas Comm(A) has size exactly continuum (countably many underlying elements determines any partial map, though there can be continuum many finite-index domains). In the pointwise topology on Aut(F), the normalizer intersection is countable and meagre: Aut(F) is a Polish group with no isolated points because any finite set of words involves only finitely many basis letters. In particular a hypothetical H cannot be commensurated by all of Comm(A), nor by any open subgroup of Aut(F) in that embedding. Arbitrarily many virtual automorphisms exist, but all but countably many fail even to conjugate i(H) into itself. Mere abundance of virtual automorphisms thus gives no contradiction.

## 4. Literature boundary

Ershov, *On commensurators of free groups and free pro-p groups*, arXiv:2507.04120 (https://arxiv.org/abs/2507.04120), constructs simple groups using free commensurators and p-commensurators. This supports treating extension of a free commensuration to a normalizer of a specified subgroup as extra structure, not automatic. No cited theorem establishes that the particular rational image i(H) is commensurated by the abstract Comm(A), and section 3 in fact excludes this.

The preceding note on centerless CSA and free radicals already excludes cofinal residual-freeness and shows that non-finite-generation by itself supplies no splitting theorem sufficient to apply section 2. A productive missing implication would be either a reduced abelian-edge splitting of actual H or existence of some non-rational commensuration of A conjugating i(H) into itself. Neither follows from the current hypotheses by these arguments. No new unipotent or full solution is claimed.
