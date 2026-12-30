# Exceptional word-map values and discrete rational free/Fuchsian stages

## 1. Removing the generic-good-target hypothesis at a discrete free natural child

Let F_r→SL₂(R) be faithful, discrete, torsion-free and without nonidentity unipotents (NIU). If r≥2 this is a convex cocompact free Fuchsian group: its quotient surface is finitely generated, has no cusps, and cannot be a closed surface since its fundamental group is free. Every nontrivial word has hyperbolic image. For r=1 the same hyperbolicity is immediate and the argument below reduces to a power map.

**Lemma.** For every nontrivial W∈F_r the word map f_W:SL₂(C)^r→SL₂(C) is a submersion at the above natural tuple.

**Proof.** Danciger–Guéritaud–Kassel's strip-deformation theorem for convex cocompact hyperbolic surfaces of infinite area gives an infinitesimal holonomy deformation uniformly lengthening all closed geodesics; see Theorem 1.5 / the admissible strip cone in [Margulis spacetimes via the arc complex, arXiv:1407.5422](https://arxiv.org/abs/1407.5422), and the filling-arc construction therein. Lift its infinitesimal deformation to SL₂(R) (the double cover is a local diffeomorphism). In particular the derivative of the translation length of W is nonzero. For a hyperbolic image A, tr(A)=±2cosh(ℓ(A)/2), with ℓ>0, so the derivative of tr(W) is nonzero. The differential of f_W already contains the two-dimensional tangent space of the conjugacy class of A, from simultaneous conjugation of the generators. These conjugacy directions lie in the kernel of the nonzero trace differential. The length deformation supplies a direction outside that plane, hence the word-map derivative has rank three. ∎

Now let D be an irreducible representation component of a preceding stage L with Zariski-dense SU(2) points and a natural rational representation ρ₀∈D. Form a relative adjunction
    P=<L,x₁,...,x_r | W(x₁,...,x_r)=w>,   w∈L.
Assume the natural images of the new generators freely and discretely generate a NIU subgroup of SL₂(R). Assume W belongs to one of the previously proved generic-good word classes: nonzero rational abelianization, or a dihedral monomial multisection with nonzero translation exponent. Then **the natural value of tr(w) need not avoid the finite exceptional trace set** to obtain compact density on a natural extended component.

Indeed tr(w) is hyperbolic at the natural point by the lemma's hypotheses. Since compact points of D are dense, this trace function cannot be constant on D (a constant would lie in [-2,2]). Consequently the pullback to D of the conjugation-invariant generic-good word-map target open is dense. The lemma gives smoothness of f_W at the natural child tuple, even if its target is an exceptional trace value due to unrelated singular points elsewhere in the fiber. Pulling back that smooth neighborhood along evaluation of w gives an open morphism locally over D; any component through the natural point in this pullback dominates D (restrict to its nonempty open part disjoint from other components and use openness). Thus it meets the dense good-target open. On that open every geometric fiber component has dense compact points by the word-map multisection results in the previous note. Smoothness/open projection and compact-base density imply compact density on the natural extended component.

This removes the exceptional-natural-value condition for all such discrete free child word blocks, not just isolated powers or commutators. In the denominator-support descent for K≤SL₂(Z[1/p]), finitely generated torsion-free vertex groups at p are conjugate into SL₂(Z), hence discrete over R; free-basis blocks of such a faithful NIU vertex representation satisfy the lemma. Consequently a finite rooted tree truncation with cyclic edge embeddings given by arbitrary nonzero-abelianization/multisection words in disjoint free-basis blocks of the child is excluded by hyperbolic trace pinning even when natural target traces are exceptional. The same holds for multiple nonabelian edge basis words if they occupy disjoint blocks, so they can be adjoined independently.

This proof does not establish that the word-map fiber itself is good at every hyperbolic rational trace. It bypasses the exceptional value by natural-branch dominance and variation of the target on the parent component. For a non-discrete child (possible with more denominator primes), the lengthening deformation is not available.

