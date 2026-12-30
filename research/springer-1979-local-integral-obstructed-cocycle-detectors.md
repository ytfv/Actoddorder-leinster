# Local integral first-order and finite-jet detectors, without smoothness

30 Dec 2026. This is a new weakening of the desired local integral-component criterion: it is enough to obtain a (possibly obstructed) cocycle at an integral point, in fixed degree, detecting a fixed core. No such cocycle has been proved to exist on actual cofinal NIU stages.

Fix rational prime p and fixed nonidentity g∈H, and let Γ be a finitely generated stage containing g. All coefficient fields K below can be arbitrary finite algebraic extensions of Q_p, with valuation ring O_K (no degree or ramification bound). The established finite-stage bounded-element criterion says: for fixed dimension D, sufficiently late stages admit no representation Γ→SL_D(O_K) detecting g, uniformly over all K. Indeed pin simultaneously the characteristic polynomials of g and a fixed l∈H with p-nonintegral natural trace, or use the integral arithmetic idempotent certificates in b4010cb9. The same applies simultaneously to a finite core S by a finite union of pins.

## 1. Obstructed cocycles are sufficient local detectors

Let ρ:Γ→SL_d(O_K) and c:Γ→M_d(K) satisfy the adjoint cocycle equation
  c(xy)=c(x)+ρ(x)c(y)ρ(x)^−1.
Assume either ρ(g)≠I or c(g)≠0. Choose a nonzero scalar α∈K with sufficiently large p-valuation so that α c(s)∈M_d(O_K) on a finite symmetric generating set s of Γ. Because ρ and its inverse have integral entries, the cocycle equation then gives integrality of α c(x) for EVERY x∈Γ. Set
  σ(x) = [[ρ(x), α c(x)ρ(x)], [0,ρ(x)]].
Direct block multiplication gives a representation Γ→SL_{2d}(O_K); determinant is det(ρ(x))²=1. If ρ(g)≠I the diagonal block detects it; otherwise α c(g) is a nonzero upper block. This construction works for EVERY cocycle, even if it is obstructed as an actual analytic deformation within degree d and even if it is only a first-order tangent to a singular representation scheme.

Consequently for each fixed d and finite core S, on ALL sufficiently late stages and for EVERY p-integral degree-d representation, ALL adjoint cocycles vanish on S (and ρ itself is trivial on S). This is substantially stronger than asking that S be killed by every actual deformation on the same component. It also forces ρ and c to vanish on the entire normal closure of S in that stage: ρ(g)=I,c(g)=0 implies ρ(xgx^−1)=I,c(xgx^−1)=ρ(x)c(g)ρ(x)^−1=0.

A potentially easier exact positive target is therefore:
  for some fixed p,d,g, on cofinal fg stages Γ≤H, find an integral tuple ρ and ANY adjoint cocycle c with c(g)≠0.
It would contradict Springer uniqueness, without needing a smooth component, an integral lift on the same component, or Rumely. The required cofinal existence remains unproved.

## 2. Explicit linear Fox-type test for the cocycle target

Fix a finite generating tuple x_1,...,x_r of Γ. Given ρ, cocycle values C_i=c(x_i)∈M_d(K) are r d² scalar unknowns. For a word w=y_1...y_l its candidate cocycle is
  D_w(C)=Σ_j Ad(ρ(y_1...y_{j−1})) C(y_j),
where C(x_i)=C_i and C(x_i^−1)=−Ad(ρ(x_i)^−1) C_i. A tuple defines a cocycle of Γ iff D_w(C)=0 for every actual relation w of Γ. This follows by first constructing the unique map on the free group by the cocycle equation and then descending: a relator has natural image I and value 0, so normal products of relators also have value 0. Although Γ need not be finitely presented, the row span of all these linear relations has finite dimension ≤r d², so finitely many rows suffice.

Hence if any scalar coordinate of D_g is not in the span of the rows for actual relators, ordinary finite-dimensional linear algebra yields a detecting cocycle. Conversely on sufficiently late stages, for every fixed-degree p-integral tuple the entire row space of D_g (and D_s for s in the fixed core) is contained in that relator row span; otherwise the block construction contradicts the pin. No deformation-integrability hypothesis is needed. This gives an algebraic/computational target using only linear systems at arbitrary integral points, not merely at smooth points or on chosen horizontal components. A positive certificate needs actual knowledge of all relations or a finite presentation; a finite list of relators giving a failed span inclusion alone is not sufficient for a cocycle of Γ, since new rows can repair the inclusion.

