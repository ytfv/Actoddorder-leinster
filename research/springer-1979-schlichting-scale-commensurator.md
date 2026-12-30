# Schlichting scale obstruction for a discrete commensurated core

This result addresses the finite-adelically discrete branch of the hypothetical Springer image H, and is not the desired existence proof.

## Proposition
Let Γ≤SL₂(Q) be Zariski dense and discrete in SL₂(Q_p) for some prime p. If H≤Comm_SL₂(Q)(Γ) is dense in SL₂(R) and unbounded at all finite primes, then the full rational commensurator C=Comm_SL₂(Q)(Γ) is unipotent-free. In particular it is proper.

Proof. Form the Schlichting completion L of the Hecke pair (C,Γ), i.e., the closure of the permutation image C→Sym(C/Γ) in the pointwise convergence topology. It is tdlc, and the closure U of Γ's image is compact open; the preimage of U is exactly Γ, since U is the stabilizer of the base coset and the image of Γ is dense there. There is no need to assume that the permutation map is faithful.

For any x∈C, if its image in L is uniscalar (both it and its inverse have scale one), then x's image normalizes a compact open subgroup V. Here we use the standard Willis scale theorem, including s(y^n)=s(y)^n and the equivalence s(y)=s(y⁻¹)=1 with normalization of a compact open subgroup; see G. Willis, Further properties of the scale function on a totally disconnected group, J. Algebra 237 (2001), and Kepert–Willis, Scale functions and tree ends, J. Aust. Math. Soc. 70 (2001), p.274, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A76DB5DDB20FA4A10EA275C37F87ADE/S1446788700002640a.pdf/scale_functions_and_tree_ends.pdf .

Set W=U∩V. For all n∈Z,
 [U:U∩x⁻ⁿUxⁿ] ≤ [U:W][W:W∩x⁻ⁿWxⁿ] ≤ [U:W][V:W].
The last inequality uses normalization of V. By the preimage property, this bounds [Γ:Γ∩x⁻ⁿΓxⁿ] uniformly.

On the other hand, for any M the set of x∈C with [Γ:Γ∩x⁻¹Γx]≤M has finite intersection with each compact subset of SL₂(Q_p). Indeed, fix two independent semisimple infinite-order a,b∈Γ with distinct eigenline pairs whose common centralizer is ±I (possible by Zariski density and rational torsion boundedness, or discrete tree action). Their M! powers must be in each such intersection by the permutation action on at most M cosets. Hence their x-conjugates belong to the discrete Γ and lie in compact sets for x in a compact set. Only finitely many pairs of conjugates occur, and fibers have size at most two. Thus no infinite-order element x with p-bounded powers can have both scales one.

Suppose C contains a nonidentity unipotent. Because C contains H, it is real-dense and all-prime unbounded. The independently Lean-replayed Wang arithmeticity theorem and previously checked bridge imply C=SL₂(Q). Fix a nonidentity unipotent u∈C. In a rational eigenbasis, diagonal conjugation by diag(2,1/2) sends u to u⁴. Such a diagonal conjugator lies in C because C is the full group. Its image in L conjugates the image of u to its fourth power. Thus s(u)=s(u⁴)=s(u)^4, giving s(u)=1, and similarly s(u⁻¹)=1. Yet u has infinite order and its powers are bounded in SL₂(Q_p), since u^n=I+nN, N²=0 and |n|_p≤1 for all integer n. This contradicts the preceding bounded-index argument. ∎

## Consequence for maximal Springer overgroups
The finite-adelically discrete branch has a canonical minimal support Γ=H∩SL₂(Z[1/S]) which is infinite Zariski-dense, discrete at each p∈S, and commensurated by H (previous notes). Hence C above is an NIU ambient overgroup of H.

Maximize the Springer property within C via Zorn: increasing unions preserve Springer's irreducible classification by the finite Burnside span argument. Denote this maximal subgroup H'. Then H' is normal in C. In fact, for g∈C, the subgroup J=H'∩gH'g⁻¹ contains Γ∩gΓg⁻¹, finite index in Γ. Since both H' and gH'g⁻¹ commensurate Γ, all of J's conjugate self-intersections inside either group contain intersections of finite-index subgroups of conjugates of Γ, hence are Zariski-dense. Therefore the previously proved first-Ext detection and dense intersection inheritance lemma (quotient 41992281) applies to all conjugates g^i H' g⁻ⁱ. Their generated group inherits Springer and remains in C, so maximality forces it to equal H'. This proves g normalizes H'.

Neither this normality nor properness of C forces a contradiction: C need not equal SL₂(Q), and H' could have infinite index in C or coincide with it. Also maximizing within C need not preserve finite-adelic discreteness of H' (not asserted). This is a genuine full-commensurator exclusion and rigidity-preserving maximality argument, but no full Springer proof/disproof.