## 2. No compact-avoiding natural components for cocompact rational genus-zero Fuchsian groups

We give a further class exclusion relevant to the search for an explicit rational NIU finite stage with no SU(2) points.

Let K≤SL₂(Q) be non-elementary, finitely generated and real discrete, with a cocompact projective Fuchsian image of genus zero. A finite-order rational determinant-one 2×2 matrix has eigenvalues of order 1,2,3,4 or 6 (the cyclotomic minimal polynomial has degree ≤2). Thus noncentral projective elliptics have orders 2 or 3, and each of their noncentral lifts has unitary conjugacy angle θ∈{π/3,π/2,2π/3}. A hyperbolic genus-zero orbifold with these cone orders must have n≥4 cone points; a triangle with orders at most 3 has reciprocal sum ≥1.

Choose the standard cone generators c₁,...,c_n. Their product in SL₂ is a prescribed central sign z∈{I,−I}. If K contains −I, one can use the central-extension presentation with a central generator z₀=−I, z₀²=1, each c_i having the prescribed central power, and the product relation. On natural components z₀ is fixed by its finite-order trace; on the conjugacy class of each natural noncentral c_i its finite-order relations hold identically. Hence the natural trace stratum reduces to the polygon representation scheme
    tr(c_i)=2cos θ_i,      c₁ c₂ ... c_n = z.
If K does not contain −I the analogous presentation has no extra central generator and product sign I.

**Proposition.** Every geometric component of this scheme through the natural Fuchsian tuple has dense SU(2)-valued points.

### Polygon coordinates and irreducible open

Put D_i=c₁...c_i, i=1,...,n−1. Prescribe diagonal traces t_i=tr(D_i) for 2≤i≤n−2, which are independent variables; t₁=tr(c₁) and t_{n−1}=tr(z c_n⁻¹) are constants. Work on the open where every D_i for i≤n−2 has distinct eigenvalues and every pair (D_i,c_{i+1}) used in the construction is irreducible. This contains the natural Fuchsian tuple: for 2≤i≤n−2 the partial product represents the essential separating curve enclosing i cone points and is hyperbolic, and the pairs of an enclosing curve/elliptic and the next cone generator do not commute. In a cocompact Fuchsian group noncommuting pairs cannot share a complex line (a non-elementary triangular image would have nontrivial unipotent commutators, impossible here; alternatively the corresponding elementary subgroup would be cyclic). The initial pair of distinct cone generators is also irreducible.

For each step, diagonalize the preceding D_i with ordered eigenvalues λ,λ⁻¹, λ≠±1. Writing the next B=c_{i+1}=[[x,a],[b,y]], the equations
    x+y = tr(c_{i+1}),    λx+λ⁻¹y=t_{i+1},    xy−ab=1
determine x,y uniquely and ab=xy−1. Pair irreducibility is precisely ab≠0 because D_i has distinct eigenvalues. Thus the required fiber of B is a torus coset a∈C*, b=(xy−1)/a, smooth irreducible. This description is étale-local in diagonalizer/eigenvalue choices; globally it is a smooth family with geometrically irreducible fibers. The inequalities specifying nonzero ab are symmetric in eigenvalue ordering and cut a Zariski open in the t-parameter space.

Start with the conjugacy class of c₁ (smooth irreducible) and the affine space of t₂,...,t_{n−2}, restricted to the open just described. Attach c₂,...,c_{n−1} by these smooth irreducible-fiber steps. Finally c_n is forced to D_{n−1}⁻¹ z and has the required trace by the fixed value t_{n−1}. Thus the polygon open is irreducible. In particular each full component through the natural tuple meets the same irreducible open densely.

### Compact points in that open

For an SU(2) matrix of angle α∈(0,π) and a second of angle β∈(0,π), attainable product angles γ are precisely
    |α−β| ≤ γ ≤ min(α+β, 2π−α−β).
This follows by representing the matrices as unit quaternions with scalar parts cos α and cos β: product scalar part is cos α cos β−sin α sin β times the dot product of their axes, whose range is [-1,1]. Strict inequalities correspond to nonparallel axes and irreducible matrix pairs.

