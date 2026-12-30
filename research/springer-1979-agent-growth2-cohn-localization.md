# Universal localization at h−1: quotient classification

Status: exact finite-dimensional and characteristic-p constraints; no contradiction. H is faithful rational Springer NIU candidate, perfect/no finite quotients, V=Q². Put
    R = Z[H][(h−1)⁻¹ : h≠1],   L=Q⊗R
in the universal (Cohn) sense, adjoining two-sided inverses. These rings are nonzero: the natural representation sends every h−1 to an invertible matrix. Its image is M₂(Q), since the rational span of Zariski-dense H equals M₂(Q).

## 1. Finite-dimensional localization modules

For a finite-dimensional complex H-module W, extension to an L-module is unique iff every h−1 acts invertibly. In a composition series, the matrices h−1 are block triangular, so this is equivalent to invertibility on every simple composition factor. Consequently the localizable finite-dimensional module subcategory is full, exact, and extension-closed.

By Springer the simple factors are V_n=Sym^n(V_C). For any noncentral infinite-order h, NIU means semisimple eigenvalues λ^±1 with λ not a root of unity. Its V_n weights are n,n−2,...,−n. Thus no even n is localizable (weight zero). For rational torsion, possible orders are 1,2,3,4,6. Orders 2 or 4 present no obstruction to an odd weight; order 3 (also implied by order 6) obstructs every odd n≥3 (weights ±3 occur). Therefore:
* If H has an element of order 3, the **only** finite-dimensional simple L_C-module is V_1.
* Otherwise the finite-dimensional simples are exactly V_n for odd n.

The same argument over Q gives rational forms (all simple types are absolutely irreducible and rational; base change and Schur descent). Every positive-degree Ext¹ between localizable simple modules computed in finite-dimensional L-modules is the corresponding ordinary H-module extension, since every such extension remains localizable. In particular
    Ext¹_L(V_1,V_1) ≅ H¹(H,End V_1) = H¹(H,Sym² V),
the trivial summand vanishing by perfectness.

If order 3 occurs, a finite-dimensional L_C-module's semisimplification is V_1^k. In its algebraic image closure the reductive SL₂ acts on the ambient End(V_1⊗C^k)=End(V_1)⊗M_k(C). Hence all Lie radical constituents have highest weight 0 or 2, not larger. If H¹(H,Sym²)=0, every finite-dimensional L-module is completely reducible (split extensions by induction), and the quotient of L by the intersection of kernels of finite-dimensional reps is exactly M₂(Q). This does not establish L=M₂(Q); a nonzero ideal unseen by finite-dimensional reps is not excluded. Nor does it rule out higher-weight twisted H¹ classes, which cannot be detected by localizing at h−1 when torsion of order 3 occurs.

## 2. No finite-dimensional division quotient

Suppose D is a finite-dimensional Q-division algebra quotient of L. Images of the inverses (h−1)⁻¹ are polynomials in h over Q (Cayley–Hamilton on finite-dimensional D by left multiplication, with nonzero constant term for an invertible element). Thus D is exactly the Q-span of images of H.

Choose an embedding into M_d(C) after splitting over an embedding of its center into C; the image spans M_d(C), so H is irreducible there. By Springer it is equivalent to the standard rational V_(d−1). But the Q-span of that representation is M_d(Q): Zariski density and absolute irreducibility give full matrix algebra over C, and a basis can be chosen from rational matrices. Consequently conjugation identifies D with M_d(Q), which is not a division algebra for d>1. For d=1 a scalar representation of perfect H is trivial, violating invertibility of h−1. Contradiction.

More generally finite-dimensional semisimple Q-algebra quotients of L have only split matrix simple factors, whose degrees are exactly among the permitted modules from section 1, with no Schur-index obstruction. This classification does **not** imply existence of a finite-dimensional division quotient. The original split matrix quotient is already stably finite and satisfies the h−1 invertibility constraints; a unital division quotient of it is impossible. In a general ring, invertibility of differences of group elements says nothing about invertibility of arbitrary nonzero linear combinations; even in the natural quotient a rank-one matrix is a linear combination of H.

## 3. Torsionfree affiliated and division ring comparisons

