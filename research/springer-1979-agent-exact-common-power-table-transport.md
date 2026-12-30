# Exact simultaneous transport of actual common-power conjugate tables into short lifts

Status: positive construction of an entire finite moving multiplication table of actual H-elements, not merely individual traces, in the full-rational-commensurator branch. It does not yet arrange that the transported table violates freeness or gives a projective collision. No assumption H=SL₂(Q) is used.

Assume the original integral subgroup Λ=H∩SL₂(Z) is Zariski dense and \(\operatorname{Comm}_{SL_2(\mathbb Q)}(\Lambda)=SL_2(\mathbb Q)\). This is the preserved full-Comm residual branch, **not** known for arbitrary hypothetical H. Fix real-dense free F≤H with fixed finite alphabet as in the short-alternation setup; take f a fixed generator moving \(v_n=(1,n)^t\) for large n. Put \(\delta=\det(v_n,fv_n)\ne0\). Under NIU, |δ|→∞.

Choose an integral hyperbolic a∈Λ. For each n select m>0 such that \(A=a^m\equiv I\pmod{A_n^2}\), where δ=A_n/D_n is in lowest terms. This gives the earlier radius-one trace match
\[
k=(2-\operatorname{tr}A)/\delta^2\in\mathbb Z\setminus\{0\},\qquad
X=W_n(k) f W_n(1)f^{-1},\qquad \operatorname{tr}X=\operatorname{tr}A.
\]
Both characteristic polynomials are the same separable nonsplit quadratic (integral hyperbolic rational eigenvalues cannot both be rational integers with product one). Hence there exists \(g\in GL_2(\mathbb Q)\) with
\[
gAg^{-1}=X .
\]
No determinant-one conjugacy or conjugator in the fixed Γ_T is assumed. A rational GL₂ conjugator is enough for the constructions below because it conjugates rational SL₂ matrices to rational SL₂ matrices.

## 1. Exact finite-menu simultaneous table transport, with the power chosen afterwards

Fix **any finite menu** \(Z_1,\ldots,Z_s\in\Gamma_T\) together with their formal lifts in \(\bar F*\langle t\rangle\), each of F-block radius at most L. They may depend on n and may involve X; choose them after g is fixed. Let
\[
d_i=g^{-1}Z_i g\in SL_2(\mathbb Q).
\]
Global commensuration means each \(\Lambda\cap d_i^{-1}\Lambda d_i\) has finite index in Λ. The intersection across this finite menu is finite index. Consequently some common positive power \(A^r\) belongs to all these intersections, and
\[
h_i=d_i A^r d_i^{-1}\in\Lambda\subset H\qquad(1\le i\le s).
\]
The same rational conjugator g still intertwines this newly chosen power:
\[
\boxed{\qquad gh_i g^{-1}=Z_i X^r Z_i^{-1}.\qquad}
\]
This is the key improvement over choosing a new trace-matching X whenever the exponent changes. We match one A once; then increase the power after the conjugator menu is specified, without changing g or having to solve a new norm-class/trace equation. In particular the determinant of g need not be a norm square, and the conjugators d_i still lie in the globally commensurating SL₂.

The words \(Z_i X^r Z_i^{-1}\) have F-block radius at most \(2L+2\) (a safe bound accounting for concatenation). Powers of X have uniform radius one since its displayed word is mixed cyclically reduced in the free product. The total number of factors and integer shear exponents do not enter this bound.

Every exact multiplication relation among the actual h_i transfers to the evaluated short words by **one simultaneous rational group conjugation**. This preserves an entire multiplication table, all mixed traces, determinants and conjugacy invariants; it is not a mere primary trace agreement. Products or powers of the h_i for further table entries transfer likewise, although their word radius must be checked if using arbitrary menu products rather than the stated individual generators.

If the formal short lifts of some finite menu evaluated as these conjugates were not free on the corresponding formal generators, their nontrivial formal relation would be a genuine short kernel relation (with a radius bound once reduced). In particular any explicit multiplication triple among a bounded-radius tuple whose formal lifts fail that triple gives the desired type of relation with radius at most the sum of the involved radii, as in the multiplication-chunk lemma.

