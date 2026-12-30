# Projective orbital kernels and primitive-vector valuation cocycles

This follows the actual-image permutation-rank criterion c533fc0. Assume H <= SL2(Q) is the hypothetical image with the Springer uniqueness hypothesis, no finite quotients, dense at each place, and (for the obstruction) NIU.

## Finite-valued invariant kernels do not compress orbitals

General lemma: let H have no nontrivial finite quotient and act transitively on an arbitrary set O. Suppose K:O x O -> C is diagonal-H-invariant, has finite value set, and finite row rank. Then K is constant.

Proof. Let V be the finite-dimensional span of the row functions K(x,-). Coordinate evaluations separate elements of V, so finitely many such evaluations give an injective linear map V -> C^d. Since K has finite value set, only finitely many distinct row functions occur. Diagonal invariance gives H an action permuting this finite row set, so absence of finite quotients makes it trivial. Transitivity then makes all rows equal. Diagonal invariance and transitivity in the second variable make that common row constant. QED.

In particular every nontrivial orbital indicator on a transitive rational-line orbit has infinite row rank. So does any nonconstant finite-valued combination of orbital indicators, including any finite discretization of an H-invariant projective cross-ratio label. The indicator-kernel method cannot directly produce a new finite-dimensional representation by taking its row span.

For comparison, non-finite-valued finite rank invariant kernels can occur without giving a new irreducible. If H_x contains a noncentral split element and NIU holds, its unique second rational fixed line y gives an H-equivariant assignment x' -> y' on O=H.x. Set A_{x'} = 2P_{x'}-I, where P_{x'} is projection onto x' along y'. Then A_{h x'} = h A_{x'} h^{-1}. The invariant kernel K(x',x'')=tr(A_{x'} A_{x''}) has rank at most 3, given by the existing adjoint representation Sym². Indeed the row span is exactly 3-dimensional by irreducibility of the adjoint action of Zariski-dense H, nondegeneracy of trace on traceless matrices and A_x ≠ 0.

More generally the finite-dimensional irreducible quotients of C[O] are controlled by Frobenius reciprocity: Hom_H(C[O],V) is V^{H_x}. For noncentral H_x as above its Zariski closure is the split torus (noncentral rational split eigenvalues have infinite order), and Sym^j invariants have dimension 1 for even j and 0 for odd j. These are exactly the multiplicities allowed by the algebraic torus stabilizer, notwithstanding infinitely many set-theoretic orbitals. If H_x is projectively trivial, its fixed spaces depend only on whether -I belongs to H_x. This comparison imposes no finite-orbit bound. Arbitrary indecomposable extensions are not being classified here.

## Primitive vector cocycles vanishing on the integral core

For each rational line x choose a primitive integer vector v_x spanning it. Define α(h,x) in Q^× by h v_x=α(h,x) v_{h x}. Choice of signs is irrelevant for valuations. Then α(gh,x)=α(g,hx) α(h,x). For any prime q, c_q(h,x)=v_q(α(h,x)) is an additive cocycle on H with values in functions of rational lines (right-action convention in the above formula). Reducing α modulo rational squares also gives a multiplicative squareclass cocycle if signs of the chosen primitive vectors are fixed; changing those signs changes the cocycle by a coboundary.

For λ in Λ=H ∩ SL2(Z), c_q(λ,x)=0 because λ preserves primitive integer vectors. For fixed h, c_q(h,·) vanishes outside the finite denominator supports of h and h^{-1}, and is bounded:
 if D_h h and D_{h^{-1}} h^{-1} are integral, then -v_q(D_h) <= c_q(h,x) <= v_q(D_{h^{-1}}),
by applying h and h^{-1} to primitive q-adic vectors.
It is locally constant on P¹(Q_q), since it equals the minimum of the valuations of the two coordinates of h applied to any q-primitive representative of x; the minimum is unaffected by q-adic unit scaling. Consequently (c_q)_q takes values in the direct sum of smooth permutation modules of functions on local projective lines. The stabilizer restriction is eigenvalue valuation.

The cocycle can be viewed as an affine action, but its natural coefficient module is infinite-dimensional. Full Springer uniqueness does not itself provide a finite-dimensional quotient of that module detecting these cocycle values. Such a quotient or finite-dimensional cross-ratio deformation would need an additional proof.

## Literature audit

Peterson–Thom, Character rigidity for special linear groups (primary manuscript https://math.vanderbilt.edu/peters10/petersonthom2013.pdf, Proposition 2.2, Theorems 2.4 and 2.6) concerns extremal positive-definite tracial characters, not merely finite-dimensional complex irreducibles. Its principal rank-two arguments assume opposite unipotent subgroups generate finite-index subgroups and use their root/torus semidirect product; they cannot be invoked to produce the first unipotent in NIU H.

Fournier-Facio–Kropholler–Lyman–Zaremsky, Finiteness properties of stabilisers of oligomorphic actions, https://arxiv.org/abs/2506.02319, asks about groups already possessing oligomorphic actions. That entails finiteness of every n-tuple orbit count and is not equivalent to finite permutation rank. Even SL2(Q) on the rational projective line has infinitely many ordered quadruple orbits by the rational cross-ratio. No converse from the Springer hypothesis to finite rank was found.

These observations do not prove that Λ has finitely many rational-line orbits and do not solve Springer 19.79.
