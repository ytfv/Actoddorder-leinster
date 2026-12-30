# Condensed derived coinduction detects the infinite-rank slice

30 December 2026. A genuine new finiteness criterion using condensed/solid cohomology, but not a proof of the required finiteness.

## Precise literature applicability

* Emma Brink, [Condensed Group Cohomology](https://arxiv.org/html/2512.03648v1), Theorem B / Theorem 3.5.9: for a Hausdorff group of the indicated local compactness/homotopy types (including any locally profinite group), solid group cohomology with continuous solid coefficients is identified with continuous group cohomology. Theorem A addresses discrete trivial coefficients and classifying spaces. These are comparisons for the SAME topological group, not the assertion that a countable dense subgroup has the same cohomology as its completion.
* Rodrigues Jacinto–Rodríguez Camargo, [Solid locally analytic representations](https://arxiv.org/html/2305.03162), §1.2.3 and §6: locally analytic, Lie algebra, smooth and solid comparisons for p-adic Lie groups using derived analytic vectors and adjunctions. The full complementary restricted product is not one finite-dimensional p-adic Lie group. The theorem may be applied to an individual local factor, not to the abstract rational group equipped with the discrete topology as if it were that factor. Their construction admits arbitrary solid representations; no implication of admissibility is asserted.
* [On homological properties of the Schlichting completion](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/on-homological-properties-of-the-schlichting-completion/1C594A66E5669354303D3CAC97ED84AB), Theorems 1.1, 1.2, 1.3: finiteness transfers require finiteness of the compact-open preimage, and the cited comparison with ordinary real cohomology assumes that the commensurated subgroup is locally finite. An infinitely generated virtually free compact-open preimage is non-locally-finite. No reverse finiteness implication needed here is part of these statements.

## Dense morphism is not a condensed quotient

Let D=H with discrete topology and P=the complementary finite-adelic restricted product G^S, with H→P dense. Underlining denotes the associated condensed group. The map underline(D)→underline(P) is not an epimorphism unless it is surjective on ordinary points: evaluation at the one-point extremally disconnected profinite set sends epimorphisms to surjections. P is uncountable and H countable. Thus dense completion does not permit descent from H as if it were a surjective condensed cover. The same problem appears already for the compact opens.

## Exact derived defect in the single-place discrete residual branch

Assume the actual hypotheses from the previous reductions: H has full complementary density, and the compact-open preimage is infinite, discrete at some inside place, virtually free of infinite rank. Choose a compact open product U≤P, equal to the standard integral subgroup outside finitely many primes, and shrink at one odd exterior prime by a torsionfree principal congruence kernel. Then L=H∩U is finite index in the original preimage, torsionfree and free of infinite rank. (A torsion element projecting into that principal congruence subgroup would be identity, and the rational projection is injective.) It is dense in U.

Fix a prime ell and F=Q_ell. Let C(P,F) be ALL continuous functions with left translation H-action and commuting right translation P-action; no compact support or boundedness condition is imposed. Define

    W = H¹(H,C(P,F)).

Since P=H U and two translates hU coincide exactly when the cosets hL coincide, disjoint open cosets identify

    C(P,F) ≅ Coind_L^H C(U,F)

as abstract H-modules, by restriction to the cosets. Shapiro gives

    W ≅ H¹(L,C(U,F)).

The identification is right-U equivariant, with U acting by right translation on functions.

We claim the constant-function inclusion F→C(U,F) induces an injection

    Hom(L,F) ↪ W^U.                                 (1)

A constant cocycle associated to a homomorphism phi:L→(F,+) is right-U invariant. If it were a coboundary, some f∈C(U,F) would satisfy

    f(lambda⁻¹u)−f(u)=phi(lambda)  for every lambda∈L, u∈U.

Taking u=1 shows that phi extends continuously to U via f(g⁻¹)−f(1). The homomorphism identity extends by density and continuity on U×U. Every continuous homomorphism U→(Q_ell,+) is zero: each local compact open factor at q≠ell contains an open pro-q subgroup, whose continuous image in the additive Q_ell is both compact pro-q and pro-ell, hence zero. The remaining finite quotient has zero image. At q=ell a continuous homomorphism of p-adic Lie groups is locally analytic; its derivative is zero because the Lie algebra sl₂ is perfect, so the image is finite and again zero. Finite-support products of factors are dense in U. This proves the claim.

Since L is free of countably infinite rank, Hom(L,F) is an unrestricted product of countably many copies of F, in particular infinite dimensional. Hence the smooth part of W is **not admissible**: its U-fixed vector space is already infinite dimensional. A proof of the finite-dimensionality of W^U under the full Springer hypothesis would directly exclude this residual branch.

## Why this is the degree-one derived solid coinduction defect

The previous computation is ordinary group cohomology and is unconditional. Here is its connection to actual condensed/solid derived coinduction, without assuming a comparison across completions.

Write A_X for the free solid Q_ell-module on the condensed underlying space X, with its action where applicable. Since H is discrete, the free solid group algebra for H is a direct sum of copies of Q_ell. For any solid module A with H-action and whose underlying solid module is projective, the ordinary bar construction on the H-action gives a projective resolution: each term is direct sum over H^n of modules induced from A, and the augmented bar complex is split exact after forgetting H. Induction from the trivial group preserves projectivity by the exact forgetful functor.

The underlying space P is a disjoint union of profinite compact open cosets. Free solid modules on profinite sets are projective (equivalently use the vanishing of positive solid cohomology of profinite spaces, as in Brink §2.8–2.9); after scalar extension to Q_ell the same follows by the exact forgetful functor on scalar modules. Thus A_P has the needed projectivity, and the bar complex computes

    Ext^1_{Solid(Q_ell[H])}(A_P,Q_ell)
        = H¹(H, Hom_solid(A_P,Q_ell))
        = H¹(H,C(P,Q_ell)) = W.

Here global solid Hom from A_P to Q_ell consists literally of continuous maps P→Q_ell by the free/solidification adjunction. The commuting right P-action arises from right translations on A_P. Evaluation at the point of the derived right adjoint to restriction along underline(H)→underline(P) gives the displayed Ext via adjunction against the free solid P-module on one generator. That evaluation is exact. This identifies the degree-one defect on underlying points; the argument does NOT say arbitrary abstract H maps extend, assert that the dense map is an epimorphism, or identify its cohomology with that of P.

Even without the solid interpretation, (1) supplies a rigorous obstruction to admissibility of the derived completion/coinduction construction.

## Fundamental limitation: finite-dimensional smooth subquotients cannot help

Let S be the smooth part of W as a right P-representation. Since H is dense, every H-invariant linear subspace of a smooth P-representation is automatically P-invariant: for v smooth, the open stabilizer of v gives an open coset on which each g∈P has a matching h∈H, so gv=hv. The same statement applies to subquotients.

Any finite-dimensional smooth representation of P has open normal kernel (intersect the open stabilizers of a basis). Its restriction to each local SL₂(Q_q) factor has open normal kernel, hence is trivial by simplicity modulo the center: the kernel contains a noncentral element, and normal generation gives the whole factor since SL₂(Q_q) is perfect. Finite-support products of these factors are dense, and an open subgroup is closed. The whole P-action is therefore trivial. In particular all finite-dimensional irreducible subquotients of S restricted to H are trivial. This is independent of the Springer hypothesis.

Infinite multiplicity of smooth fixed vectors is not itself a finite-dimensional exotic representation; a simple spherical Hecke module may correspond to an infinite-dimensional smooth representation. Springer uniqueness only controls finite-dimensional irreducible complex representations of H, not multiplicities in arbitrary smooth P-representations, let alone admissibility of derived solid objects.

Consequently the exact remaining question for this approach is to obtain finite-dimensional U-invariants from additional arithmetic or geometric constraints on the derived coinduction object, or to exploit its nonsmooth part in a genuinely different way. The cited condensed comparison theorems do not do that. No proof of the cusp lemma or of an exotic finite-dimensional representation is given here.


## The corresponding finite-dimensional continuous no-go

There is also no exotic finite-dimensional representation coming directly from a genuine continuous Q_ell-linear representation of P. Let rho:P→GL_n(Q_ell) be continuous. At a local factor SL₂(Q_q), q≠ell, the image of a compact open pro-q subgroup is compact, hence conjugate into GL_n(Z_ell), and intersects an open normal pro-ell subgroup. This intersection is trivial (compact pro-q and pro-ell), so rho has open kernel on the factor and is trivial by simplicity modulo center and perfectness. By continuity and density of finite-support products, rho factors through SL₂(Q_ell), if ell is among the complementary primes; if not, rho is trivial.

On SL₂(Q_ell), rho is locally analytic. Its Lie algebra differential is a finite-dimensional sl₂(Q_ell)-module, thus a direct sum of highest-weight modules Sym^m and integrates to a rational algebraic representation sigma of SL₂ (in a suitable basis). The representations rho and sigma have equal derivative. For every g their conjugation action on this differential agrees, so sigma(g)⁻¹rho(g) belongs to its commutant. The algebraic sigma-action commutes with that commutant, so these differences form a continuous homomorphism into the commutant. It has zero differential, hence is locally constant, so is trivial by the same local simplicity/perfectness argument. Thus rho=sigma. Restricting to rational H, and embedding the coefficient field Q_ell abstractly into C, yields only the ordinary standard symmetric-power sums.

This argument concerns continuous finite-dimensional representations of the completion, not arbitrary nonrepresentable solid objects or discontinuous abstract subquotients of their underlying point vector spaces. It underscores that an admissibility theorem or an intrinsically discontinuous construction, not just the solid change of categories, is needed.


## Hausdorffness and absence of finite-dimensional exotic submodules

In the actual Zariski-dense residual branch (and with its full complementary density), W admits a useful Hausdorff topology. Let L0≤L be a finitely generated Zariski-dense subgroup. Its closure in U is open by strong approximation for SL₂ over Q. Adjoin finitely many elements of L to generators of L0, using representatives for the finitely many cosets of that open closure in U; this gives a finite list lambda_1,...,lambda_r whose generated subgroup is dense in U.

On the Banach space C(U,F), with the nonarchimedean sup norm, one has

    ||f−f(1)||_infty ≤ max_j ||lambda_j·f−f||_infty.    (2)

Indeed telescope a word in lambda_j and their inverses. Each summand has norm at most the right hand side by translation invariance, so the ultrametric inequality bounds the whole word at no additional factor. By density and continuity this bounds all g∈U, and evaluation at 1 gives (2).

Choose a countable free basis of L. The vector space of ordinary 1-cocycles Z¹(L,C(U,F)) is the countable product of copies of C(U,F), since arbitrary values on a free basis extend uniquely. It is Fréchet. Each evaluation on a fixed word is continuous in the product topology. If coboundaries delta f_n converge on the basis, they converge on the finite list lambda_j, and (2) implies that f_n−f_n(1) is Cauchy in the Banach space. Its limit produces precisely the limiting coboundary. The subspace B¹ is closed, hence W is a Hausdorff Fréchet quotient.

The right U-action on cochains is jointly continuous coordinatewise and passes to the open quotient map to W. For any fixed g∈P, its action on W is continuous as well: use the usual explicit Shapiro chain map with a fixed transversal H/L, identifying C(P,F) as the product of C(U,F) over open cosets. Each evaluation of the induced cocycle on a fixed H word and fixed coset uses only a finite word in L and finitely many linear operations on the basis coordinates. Right translation moves the compact U across only finitely many such cosets, so restriction back along Shapiro is continuous. These fixed translations and joint continuity on open U give the asserted continuous P-action on W.

A finite-dimensional H-invariant linear subspace of W is closed (finite-dimensional subspaces of a Hausdorff topological vector space over Q_ell are closed), and therefore invariant under all of P by density and continuity. Its action is a genuine continuous finite-dimensional P-representation, so the preceding classification applies. In particular this excludes even nonsmooth exotic **submodules** of the derived defect under these hypotheses. It also excludes exotic finite-dimensional quotients by closed H-invariant subspaces. It does not exclude a wholly algebraic discontinuous quotient by a nonclosed subspace; this is a possible precise loophole, outside the usual analytic/solid admissibility machinery.
