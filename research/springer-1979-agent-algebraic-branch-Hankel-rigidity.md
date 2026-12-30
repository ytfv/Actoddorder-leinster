# Algebraic-branch signed Hankel rigidity and arithmetic class-function tests

Status: a stronger obstruction specific to actual faithful rational H, independent of positivity, for constructing nonstandard finite-rank kernels from rational conjugacy data. No genuinely nonalgebraic bounded-rank construction has been found.

Let H≤SL₂(Q) be the hypothetical faithful Zariski-dense subgroup with no nontrivial finite quotient (a consequence of Springer). Regard it as a subgroup of the algebraic complex group S=SL₂. No unipotents are assumed when needed for the class-function tests below. Rank always means complex matrix/Hankel rank; functions need not be positive definite or bounded.

## 1. Finite Hankel rank plus algebraic dependence on rational matrix coordinates

Let \(f:H\to\mathbb C\). Its right translates span
\[
V_f=\operatorname{span}_{\mathbb C}\{x\mapsto f(xg):g\in H\}.
\]
Finite dimension is equivalent to finite rank of the kernel \(f(xy)\) on H×H (or \(f(x^{-1}y)\), by row reindexing). In that case right translation \(\rho(h)\varphi(x)=\varphi(xh)\) defines a genuine finite-dimensional representation, and f itself is a matrix coefficient via evaluation at e. No unitary hypothesis is imposed.

**Algebraic-branch rigidity theorem.** Suppose f has finite Hankel rank and, on a nonempty algebraic open subset U of S intersected with H, satisfies a nonzero algebraic relation
\[
P(h,f(h))=0,\qquad P\in \mathbb C(S)[Y]\setminus\{0\}
\]
of positive degree in Y, with rational coefficients defined there. Then the finite-dimensional translation representation \(\rho\) is the restriction of an algebraic representation of S. In particular f is the restriction of a **regular algebraic matrix coefficient** on S.

Proof. Choose a finite basis \(f_i(x)=f(xg_i)\) for V_f. By linear independence there exist fixed points x_j∈H such that the square evaluation matrix \(E=(f_i(x_j))_{j,i}\) is invertible: otherwise the evaluation functionals would fail to span the dual, leaving a nonzero linear combination of the f_i vanishing everywhere. Matrices of right translation are determined by
\[
\rho(h)=E^{-1}\big(f(x_j h g_i)\big)_{j,i}
\]
in this basis (up to the harmless row/column convention for coordinates).

Every entry \(f(x_j h g_i)\) is algebraic over the rational coordinate field \(\mathbb C(S)\) of h, on the open subset obtained by left and right translation of U. Intersect these finitely many nonempty opens and, if needed, shrink to ensure the leading coefficients of the corresponding nonzero polynomial equations remain nonzero. The resulting common open is nonempty because S is irreducible.

Let C be the algebraic Zariski closure of the graph \(h\mapsto(h,\rho(h))\) in \(S\times \operatorname{GL}(V_f)\). It is an algebraic subgroup. H has no finite quotient, so its map into the finite algebraic component group C/C⁰ is trivial; graph density implies C is connected, hence irreducible. The first projection C→S is onto because an algebraic-group image is closed and contains the Zariski-dense H. The graph points over the common open are dense in C (it is a nonempty open inverse image under the surjective projection). Thus the algebraic relations above also hold generically on C. We conclude that every coordinate of ρ is algebraic over \(\mathbb C(S)\) inside \(\mathbb C(C)\), and consequently the function-field extension \(\mathbb C(C)/\mathbb C(S)\) is finite: adjoining the finitely many algebraic entries and inverse determinant suffices to generate the full function field.

The surjection C→S therefore has zero-dimensional, hence finite kernel. A connected algebraic group admitting a surjective morphism onto SL₂ with finite kernel is semisimple (its connected solvable radical maps trivially) and the morphism is a central isogeny. The algebraic group SL₂ is simply connected, so this isogeny is an isomorphism. The second projection of its inverse is the desired algebraic extension of ρ. QED.

This argument uses the actual no-finite-quotient and rational Zariski-dense hypotheses, not the stronger classification of irreducible representations. It is valid even if the chosen algebraic branch of f is wildly discontinuous or not a rational function on H.

