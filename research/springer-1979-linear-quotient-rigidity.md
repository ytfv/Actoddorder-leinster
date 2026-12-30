# Characteristic-zero linear quotient rigidity (19.79 partial result)

30 Dec 2026. Let H⊆SL₂(Q) denote the Zariski-dense rational image obtained in the existing quotient reduction. H has one complex irreducible of each positive dimension, namely Sym^j of its natural representation. It is perfect. The following extends the rigidity consequence over arbitrary characteristic-zero coefficient fields, without assuming a nonidentity unipotent.

## 1. All absolutely irreducible representations over arbitrary fields are standard

Let k be any characteristic-zero field and V an absolutely irreducible finite-dimensional k-representation of H, of dimension n. H is countable (it lies in SL₂(Q)), hence the subfield k₀ generated over Q by all matrix entries of the representation is countable. Take an embedding k₀→C. Absolute irreducibility can be checked by the span of the image matrices: over an algebraically closed field Burnside says this span is M_n; a full-rank finite family of n² matrices witnesses the same rank over k₀ and across the embedding. Thus the induced complex representation is irreducible. By uniqueness it is equivalent to Sym^(n−1) of the rational natural representation.

The intertwiner equations with this symmetric power are linear equations over k₀ in n² variables, even though indexed by H. Their coefficient rows span a finite-dimensional space; a finite subset defines all equations. Over C they have a nonzero solution and hence have a nonzero solution over k₀. Any such nonzero intertwiner is invertible by absolute irreducibility of both modules (the symmetric power is irreducible after any characteristic-zero extension because the complex one is). This proves the claimed equivalence over k, without needing k itself to embed in C.

In fact every irreducible finite-dimensional k-module is absolutely irreducible. Extend scalars to an algebraic closure and choose an irreducible submodule W. By the previous argument W is isomorphic to a symmetric-power representation defined over Q. The nonzero embedding of this symmetric power into V⊗k̄ solves a finite homogeneous linear system over k, so there is also a nonzero map over k. Its image is all V by irreducibility. Its kernel is zero by irreducibility of the symmetric power over k. Thus V is already that symmetric power.

## 2. Kernels of arbitrary characteristic-zero representations

Let σ:H→GL_n(k) be nontrivial. Its composition factors are standard symmetric powers by §1. Not all are trivial: if all trivial, the image is conjugate into upper unitriangular matrices over k, hence solvable. A perfect solvable group is trivial.

Choose a nontrivial composition factor Sym^j, j≥1. Its kernel in SL₂(k) is central (the differential representation of the simple Lie algebra sl₂ is injective and the algebraic kernel is finite normal, hence central); on H the kernel is precisely {1} if j is odd, or H∩{±I} if j even. Consequently ker σ⊆H∩{±I}. Conversely if all composition factors have even j, then −I, when present, has only eigenvalue 1 under σ, and since its order is two in characteristic zero it is diagonalizable. Hence it acts trivially. If an odd j occurs, it acts nontrivially. Therefore every nontrivial representation has kernel either trivial or the full center H∩{±I}, exactly determined by the parity of the factors.

In particular **every noncentral proper quotient of H has no nontrivial characteristic-zero finite-dimensional linear representation**, not only no finite quotient. Any putative counterexample H has no other nontrivial characteristic-zero linear quotient than H or H/Z(H).

## 3. Reductive representations and endomorphisms

Any completely reducible representation σ over characteristic zero is a sum of symmetric powers, so extends (after a suitable basis change) uniquely to an algebraic representation of SL₂(k) by Zariski density. This also applies whenever the Zariski closure of its image is reductive, by complete reducibility in characteristic zero.

Any nontrivial homomorphism H→SL₂(k) is irreducible, since a reducible two-dimensional image is solvable and H perfect; hence conjugate over k to the natural representation by §1. In particular every nontrivial endomorphism H→H is restriction of conjugation by a rational invertible matrix, and is injective. Every isomorphism between H and another rational subgroup of SL₂(Q) is likewise rational conjugation. Since H is nonabelian Zariski dense the conjugating matrix is unique modulo scalar. The automorphism group of H is the rational projective normalizer N_{PGL₂(Q)}(H).

## Limits

This is a structural reduction, not an existence theorem for UnitPair. In particular the uniqueness of the semisimple category does not by itself identify the discrete abstract subgroup with SL₂(Q). The semisimple Tannakian completion is the algebraic SL₂ (over the coefficient field), and this completion remembers Zariski density but not equality of rational points. Nonsemisimple extensions can exist and have not been ruled out. No argument here forces a nonidentity unipotent.
