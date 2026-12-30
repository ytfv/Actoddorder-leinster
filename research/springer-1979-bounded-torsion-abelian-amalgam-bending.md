# Relative abelian-vertex bending with arbitrary index and bounded torsion quotient

30 December 2026. Extends translation 2f6b725a (bounded entire index) to arbitrary infinite index when only the torsion part of the edge quotient is bounded, and supplies an exact direct degree-two test at large torsion indices. This is conditional on existence of such an actual splitting in finite stages.

Let H be the rational hypothetical Springer image, with no nonidentity unipotents (NIU). Fix M≥1 and finite S⊂H. There is a finitely generated J≥<S> such that every larger fg Γ≤H has <S> fixing a vertex in EVERY proper amalgam
  Γ=A *_C B,
where A is abelian, C is noncentral, and |tors(A/C)|≤M. No bound on [A:C] is required. Proper means both vertex inclusions are strict; if C equals a vertex, the splitting already has a global fixed point.

First, since Γ is finitely generated rational, it is contained in SL₂(Z[1/R]) for some finite prime set R (depending on Γ). Every abelian A containing a noncentral c centralizes c; in a common eigenbasis its matrices are diag(λ,λ⁻¹) for λ in the rational or quadratic eigenvalue field E of c. The eigenvalue map is an injective group homomorphism A→E×. Both λ and λ⁻¹ are integral at all primes of E outside R, being roots of monic characteristic polynomials with integral coefficients there. Thus A embeds in a finitely generated S-unit group (Dirichlet's unit theorem plus fractional ideals), hence is finitely generated abelian. C is also finitely generated and A/C finitely generated abelian. Define T⊂A by T/C=tors(A/C); then A/T is free abelian, T/C finite of size m≤M.

We use the following elementary NIU fact for ANY amalgam Γ=D*_{E0}F with D abelian and E0 noncentral. In a common eigenbasis of E0, all entries of every f∈F\E0 are nonzero. Indeed sharing one eigenline with a noncentral c∈E0 would imply commuting, since the commutator triangularizes with diagonal entries 1 and NIU kills it. If f sends one eigenline of c to either eigenline, f c f⁻¹ commutes with c by this observation, so f normalizes the pair. But then it conjugates ANY x∈D\E0 to x or x⁻¹, contrary to reduced normal form f x f⁻¹ x^(±1). Every zero matrix entry would send one coordinate eigenline to an eigenline, proving the fact. All matrices in D are diagonal in this complex basis.

## 1. The torsion-free quotient case, in degree two

Write B'=T*_C B. The canonical decomposition
  Γ=A*_T B'
follows from the universal property and amalgam normal form (it is a coarsening of the original tree). If A=T this coarsening is degenerate, so all elements are elliptic there. Otherwise let h be hyperbolic in this coarse splitting. Up to conjugation h has reduced cyclic word a_1 b_1 ... a_l b_l, a_i∈A\T, b_i∈B'\T. Their A/T labels are nonzero in a free abelian group, so choose ONE integer additive character u:A/T→Z nonzero at every a_i label (avoid finitely many proper integral hyperplanes). For z∈C× twist the representation of A by
  ρ_z(a)=diag(z^{u(aT)},z^{-u(aT)})ρ(a)
and leave B' unchanged. This is a homomorphism on A, since all matrices diagonal; it agrees on T and therefore defines an actual determinant-one rep of Γ.

In the trace expansion of ρ_z(h), choose cyclic index signs ε_i∈{±1}. Exponent of z is Σ ε_i u(a_iT). Its unique maximum is Σ|u(a_iT)|>0, attained at signs of the weights. The coefficient is a product of nonzero diagonal A entries and nonzero b_i entries by the NIU fact. Thus trace ρ_z(h) is nonconstant.

Hence finite-stage trace pinning in degree2 on any fixed h forbids hyperbolicity of h in the coarsened tree. In particular if C is pure in A (torsion-free quotient A/C), this forbids hyperbolicity in the ORIGINAL tree, even for arbitrarily large or infinite index. The entire claim here uses degree2 rather than induced representations.

## 2. Recovering the original splitting when the torsion part is bounded

Choose a splitting A/C≅(T/C)⊕Z^r and a quotient π:Γ→T/C that projects A onto torsion factor, kills B. Set L=ker π, finite index m≤M. The quotient of original amalgam tree by L is again a finite star: central A-type vertex with stabilizer A'=ker π|A, m B-type vertices with groups B_i=a_i B a_i⁻¹ for representatives a_i∈T, all attached over edge group C (these representatives centralize C). By Bass–Serre,
  L=A' *_C B_1 *_C ... *_C B_m.
This follows by normality, exact double coset description of vertex/edge orbits, and the tree quotient being the star. The subgroup B'∩L is the iterated amalgam B_1 *_C ... *_C B_m, since T∩L=C.

Suppose h is elliptic in coarse tree but hyperbolic in original tree, and π(h)=1. Then it is conjugate into B', not into A (otherwise original-elliptic); conjugation preserves L by normality. Its conjugate in B'∩L is hyperbolic in the original tree and hence has a genuinely cyclic mixed reduced word in star factors B_i over C (adjacent labels distinct cyclically, all syllables outside C). In particular m≥2. All such B_i\C matrices have four nonzero entries, since conjugated by diagonal a_i.

Bend every B_i by diagonal D(z^{k_i}) with distinct integers k_i, leave A' unchanged. Each agrees on C, so this defines σ_z:L→SL₂(C). For a cyclic mixed word the trace expansion exponent is Σ_j ε_j(k_{i_j}−k_{i_{j−1}}). All differences nonzero, maximum unique and positive, top coefficient product of nonzero entries. Hence trace σ_z(h') is nonconstant on conjugate h'. Induce σ_z to Γ, of dimension 2m≤2M. Since L normal, restriction to L contains σ_z as one block; for h'∈L, the induced eigenvalue multiset includes σ_z(h') eigenvalues. Then any finite set of allowed characteristic polynomials for induced h' forces a finite set of possible traces σ_z(h'), contradiction. The induced rep need not be irreducible; determinant-one holds here if needed: coset permutation of even-sized 2 blocks has determinant +1, each within-block determinant one. Equivalently the general GL_d pin suffices. The induced h and h' characteristic polynomials coincide by conjugacy.

## 3. Uniform late-stage conclusion

Use finite-stage algebraic pinning of characteristic polynomials in dimensions 2 through max(2,2M) on the finite set R0=S∪{st:s,t∈S}; also all finite-group quotient pins of order≤M (there are finitely many such group isomorphism types). Choose a common fg J containing S forcing these on every subsequent fg Γ. Here full-representation uniqueness pins traces on each fixed element to finitely many symmetric-power constituent multisets, even for nonsemisimple representations. Finite-group maps kill each fixed element by compactness and no finite quotient of H.

Now for each h∈R0, the direct twist cannot allow coarse hyperbolicity; π(h)=1 by bounded finite-group pins; the induced bending cannot permit original hyperbolicity. Thus all elements of R0 are original-elliptic. On a simplicial tree without inversion, two elliptic isometries with disjoint fixed subtrees have hyperbolic product; the pairwise products in R0 imply pairwise intersection of fixed subtrees of S. The finite Helly property gives a common fixed vertex. For nonabelian <S> this vertex is unique because every edge stabilizer abelian. This proves the stated arbitrary-index bounded-torsion obstruction.

## 4. Direct finite cyclic twist when the torsion order is very large

There is another degree-two criterion, not requiring bounded torsion. Consider actual Γ=A*_C B and any cyclically reduced mixed h=a_1b_1...a_lb_l. Suppose there is a hom η:A/C→Z/m with every a_i mapped nonzero, and choose nonzero integer representatives t_i of η(a_i C); set L0=Σ_i|t_i|. For each m-th root z of unity twist A by diag(z^{η(aC)},z^{-η(aC)}), leave B unchanged. Well-defined because η kills C. Trace on h is f(z), a Laurent polynomial with exponents between −L0 and L0; coefficient at +L0 unique nonzero as in §1. In degree2 full pin allows at most two values, 2 and natural t=tr(h) (perfectness, irreducible uniqueness). If all m-th roots satisfy f(z)∈{2,t}, the polynomial z^{2L0}(f(z)−2)(f(z)−t) vanishes at all m roots. It is a nonzero polynomial of degree at most 4L0. Thus **m>4L0** makes the pin impossible, giving a nonstandard degree2 trace at a specific finite character twist, regardless any finite quotient of that size itself being allowed.

This gives a direct root-of-unity detection mechanism when cyclic quotient order is sufficiently large relative to the summed absolute syllable labels, not merely their count. Neither this relative exponent-sum control nor bounded torsion of A/C in arbitrary actual stages has been forced by the Springer assumptions. No proof that late stages admit these abelian splittings, and no full U witness or legitimate counterexample.