**Remaining condition.** The menu is chosen before the final common exponent r; full commensuration gives no bound on r. We need a finite menu of sublog-radius conjugators whose evaluated conjugates of X^r generate a nonfree group (or exhibit a specific nontrivial formal kernel relation) for this common r, ideally uniformly for every positive r. The construction alone does not establish this.

## 2. Special explicit GL₂ conjugator transporting upper-root conjugates with integer exponents

For the two-root X above there is an especially transparent menu. Put \(e_1=(1,0)^t\), \(c=\det(e_1,Ae_1)=A_{21}\) and \(\gamma=\det(v_n,Xv_n)\). Both are nonzero by nonsplit characteristic polynomial. In the basis (v_n,fv_n), X is \(U(k\delta)V(-\delta)\), so \(\gamma=-\delta^2\).

Define the rational GL₂ matrix g by mapping the cyclic basis
\[
e_1\mapsto v_n,\qquad A e_1\mapsto Xv_n .
\]
It conjugates A to X: verify on e₁ and Ae₁ using the common Cayley–Hamilton polynomial. Its determinant is \(\gamma/c\). For any q∈Q, conjugating the standard upper shear gives
\[
gU(q)g^{-1}=W_n(qc/\gamma)
\]
by the determinant-pairing formula \(gU_v(q)g^{-1}=U_{gv}(q/\det g)\). The initial congruence A≡I mod A_n² gives \(c/\delta^2\in\mathbb Z\). Thus for every **integer** q the conjugating shear \(W_n(qc/\gamma)\) has genuinely integral exponent.

For a finite menu of integers q_i, choose the further common power as in §1. The actual H-elements \(U(q_i)A^rU(-q_i)\) transport simultaneously to
\[
W_n(q_i c/\gamma)\,X^r\,W_n(-q_i c/\gamma),
\]
each of radius one after reduction, irrespective of q_i,r. This matches all mixed traces, not only individual ones.

More generally for a finite menu of rational q_i, impose initial congruence on A so that c is divisible by the relevant denominator multiples of A_n²; then qc/γ is still integral for each. The initial trace match k remains integral. The menu of root parameters must be chosen before setting this initial power if using this divisibility version.

## 3. Why the finite menu is not yet nonfree

For each fixed r the normal closure of X^r in the entire arithmetic Γ_T contains unipotents (normal subgroup/elementary generation theorems for S-arithmetic SL₂ with nonempty inverted primes), hence is not free in the required parabolic-root-free sense. But the finite menu of conjugators witnessing this may depend on r and may have long F-syllables.

In the simple upper-root menu of §2 the transported conjugates all lie in the group generated by W_n and X, equivalently the group generated by the two parabolics W_n and fW_nf⁻¹. Under the NIU short-cone regime this is a discrete free two-root group. Its normal closures of nonzero powers can themselves be free. Thus even an arbitrarily large finite menu of these particular actual H conjugates need not contain the desired nonfree relation. Exact multiplication-table transport is achieved, but it transports tables that may be completely compatible with the local free-product geometry.

The same caveat applies to menus wholly inside an already free small-radius root-conjugate subgroup K_{n,m}. To force a relation the conjugators must exploit enough of the full arithmetic overgroup while maintaining sublog F-block radius. Bounded normal generation controls the number of conjugacy factors but says nothing about the F-block radius of each conjugator; bounded elementary generation allows arbitrary S-integer root parameters that need not have short lifts in the designated W_n alphabet. Neither gives the needed uniform menu before the exponent r is chosen.

Thus this note supplies simultaneous exact H-table transport in the full-Comm branch and fixes the elementary exponent circularity for matching the traces/generator tuple themselves. It does **not** fix the stronger circularity of choosing a nonfree table witness after r or guarantee any actual short projective collision. The arbitrary-H case still lacks global commensuration altogether.