If f is central (conjugation-invariant), its regular extension is a class function on S by Zariski density of H×H in S×S. On the diagonal torus it restricts to a Laurent polynomial in z invariant under z↦z⁻¹, hence a polynomial in z+z⁻¹. The conjugates of the generic diagonal torus are dense, so globally
\[
f(h)=F(\operatorname{tr}h),\qquad F\in\mathbb C[T].
\]
Such central signed functions are linear combinations of the ordinary symmetric-power characters. Indeed these are the polynomials determined by the recurrence χ₀=1, χ₁=T, χ_{n+1}=Tχ_n−χ_{n−1}, with degree n and leading coefficient 1. A finite-rank algebraically constrained central function therefore supplies no new irreducible; its coefficient representation is algebraic and completely reducible.

The theorem applies to arbitrary finite choices of algebraic branches, piecewise rational expressions, finite-dimensional invariant bilinear-form formulas built from rational entries, eigenvalue square roots, fixed rational conjugacy transformations, and their field-algebraic combinations, whenever a common nonzero equation \(P(h,f(h))=0\) exists. For a finite choice of rational/algebraic branches take the product of their equations. It does not assert that every finite-rank function on H satisfies such an equation (that would amount to a broader rigidity result).

## 2. Concrete eigenvalue branch has infinite Hankel rank on actual H

For every h choose one eigenvalue of the defining 2D matrix in a conjugation-invariant manner, e.g. choose the larger modulus, resolving ties by any fixed ordering of complex numbers. In particular under the NIU assumption the only repeated eigenvalue cases are central, so there is no ambiguity from a nonidentity unipotent; the choice can in fact be made even without NIU. Let f(h) be this chosen signed complex eigenvalue. It satisfies globally
\[
f(h)^2-(\operatorname{tr}h)f(h)+1=0.
\]
If its Hankel rank were finite, §1 would imply f(h)=F(tr h) for a polynomial F. Zariski density gives polynomial identity
\[
F(T)^2-TF(T)+1=0
\]
in C[T], impossible: equivalently \(F(T)(T-F(T))=1\), so both factors must be constant, contradicting their sum T. Thus this genuine nonstandard algebraic conjugacy branch has infinite Hankel rank.

The same reasoning applies to a square-root discriminant branch \(f(h)^2=(\operatorname{tr}h)^2-4\), since T²−4 is not a polynomial square. In particular choosing individual eigenvalues, signs or ordering by rational quadratic eigenfields cannot yield a bounded-rank signed Hankel kernel unless the final function collapses to an ordinary polynomial trace expression.

## 3. Nonalgebraic p-adic valuation of det(h−I) also has infinite rank

Here is a concrete arithmetic conjugacy-invariant signed function using the NIU assumption. Put
\[
f_p(e)=0,\qquad f_p(h)=v_p(\det(h-I))\quad(h\ne e).
\]
In SL₂(Q), a nonidentity element with det(h−I)=0 is unipotent, so NIU makes this function well-defined. (The definition at e is arbitrary for the infinite-rank test.)

Choose a real hyperbolic b∈H, of infinite order. For all primes p outside a finite set it is integral with integral inverse, and its eigenvalues \(\lambda,\lambda^{-1}\) are p-adic units in a finite extension K/Q_p. Choose one odd such p outside the ramified primes of that quadratic eigenfield and with λ not a root of unity (true in every completion because b is hyperbolic over R). Take a positive power a=b^m for which the eigenvalue \(\beta=\lambda^m\) is congruent to 1 at sufficiently high p-adic depth. This is possible since its reduction lies in a finite multiplicative group and repeated p-powers drive a principal unit toward 1. Then the multiplicative p-adic logarithm, convergent and isometric on sufficiently deep principal units, gives
\[
v_p(\beta^n-1)=v_p(\beta-1)+v_p(n)
\qquad(n\ge1).
\]
Equivalently use the elementary binomial lifting-the-exponent calculation at deep odd-p depth. The second eigenvalue is β⁻¹, and \(\det(a^n-I)=-(\beta^n-1)^2/\beta^n\), so
\[
f_p(a^n)=2v_p(\beta-1)+2v_p(n).
\]
This is an unbounded sequence (n=p^k) but has O(log n) growth, hence subpolynomial growth of every positive exponent.