Coboundaries vanish automatically on the core where ρ(g)=I. Thus a successful c would also detect a nonzero cohomology class on the core rather than a mere conjugation tangent. This still does not show that an arbitrary p-dense NIU rational Γ admits a bounded-degree compact representation with such a class.

## 3. Extensions and finite jets

More generally any degree-D representation over K with a finite invariant filtration whose diagonal block representations are integral can be conjugated into GL_D(O_K). In a basis respecting the filtration all matrices are block upper triangular. Choose a block diagonal conjugator with scalar powers of a uniformizer increasing in the block index (using conjugation C^−1 ρ C): for off-diagonal blocks (i,j), j>i, the factor π^{N(j−i)} kills all negative valuations among the finitely many generator matrices. Diagonal blocks remain unchanged. Integral invertible generator matrices and determinant one (in the SL case) imply integral inverses. Thus every bounded-size iterated extension of integral composition factors is itself an integral detector after conjugation. This proof needs neither the field nor the diagonal representations to be fixed across stages.

For a finite-dimensional local Artinian K-algebra A of K-dimension e and residue K, any representation Γ→SL_d(A) whose reduction is p-integral gives an SL_{de}(K) representation by the action on the K-space A^d. Determinant one follows from the maximal-ideal filtration: each diagonal block on m^j/m^{j+1} is a direct sum of copies of the residue representation, with determinant one. The same filtration proves integralizability by the preceding block scaling. The regular action is faithful on matrices over A, so a nonidentity g over A remains nonidentity. In particular a degree-d deformation over K[ε]/(ε^(r+1)) detects g in integral degree d(r+1), whether or not it lifts further.

For fixed d and bound e, sufficiently late stages therefore have S acting trivially on EVERY such bounded Artinian jet at EVERY p-integral residue point, including singular nilpotent directions. One can trade the dimension of the Artinian coefficient algebra for ambient representation dimension, exactly as with the degree-2d first-order cocycle.

## 4. Remaining gap

The natural rational representation has unbounded p-spectral data and is not an integral base point. The trivial base point offers ordinary trivial-module cocycles, which must kill any fixed core eventually by perfection. Finite-image base points have similar restrictions. No argument yet constructs the needed cofinal fixed-prime cocycles or bounded jets at genuinely useful integral base points in actual NIU stages; all-degree integral character-component inversion is consistent with the known facts. This strengthens the local approach by removing actual deformation integrability but is not a proof of the unipotent-existence assertion.


## Addendum: hostile perfection check on the cofinal detector criterion

There is an essential limitation to the apparent weakening in §1. In the ACTUAL perfect H, write the fixed g as a finite product of commutators [a_i,b_i] with all factors in H. Any cofinal stage eventually contains these irreducible group labels and the equality (it is an equality in actual H). If the integral base representation ρ kills all a_i,b_i, then on their generated subgroup the adjoint module action is trivial, so c restricts to an additive homomorphism there. It must kill g. Thus any detecting first-order cocycle in that stage requires the integral base representation itself to detect at least one of the finitely many FIXED a_i,b_i. By pigeonhole, a cofinal family of first-order detectors yields a cofinal family of integral degree-d base detectors of one fixed nonidentity factor. The original bounded-degree local integral detector criterion would already contradict Springer via that factor.

Likewise the bounded Artinian-jet extension cannot evade base detection merely by working in finite nilpotent directions. For any e choose k with 2^k≥e. Iteratively use perfection to express fixed g as a word in the k-th derived subgroup of the subgroup generated by a finite collection T⊂H of final commutator factors. This uses finitely many choices for each finite k, so T is fixed independently of all later stages. If the residue representation kills all T, their lifts in SL_d(A) lie in 1+M_d(m), where m is the maximal ideal and m^e=0. (A finite-dimensional local algebra of dimension ≤e has nilpotence index ≤e.) The elementary congruence commutator formula [1+M_d(m^a),1+M_d(m^b)]⊂1+M_d(m^(a+b)) then makes the k-th derived subgroup trivial. Hence g is killed by the entire jet. A cofinal detecting jet of uniformly bounded Artinian size therefore also entails cofinal residue detection of one fixed member of T in degree d.

These arguments show that the block-extension method is valuable as a LINEAR criterion for a given finite stage and an exact scheme-theoretic obstruction, not a way to bypass the cofinal bounded-degree base representation problem. In fact degree-d pinning on the finite commutator factors alone rules out all such bounded jets on g, without needing to invoke its inflated dimension. Any proposed proof producing a detecting cocycle or bounded jet must already use information ensuring base detection of some fixed factor; possession of many tangent directions at trivial or eventually core-trivial integral points does not suffice. Unbounded nilpotent jet sizes or unbounded degree would not give a bounded-dimensional contradiction.
