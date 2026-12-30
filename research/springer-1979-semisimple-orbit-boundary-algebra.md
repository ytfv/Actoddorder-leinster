# Semisimple orbit functions and the exact boundary discontinuity under NIU

Scope: H is a Zariski-dense subgroup of SL2(Q), dense in SL2(R), and every irreducible complex representation of dimension n is the natural Sym^(n-1). We ask whether H necessarily contains a nonidentity unipotent (NIU means the contrary). The following extracts an exact arithmetic boundary-function obstruction from **all-degree** uniqueness. It does not prove NIU impossible.

## 1. The full semisimple function algebra of a rational-line orbit

Put G=SL2(C). Fix a rational line x and its H-orbit O. Let L=Stab_H(x), K=Zariski closure of L in G. On C^O use left translation (h.f)(y)=f(h^-1 y). Define R_ss(O) as the algebraic sum of all finite-dimensional irreducible H-submodules of C^O. It is a unital algebra: each such module is a restriction of an algebraic representation of G, and tensor products of those are completely reducible, so the image under multiplication is again a sum of irreducibles.

There is a natural H-equivariant algebra isomorphism

    C[G]^K  -->  R_ss(O),  F |--> (hx |--> F(h)),

where superscript K denotes right-translation invariants. Well-definedness follows from L subset K; injectivity from Zariski density of H. For surjectivity, take a finite-dimensional irreducible W contained in C^O and its evaluation functional e_x. Extend its H-representation to G using uniqueness in its dimension. For f in W, f(hx)=e_x(h^-1.f), a regular function of h. This function is right L-invariant, hence right K-invariant by polynomial density. Every such irreducible contribution is in the image. Conversely the ordinary coordinate ring of SL2 is locally finite and semisimple under left algebraic translation (matrix coefficients, or polynomial filtration and reductivity), so every right K-invariant element lies in a finite-dimensional completely reducible left module; restriction to H remains semisimple by density. This proves both directions.

In particular the multiplicity of Sym^r in R_ss(O) is exactly dim (Sym^r)^K: evaluation at x identifies Hom_H(V,C^O) with (V*)^L, by the formula above. This includes arbitrary functions on O, not just rational or continuous functions.

## 2. NIU forces the boundary algebra to be large

Assume NIU. L lies in the rational upper triangular group in a basis beginning at x. Commutators of upper triangular determinant-one matrices are upper unitriangular; hence L is abelian. If L has a noncentral element a, it has distinct rational eigenvalues (repeated eigenvalue implies ±I under NIU, using a square if needed). Its rational eigenvalues are not ±1, so a has infinite order. Since every element of L commutes with a, L is contained in its split torus, and the Zariski closure of <a> is the entire torus. Thus K is a conjugate of the full complex diagonal torus T. Otherwise K is a subgroup of {±I}.

Consequently R_ss(O) is either C[G]^T (dimension 2) or C[G]^K for finite central K (dimension 3). In the first case multiplicity of Sym^r is 1 for even r, 0 for odd r; in the central case it is r+1 whenever the central character is trivial, 0 otherwise. In particular **every rational-line orbit has a nonconstant adjoint-equivariant function**: choose nonzero v in sl2(Q) fixed by L (diagonal in the eigenbasis in the first case, arbitrary in the central case), then

    O --> sl2(Q),  hx |--> h v h^-1

is well-defined. It cannot be constant by Zariski density and absence of a nonzero SL2-invariant adjoint vector.

When L is noncentral, there is even an H-equivariant complementary-line map: take y to the second rational eigenline of L (unique), and send hx to hy. In equations the associated rank-one idempotent E(hx) is h E_x h^-1 with image hx and kernel hy, where E_x has image x and kernel y. This is an exact rational section of the projection of ordered distinct line pairs to their first coordinate.

## 3. A local boundedness theorem (not just a global compact detector)

Every F in R_ss(O) bounded on O intersected with any nonempty real open interval I in P^1(R) is constant.

Proof: identify F with a regular function on G by §1, and write B=Stab_G(x). Real density of H and continuity of regular functions show that the bound holds on the whole real open set U={g in SL2(R): gx in I}: any g in U is approached by H-elements still in U. For fixed g in U, F(gb) is bounded over b in B(R), since (gb)x=gx. For a rational basis starting with x, B(R) consists of u(s)d(t), s in R, t in R^*. On each right upper-unipotent line the regular function is a polynomial in s; boundedness implies constancy. On each right diagonal line the regular function is a Laurent polynomial in t, bounded both as |t| approaches infinity and t approaches 0; hence constant. More explicitly, first fix the torus factor and vary the unipotent factor in u(s)d(t), then vary the torus, to conclude F(gb)=F(g) for all b in B(R).

For each fixed b in B(R), the regular function F(gb)-F(g) vanishes on the nonempty real-open subset U of SL2(R). Such a subset is complex-Zariski dense in G (local real analytic coordinates are a real form of the complex variety), so the equality holds for every g in G. B(R) is itself Zariski dense in B, hence F is right B-invariant. A regular function on G constant on B-cosets descends to a regular function on G/B=P^1(C), and therefore is constant. One can verify the descent on the two affine line charts by their standard algebraic sections into SL2. QED.

This forces the adjoint function in §2, and every nonconstant semisimple coefficient function, to be **unbounded on every interval of its own orbit**, not merely discontinuous at one point. The complementary-line section has a graph dense in the real space of ordered distinct pairs, by density of H acting transitively on that space; it has no continuous extension at any point. More generally if H is jointly dense in a finite tuple of local factors, the same orbit graph is dense in the product of ordered pair spaces at those factors.

## 4. Exact limitation and remaining implication

The all-degree hypothesis classifies the semisimple orbit algebra, but it does NOT identify it with the regular or locally bounded functions of the underlying projective coordinate. In fact NIU predicts the opposite by §§2–3. A countable dense orbit carries violently discontinuous functions; Baire category of the ambient projective line does not transfer to that countable orbit. Thus it is invalid to invoke real density alone to identify the two algebras.

A sufficient new route would establish that for at least one rational-line orbit every finite-dimensional semisimple coefficient function is locally bounded on some nonempty interval, or merely that no equivariant adjoint map of the type in §2 exists. This would contradict NIU directly. No such regularity has been shown under the stated hypotheses. The exact nonidentity unipotent existence assertion remains unresolved.

For contrast, if H=SL2(Q), the rational-line orbit is all P^1(Q), its L has Zariski closure B, and C[G]^B=C. Hence this algebraic boundary test does separate the two branches if one can force the missing regularity or triviality from rigidity.