If f_p had finite Hankel rank, its restriction to this cyclic subgroup would be a matrix coefficient of a finite-dimensional complex representation of the infinite cyclic group, i.e. of powers of an invertible matrix. Jordan form gives a finite exponential-polynomial sequence \(\sum_j P_j(n)\gamma_j^n\), with distinct nonzero γ_j and polynomial P_j. Such a sequence cannot be both unbounded and of O(log n) growth. To see this, take the largest modulus of γ_j with nonzero coefficient and largest degree at that modulus. Divide by the corresponding exponential-polynomial scale. Along n→∞, the leading part is a nonzero finite sum of unit phases; it cannot tend to zero, because the Cesàro mean of its squared modulus tends to the sum of squared nonzero leading coefficients (distinct phases have zero cross Cesàro means). If the largest modulus exceeds 1 or equals 1 with positive degree, O(log n) growth would force that leading part to tend to zero. If all moduli≤1 and all degree-zero at modulus 1, the sequence is bounded. Contradiction. Hence f_p has infinite Hankel rank.

This negative test uses actual nonintegrality arithmetic, not positive-definite kernels or a general representation category argument. It does not cover every p-adic discontinuous trace expression, but excludes the direct valuation-of-discriminant/determinant construction as a finite-rank source.

## 4. Finite-valued and signed pseudocharacter cautions

A finite-valued function f on H of finite Hankel rank must be constant even without the algebraic-branch theorem: choose finite evaluations determining its translate span; every translate has evaluation vector in a fixed finite product, so only finitely many translates exist. H acts on this finite set, hence trivially by absence of finite quotients; f is constant. Residue-character and finite sign labels of trace conjugacy data are therefore also excluded if nonconstant.

Finally an arbitrary finite-rank central function need not be a trace character of its translation representation: it is a symmetric functional on a finite-dimensional quotient of the group algebra, and may detect nilpotent-radical data (generalized pseudotraces). Section 1 avoids this issue by proving algebraicity and hence semisimplicity of the actual coefficient representation under the algebraic-dependence hypothesis. Without that hypothesis, constructing any signed finite-rank function that is not a sum of prescribed irreducible characters does not alone prove the original conjecture: it may encode a nonsemisimple extension rather than a nonstandard irreducible. One would need a genuinely new semisimple constituent, an ordinary character/pseudocharacter identity of fixed degree, or an integrable deformation.

Thus the proposed trace-polynomial route has a precise constraint: no finite-rank algebraic branch of the actual rational matrix coordinates can produce the desired new irreducible, and the most direct nonalgebraic valuation branch has infinite rank. A viable signed-kernel construction must use more than rational conjugacy formulas and must overcome the extension-versus-irreducible distinction. No such construction is supplied here.


## 5. Direct NIU inverse-matrix kernel and the unit obstruction

There is also a short rank obstruction specific to the NIU inverse construction, requiring neither the algebraic-branch theorem nor trace classification. Finite-rank functions on a group form an algebra under pointwise products: each is a coefficient of a finite-dimensional representation, and the product is a tensor-product coefficient. The defining matrix entries and constants are such functions. A nonzero finite-support function on infinite H has infinite translate rank (choose translates with pairwise disjoint supports by avoiding finitely many differences at each step); in particular δ_e has infinite rank.

Under NIU define
\[
B(h)=
\begin{cases}(h-I)^{-1}&h\ne e,\\0&h=e.\end{cases}
\]
If all four entry functions of B had finite Hankel rank, the exact pointwise matrix identity
\[
(h-I)B(h)=(1-\delta_e(h))I
\]
would force δ_e to have finite rank, contradiction. Thus at least one entry has infinite rank. In fact for the scalar reciprocal trace function q(h)=1/(2−tr h) off e, with any finite value at e, one has \((2-\operatorname{tr}h)q(h)=1-\delta_e(h)\), so q has infinite rank directly. The missing unipotents allow the inverse to be defined but do not make it a bounded-rank representative function; the exceptional identity value itself creates the obstruction.

