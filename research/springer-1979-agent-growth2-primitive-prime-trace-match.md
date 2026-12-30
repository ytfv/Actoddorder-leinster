# Primitive-prime obstruction to arithmetic-ring conjugacy of exact matched powers

This supplements the matched-trace denominator and S-unit note. The result is stronger than a height obstruction: it excludes any conjugator in the fixed arithmetic ring for the two-shear match, even without a word-length bound.

Let λ∈SL₂(Z) be hyperbolic, α its eigenvalue of absolute value>1, T_m=α^m+α⁻m, U_m=(α^m−α⁻m)/(α−α⁻1). Set D=(tr λ)²−4. Then λ^m=U_mλ−U_(m−1)I, and T_m²−4=D U_m².

## 1. Every sufficiently large power has a fresh scalar −I reduction

**Lemma.** For every finite set T of rational primes, for all sufficiently large m there is an odd prime q∉T, q∤D, such that λ^m≡−I mod q.

Proof. Take a square root β of α in an algebraic closure. The pair (β,β⁻¹) is a Lehmer pair: both numbers are algebraic integers, their product is 1, their squared sum is tr λ+2∈Z\{0}, and their ratio α is not a root of unity. Let L_j be its Lehmer sequence:
```
L_j=(β^j−β⁻j)/(β−β⁻1)      if j odd;
L_j=(β^j−β⁻j)/(β²−β⁻2)     if j even.
```
Thus L_(2m)=U_m. By the primitive-divisor theorem of [Bilu–Hanrot–Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*](https://oskar-bordeaux.fr/handle/20.500.12278/166397), J. reine angew. Math. 539 (2001), 75–122, for 2m>30 there is a rational prime q dividing L_(2m) but not D or any earlier nonzero L_j. Such primitive primes are distinct for different m, hence eventually avoid the fixed finite set T and 2.

In particular q∤L_m. The identity
```
T_m−2=(β^m−β⁻m)²
 = (tr λ−2)L_m²     if m odd,
 = D L_m²           if m even
```
shows q∤T_m−2 (since tr λ−2 divides D). But q|U_m implies q|T_m²−4, so T_m≡−2 mod q. The Cayley-Hamilton formula for λ^m gives a scalar matrix mod q; its trace −2 forces that scalar to be −1 since q is odd. This proves the lemma.

## 2. No conjugator in the fixed ring for the matched two-shear element

Fix Γ_T=SL₂(Z[1/T]). Suppose f∈Γ_T and the external short word
```
X_n=W_n(k) f W_n(l) f⁻¹
```
has exactly tr X_n=T_m. Both factors are determinant-one unipotents (or the identity after reduction) and have trace 2 over every residue field at q∉T.

For all sufficiently large m choose q as in the lemma. If there were g∈Γ_T with X_n=gλ^m g⁻¹, reduction would give X_n=−I over F_q. But two trace-two determinant-one unipotents cannot multiply to −I over an odd field: B=−A⁻¹ would have trace −2, not 2. Contradiction.

**Thus every rational GL₂/SL₂ conjugator between the matched X_n and λ^m must fail to be integral invertible at some prime outside the fixed T.** In particular no conjugator belongs to Γ_T, irrespective of its word length, norm, or norm-class compatibility. Exact equality of traces does not suffice for membership in the same arithmetic conjugacy class.

This also blocks repairing the comparison by taking a fixed positive power r. At the selected primitive q the trace-matched X_n has trace −2 but is noncentral, hence has negative-unipotent Jordan form. For large m the fresh q does not divide fixed r, and X_n^r is still nonscalar mod q whereas λ^(mr)=(−I)^r is scalar. Thus no Γ_T conjugator for this powered pair either.

Similarly a product of three alternating shears in the same two fixed directions cannot reduce to −I at an odd prime: in a basis of the directions U(a)V(b)U(c), scalarity forces b=0, giving a single upper shear and scalar I. (If the directions coincide or become dependent mod q, the same conclusion is immediate.) A commutator with one unipotent operand also cannot equal −I mod q, since conjugation cannot replace a trace-two matrix by its negative. These observations do not cover arbitrary longer words.

## 3. Trace-only auxiliary matching also fails with a fixed irreducible Gram core

Let A₁,…,A₄∈M₂(Q) be fixed matrices forming a rational basis, in particular one can choose such matrices from the actual Zariski-dense rational group. Enlarge T to clear their denominators and exclude the primes dividing the nonzero rational determinant of their trace Gram matrix G_ij=tr(A_i A_j).

Suppose a trace-matched X_n as above and candidate Y_i∈Γ_T satisfy the finite exact equations
```
tr Y_i = tr A_i,
tr Y_i Y_j = tr A_i A_j,
tr X_n Y_i = tr λ^m A_i.
```
At the primitive q just obtained, outside the enlarged fixed T, the reductions of the Y_i form a basis of M₂(F_q) by the Gram determinant. Since λ^m≡−I,
```
tr((X_n+I)Y_i)=0  for every i.
```
Nondegeneracy of trace pairing forces X_n≡−I, again impossible.

Thus **simultaneous trace matching with a fixed irreducible auxiliary core cannot work for arbitrarily large m**, even if one never explicitly tries to find a conjugator. A moving auxiliary core would need Gram determinant degeneracy at every relevant fresh primitive prime, or a fundamentally different word for the trace-matched element. This is an actual arithmetic condition on any such proposal.

The lemma uses the fixed integral hyperbolic λ supplied in the branch under discussion. It does not create λ, a unipotent of H, or a short collision; it rules out a specific proposed auxiliary transport in the fixed arithmetic ring while leaving longer more structured word constructions open.