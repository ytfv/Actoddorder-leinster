# Cyclic-induced modules and the bounded-degree gap

Let H be the rational two-dimensional image under the Springer hypothesis, and let h have infinite order. Its eigenvalues are λ, λ⁻¹. For any μ∈C* outside λ^Z, the nonzero cyclic module
[
 M_μ=C[H]\otimes_{C[\langle h\rangle]} C_μ
       \cong C[H]/C[H](h-μ)
]
has no nonzero finite-dimensional quotient. Nonzeroness follows from the coset basis of the group ring over the cyclic subgroup. A nonzero finite-dimensional quotient would contain the nonzero image of its cyclic generator as a μ-eigenvector of h. But every finite-dimensional representation has a composition series with factors Sym^n(V), whose h-eigenvalues are powers of λ; a block upper triangular matrix has the union of the eigenvalues of its diagonal blocks. Complete reducibility is unnecessary.

## What separation can and cannot mean

Even if C_H(h)=<h>, this subgroup is algebraically separable in H: its Zariski closure in SL2 is the one-dimensional torus C_SL2(h), and its intersection with H is precisely <h>. Algebraic subgroup separation does not imply extension of an arbitrary character of the subgroup to a finite-dimensional representation. The cyclic character μ∉λ^Z illustrates the precise stronger property needed.

The group algebra C[H] is itself residually finite-dimensional: matrix coefficients of symmetric powers span the regular functions on SL2, hence interpolate any finite set of pairwise distinct matrices in H. This does not imply residual finite-dimensionality of an induced quotient module.

For discrete groups, cyclic subgroup separability by finite quotients could give characters μ of finite order as eigenvalues in regular representations of finite quotients. This fails directly since H has no finite quotients. Applied to finitely generated stages, the quotient and representation dimension can grow with the stage, and the bounded-dimension compactness principle does not then apply.

## Exact sufficient condition on finite stages

Suppose some fixed infinite-order h survives under a homomorphism from every sufficiently large finitely generated stage of H to a free group. Choose transcendental μ. For a nontrivial word w in a free group, Borel dominance of the word map on SL2 implies the trace set of w contains the complement of a finite algebraic subset of C. Thus tr(w)=μ+μ⁻¹ can be imposed in a two-dimensional representation. Each stage then has an SL2 representation satisfying tr(h)=μ+μ⁻¹. Algebraic compactness over the countable field Q(μ) produces a representation of H satisfying this identity over C, in contradiction to Springer.

In particular a locally fully residually free H is impossible. More generally it suffices that a single h survives all sufficiently large stages in groups whose SL2 trace of h has nonconstant image. This is only a sufficient condition; commutative transitivity and malnormal cyclic centralizers do not guarantee it. The finite trace gadget over a transcendental field already shows how cyclic-edge graph-of-groups equations can pin a specified nontrivial h in irreducible degree two.

## Local Bass–Serre gluing obstruction

For each p, density of H in SL2(Qp) gives a fundamental edge for its action on the Bruhat–Tits tree; H is the amalgam of adjacent vertex groups A and B over the edge group E. Their reduction maps at p are onto SL2(Fp). Joint edge reduction is onto the fiber product of opposite Borel groups over their common diagonal quotient (up to the harmless convention of inverse on the diagonal), by density in the Iwahori subgroup. The two unipotent radicals occur independently. Consequently if complex representations of A and B factor through their mod-p reductions and agree on E, each kills the corresponding whole unipotent radical: use an element of E whose other reduction is identity. The normal closure of the upper or lower root group is SL2(Fp) (elementary generation), so both representations are trivial. There is therefore no nontrivial complex representation of H obtained by this simplest congruence gluing.

Noncongruence vertex representations or compatible infinite-image representations could offer a different gluing route. Neither their existence nor the required compatibility has been deduced from unipotent-freeness.

No conclusion about existence of an actual Springer counterexample follows.