A useful generalization: if f,g are two finite-rank functions with pointwise product 1 on H, then both are constant. To see this take the direct sum of their finite-dimensional translation representations and the algebraic closure C of the image graph (or simply image); it is connected perfect as before. The corresponding regular functions F,G on C satisfy FG=1 by density. Restrict F to any coset of a one-parameter unipotent subgroup: this is a polynomial on the affine line with no zero (its inverse G is also polynomial on the coset), so it is constant. The connected perfect linear algebraic group C is generated by its unipotent radical (generated by one-parameter subgroups in characteristic zero) and the root subgroups of a semisimple Levi; these are all such one-parameter unipotent groups. Hence F is translation-invariant under generators and constant. This is the representative-function unit obstruction in precisely the perfect-group setting. No unproved claim about semisimplicity of all H-representations is made.


## 6. A concrete finite signed trace-distance target for an actual unipotent

There is a useful positive finite-configuration implication based on bounded-rank trace polynomials. Suppose E⊂H is a finite set of **distinct** matrices and \(t_1,\ldots,t_k\) are finitely many numbers different from 2, such that
\[
\operatorname{tr}(x^{-1}y)\in\{2,t_1,\ldots,t_k\}\qquad(x,y\in E,\ x\ne y).
\]
If
\[
|E|>\sum_{r=0}^k(r+1)^2
=\frac{(k+1)(k+2)(2k+3)}6,
\]
then H contains a nonidentity unipotent.

Proof: otherwise all off-diagonal trace differences avoid 2, since \(x^{-1}y\ne I\). Form the signed kernel
\[
P(\operatorname{tr}(x^{-1}y)),\qquad
P(T)=\prod_{i=1}^k\frac{T-t_i}{2-t_i}.
\]
It is exactly the identity matrix on E, hence rank |E|. Write the degree-k polynomial P as a linear combination of the natural characters χ_r of Sym^r, r=0,…,k. Each kernel \(\chi_r(x^{-1}y)=\operatorname{tr}(\operatorname{Sym}^r(x)^{-1}\operatorname{Sym}^r(y))\) has rank at most (r+1)², by expressing the trace as a sum over matrix entries. The displayed bound follows, contradiction. In the first case k=1, six distinct rational matrices in H with every off-diagonal trace difference either 2 or one fixed other trace t would suffice. The rank argument permits signed coefficients and uses no positive definiteness.

This is a specific algebraic configuration to look for in the actual subgroup, not another abstract representation extraction statement. Its construction is still missing. Zariski or local density alone only gives approximate trace levels, not the stated exact equalities.

One exact feature of the full-Comm branch offers a possible input but also explains why the simplest torus attempts fail. For any fixed a∈Λ and any finite menu g_i∈G, the intersection \(\bigcap_i(\Lambda\cap g_i^{-1}\Lambda g_i)\) has finite index in Λ. Hence a common positive power \(A=a^n\) satisfies \(g_i A g_i^{-1}\in\Lambda\) for every i. This supplies genuinely many prescribed rational conjugates in H, simultaneously. However a noncentral integral semisimple hyperbolic a in Λ has nonsplit rational eigenlines (a split rational eigenvalue integral with integral inverse would be ±1). In its eigenbasis,
\[
\operatorname{tr}\big(A^{-1}gAg^{-1}\big)
=2+c_g(\lambda^n-\lambda^{-n})^2
\]
for a fixed scalar c_g depending on g (compute directly from a diagonal A). The coefficient is zero exactly when g carries an A-eigenline to an A-eigenline; rationality and the Galois-conjugate pair then make g normalize the torus. If g commutes with A the conjugates coincide; if it swaps the two lines the difference is A^{-2} and the trace is not 2 for infinite-order A. More explicitly with g=[[a,b],[c,d]] in this eigenbasis and det=1, direct computation gives coefficient bc up to sign, and bc=0 forces both off-diagonal entries zero in the nonsplit rational situation (Galois interchanges the two eigenlines). Thus distinct rational conjugates of one common nonsplit power cannot themselves hit trace difference 2. The common-power construction would need additional products or genuinely different conjugacy classes to provide the desired low-distance level pattern.

No such finite configuration has been found. It is important not to treat the polynomial rank inequality itself as a proof that H contains such an E.