Choose the intermediate angles of D₂,...,D_{n−2} all equal to π/2. Because θ₁,θ₂ lie in [π/3,2π/3], their product-angle allowable interval has lower endpoint ≤π/3 and upper endpoint ≥2π/3, so π/2 lies strictly in it. At intermediate steps the allowable interval for parent angle π/2 and child angle in [π/3,2π/3] contains [π/6,5π/6], with π/2 strictly inside. For the last step D_{n−1}, the required angle is θ_n or π−θ_n depending on z, which belongs to [π/3,2π/3] and is also strictly inside the previous allowable range. Therefore the construction admits compact representations with all pairs irreducible, and an ordinary open real neighborhood of these diagonal trace assignments remains feasible.

That neighborhood of the free real t-coordinates is Zariski dense in the complex parameter open. The compact part of the conjugacy class of c₁ is Zariski dense in the complex conjugacy class (SU(2) is Zariski dense in SL₂, and its conjugation orbit is the compact part). At every torus step over a feasible compact parent, diagonalize unitarily: the compact solutions for offdiagonal entries satisfy b=−bar a and ab fixed negative real, i.e. a circle in the C* fiber. This circle is Zariski dense in the torus coset. Iterating the fiberwise smooth-open density argument gives density of compact tuples over the chosen real-open diagonal parameter set in the entire irreducible polygon open. This proves the proposition. ∎

## 3. Consequence for real-discrete rational finite stages

For a non-elementary finitely generated real-discrete K≤SL₂(Q), the remaining projective Fuchsian signatures do not give compact-avoiding components either:

* If the quotient is noncompact, its finitely generated orbifold group is a free product of finite cyclic factors and a free group. Lift to SL₂ with the possible central sign generator. On a natural trace stratum the relations for finite-order factors amount to choosing their conjugacy classes (with prescribed central powers), while free generators vary in SL₂. These classes have dense compact points independently, so their product does as well.
* If cocompact genus≥1, the standard lifted orbifold presentation is a product of handle commutators and finite-order cone generators equal to a central sign. All cone conjugacy classes and all but one handle pair form a product with compact density. Solve the last commutator relation using the relative commutator theorem. At the natural Fuchsian tuple the selected handle commutator is noncentral and has distinct eigenvalues: it represents a boundary of the corresponding one-handle subsurface, hyperbolic except in the once-cone torus case where it is a noncentral elliptic. The target-open hypothesis therefore holds.
* If cocompact genus zero, §2 applies because rational torsion angles are bounded as above.

Thus all non-elementary finitely generated real-discrete rational stages in the NIU setting have compact points in every natural component; a sought compact-avoiding faithful rational NIU finite-stage example would need real nondiscreteness (and cannot be virtually free with the usual natural free/finite-factor component structure). This does not rule out such stages in general.

## 4. Why replacing the relation by powers is not itself an exceptional-locus solution

Even when replacing W=w by W^m=w^m preserves the intended natural branch locally, it does not improve word-map criticality there. If A=W(ρ)=w(ρ) is semisimple of infinite order, A^m has distinct eigenvalues. The local power map q_m at A has invertible differential (indeed q_m over the distinct-eigenvalue locus is finite étale). Hence d(f_{W^m})=d q_m∘d f_W has exactly the same rank at that point. Moreover near the natural tuple the relation of equal powers implies the original equality, by local invertibility of q_m on a neighborhood of A. Thus the natural local germ is unchanged. A formal change of powers cannot cure actual criticality even though it changes the numerical trace value. The strip argument above avoids exceptional values by genuine branch variation, not by this reparametrization.

## Status

The original Springer gap remains open for real-nondiscrete NIU stages with arbitrary nonabelian edge compatibility. No faithful rational NIU finite stage with a compact-avoiding natural component has been found here. The new results remove the exceptional-value condition in a concrete class of discrete free child blocks and exclude all real-discrete rational Fuchsian stages from such counterexamples.