If H is torsionfree, on ℓ²(H) each operator λ(h)−1 has zero kernel and dense image for h≠1: its fixed vectors would be square-summable constants along infinite h-orbits, impossible, and the adjoint has the same property. It is therefore invertible in the ring U(H) of affiliated operators. Universal property gives L→U(H) whose restriction to QH is injective. In particular L is not PI, since by Tits H contains free F₂ and hence QH contains a free associative algebra on two generators. This does not show L→U(H) is injective, nor that U(H) is division (it is a stably finite von Neumann regular ring).

Strong Atiyah for H would imply that the division closure of QH in U(H) is a division ring, giving yet another infinite-dimensional target for L. See [Linnell, Division Rings and Group von Neumann Algebras](https://www.researchgate.net/profile/Peter_Linnell/publication/239517533_Division_Rings_and_Group_von_Neumann_Algebras/links/5b2ab56caca27209f3796247/Division-Rings-and-Group-von-Neumann-Algebras.pdf), applicable e.g. to torsionfree free-by-elementary-amenable groups. H has not been placed in such class; local free-on-tree residuals do not imply H free-by-elementary-amenable. Even a division embedding into infinite-dimensional D would not contradict section 2, which concerns finite-dimensional quotients.

Explicit boundary model: a rational nonabelian Schottky group F₂ (e.g. disjoint ping-pong hyperbolic generators in SL₂(Q)) is NIU, so its L maps onto M₂(Q). As F₂ is bi-orderable, QF₂ embeds in its Malcev–Neumann series division ring, where all h−1 invertible; its L simultaneously maps to that division ring (not necessarily onto a division subring). Thus rank-two split fixed-point-free representation is compatible with an infinite-dimensional division embedding and with a non-PI localization. This model lacks perfectness and full uniqueness, and refutes only the algebraic inference from rank-two fpf to forced finite-dimensional division quotient.

For a finite-order h, the affiliated approach instead fails: λ(h)−1 has nonzero kernel projection, so no homomorphism extending the regular representation can invert it. In R, if h has prime order ℓ, the equality (h−1)(1+...+h^{ℓ−1})=0 forces the norm sum to vanish, and the cyclotomic product identity ∏_{i=1}^{ℓ−1}(1−h^i)=ℓ holds (evaluate the polynomial identity modulo the cyclotomic polynomial). Thus ℓ itself is a unit in R. This only inverts the torsion primes 2,3 by that argument.

## 4. New positive characteristic exclusion

There is **no nonzero finite-dimensional R-module over the algebraic closure of any finite field F_p**. Such a module would give a faithful fixed-point-free homomorphism H→GL_d(F̄_p), where faithfulness follows immediately from invertibility h−1. The image is locally finite: finitely many matrices have entries in a common finite field. Every finite subgroup has order coprime to p because a nontrivial p-element in positive characteristic is unipotent and has eigenvalue 1.

The Jordan bound for finite p′ linear groups is uniform in d: lift a finite subgroup to characteristic zero by the splitting of its preimage in GL_d(W(F_{p^r})) over the pro-p congruence kernel (coprime Schur–Zassenhaus), then use ordinary Jordan. See primary [Rapinchuk, On strong approximation for algebraic groups, section 3C](https://library.slmath.org/books/Book61/files/70rapi.pdf). Thus every finite subgroup has an abelian normal subgroup of index ≤J(d). Compactness gives such a normal subgroup for the locally finite image: in the product {0,1}^H impose the subgroup, normality, commuting and index≤J conditions on membership. Each finite set of conditions is witnessed inside one finite subgroup, where Jordan provides the membership assignment; the conditions are closed, hence jointly satisfiable. Since H has no nontrivial finite quotients this abelian normal subgroup must be whole H, and perfection makes H trivial. Contradiction.

This excludes finite-dimensional representations over algebraic positive characteristic even when entries run through arbitrarily large finite fields; no finite-generation assumption on H. It does not exclude arbitrary transcendental characteristic-p representations. And the absence of all such finite-dimensional R-modules need not make p invertible in R without a Jacobson/PI/finite-type theorem. R already has quotient M₂(Q), which itself has no positive-characteristic unital representation. The denominator-free reduction argument fails for this infinitely generated noncommutative ring; full uniqueness in characteristic zero does not give an appropriate specialization theorem.

## 5. Missing step

A finite-dimensional division quotient of actual L would now yield contradiction, but neither universal localization nor affiliated division closure produces one. A useful new theorem would force L to have such a quotient, or force a nonzero positive-characteristic finite-dimensional module of R, or establish finite-type/PI and specialization properties strong enough to imply one. The exact module classification above identifies where such a theorem would need genuinely new arithmetic input.
