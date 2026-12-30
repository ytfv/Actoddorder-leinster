# Projective multipliers, central covers, and NIU centralizer constraints

Status: rigorous reductions; no contradiction. H is the faithful rational Springer candidate, perfect with no finite quotients, all complex simple modules Sym^n of inclusion, and NIU. Write Z=H∩{±I}, Q=H/Z.

## 1. All finite-dimensional projective representations of H lift

Let α:H→PGL_d(C) be projectively irreducible, meaning representative matrices have no common proper nonzero invariant subspace. Its algebraic closure L is connected (the component quotient is finite). The inverse image of L in GL_d is connected and irreducible. By Lie–Kolchin its unipotent radical has nonzero fixed space, invariant by normality, and hence acts trivially. The connected center acts by scalars (Schur). It follows that L is semisimple.

The faithful algebraic embedding Ad:PGL_d→GL(End(C^d)) makes Ad∘α a completely reducible H-representation: algebraic L-modules are semisimple. By the Springer hypothesis it is a sum of symmetric powers of the rational inclusion, hence extends to an algebraic representation r of SL₂. Since H is Zariski dense, r(SL₂)⊆Ad L. Thus the original α extends to algebraic ᾱ:SL₂→PGL_d. Any algebraic homomorphism SL₂→PGL_d lifts through SL_d→PGL_d by algebraic simply connectedness (pull back the central isogeny, take identity component). The lift restricted to H is therefore Sym^(d−1) up to equivalence.

For arbitrary α, choose a minimal common invariant subspace W for representatives and projectively restrict to W. This restriction lifts by the preceding argument. For every h scale a representative A_h by the unique scalar making its restriction equal that lift on W. Any projective multiplication discrepancy is scalar and is 1 on the nonzero W, so these scaled A_h multiply exactly. Thus all α lift linearly, including nonsemisimple projective representations. The lift is unique up to a scalar character, which is trivial for perfect H.

In cohomological language the set of multiplier classes in H²(H,C*) realizable by finite-dimensional projective representations is exactly {0}. This does **not** assert H²(H,C*)=0.

## 2. Exact projective multiplier classes on Q

If Z=1, the preceding result applies verbatim. If Z={±I}, let ε be the pushout along {±1}→C* of the natural double-cover class. It is nonzero: a splitting of the induced projective two-dimensional representation of Q would pull back to a linear lift on H differing from inclusion only by a scalar character, hence would send −I both to I and −I.

Every irreducible projective representation of Q pulls back to an irreducible projective representation of H, so is the projectivization of Sym^n. Its multiplier is 0 for even n and ε for odd n. General projective representations have multiplier equal to that of any minimal invariant subspace, so realizable classes are exactly those two. Also every irreducible ordinary representation of Q has odd dimension (even n).

## 3. Perfect finite central covers

For any perfect group E with a central exact sequence 1→C→E→H→1 and finite C, all finite-dimensional complex representations of E kill C. Indeed C acts simultaneously diagonalizably, giving E-invariant scalar-character summands. On such a summand projectivize to H; lift linearly by section 1. The original E-representation and the pulled-back lift differ by a scalar character of E, hence coincide. This proves equivalence of the entire finite-dimensional representation categories, including extensions; any nontrivial such E is not linear.

For an arbitrary perfect central extension (possibly infinite C), every irreducible representation kills C by the same Schur argument, but extensions on which C acts nonsemisimply are not covered. In particular the universal central extension of H has exactly the same simple representations as H.

The Schur multiplier of the ambient SL₂(Q) cannot be assumed zero. See K. Hutchinson, [The second homology of SL₂ of S-integers](https://arxiv.org/abs/1412.0953), identifying rank-one Steinberg universal central extensions for specified S. These require elementary root subgroups, absent in H under NIU. Pullback of a central cover along H→SL₂(Q) is legitimate, but proving its multiplier realized by a finite-dimensional projective H-representation would be a new result; ambient covers themselves can be nonlinear.

## 4. If −I is absent: CSA and torsion constraints

All nonidentity h∈H are semisimple if NIU (negative noncentral unipotent squares give nontrivial unipotents). Their algebraic centralizers are maximal tori T_h. If −I∉H, then every nontrivial abelian maximal subgroup is A=T_h∩H, and A is malnormal. Indeed if gAg⁻¹∩A contains nonidentity k, then unique semisimple tori imply gT_hg⁻¹=T_h. The normalizer outside T_h consists, over C in eigenbasis, of antidiagonal determinant-one matrices with g²=−I, impossible. Thus g∈A. This proves the CSA condition. Rational torsion has traces −2,−1,0,1,2 and possible orders 1,2,3,4,6; only order 3 survives if −I∉H. No element then is conjugate to its inverse except identity. If −I∈H, any inversion of noncentral semisimple h forces an order-four conjugator; real elliptic tori admit no such real conjugator at all (normalizer inversion has real determinant negative in a complex structure basis).

CSA alone does not give residual finiteness or a nontrivial finite quotient for infinite groups. The elementary above proof uses actual faithful 2×2 matrices and is insensitive to full uniqueness; no imported CSA classification is needed.

## 5. Weight-zero defect for twisted cocycles on centralizers

Let V=Sym^n C² and f:H→V a 1-cocycle. Fix infinite-order h, so h has eigenvalues λ^±1 not roots of unity. Let P_h project onto V^h (weight zero); it commutes with C_H(h). For k commuting with h, the two expressions f(hk)=f(kh) give

(1−k)f(h)=(1−h)f(k).

When n odd, 1−h is invertible, so after subtracting a coboundary making f(h)=0, f(k)=0 for every commuting k. When n even, V^h is the weight-zero line and T_h acts trivially there. The map k↦P_h f(k) is additive on C_H(h) and independent of coboundary.

If w h w⁻¹=h⁻¹, then P_h f(h⁻¹)=−P_h f(h), while the cocycle conjugation formula

f(whw⁻¹)=w f(h)+(1−whw⁻¹)f(w)

gives P_h f(h⁻¹)=w P_h f(h). On the zero-weight monomial x^{n/2}y^{n/2}, an antidiagonal determinant-one w acts by (−1)^{n/2}. Hence if n≡0 mod4, local weight-zero defect P_h f(h) vanishes on inverted elements; for n≡2 mod4 this yields no constraint. For odd n and central −I∈H, all H¹(H,V)=0 by the usual central element contraction: make f(−I)=0 by a coboundary, then (1−(−I))f(h)=0.

The local Jordan defect criterion of the prior proalgebraic note therefore reduces the even weight obstruction at inverted hyperbolics, but existence of enough exact normalizer inversions is not known. Local density cannot replace exact equalities. In the centerless CSA branch such inversions do not exist at all.

## Remaining possible attack

A realizable nonzero multiplier on H (or a third class on Q) would contradict Springer directly, even with no assumed lift. A perfect nontrivial finite central cover that is linear would also contradict. We have not constructed either for the actual faithful H. Similarly no proof that all even weight defects vanish on all elements, or that H contains −I, follows from these constraints.
