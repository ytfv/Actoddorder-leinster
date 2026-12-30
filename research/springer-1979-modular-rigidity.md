# Finite-stage matrix rigidity, including almost all positive characteristics

Partial result for Springer 19.79. No unipotent existence or solution is claimed.

Let H ≤ SL₂(Q) be the Zariski-dense rational image established in the previous notes. Assume H inherits the original uniqueness hypothesis in all dimensions. Fix a finite subset F of H. Enlarge F to contain four matrices b₁,…,b₄ forming a Q-basis of M₂(Q).

**Proposition.** There are a finitely generated subgroup K ≤ H containing F and a nonzero integer D, divisible by the denominators of the entries of F, such that for every field k of characteristic zero or characteristic p not dividing D, every homomorphism s: K → SL₂(k) has one of two restrictions to F:

* s(f) = I for all f ∈ F;
* there is P ∈ GL₂(k) such that s(f) = P f P⁻¹ for all f ∈ F, where f is specialized along Z[1/D] → k.

This concerns matrices, not just characters, and does not assume s is semisimple. D and K may depend on F.

## Proof

Every homomorphism H → SL₂(C) is either conjugate to the inclusion or trivial. In the irreducible case this is uniqueness in dimension two. In the reducible case the image is triangular and therefore solvable; H is perfect, so its solvable image is trivial.

Use matrix variables X_g (g ∈ H) and impose the polynomial equations det X_g = 1, X_1 = I and X_g X_h = X_gh. For the trace test use the finite list of words

    W = { b_i b_j, b_i b_j b_l, f b_i : i,j,l ∈ {1,2,3,4}, f ∈ F }.

If s has equal traces to inclusion on W, the Gram matrix of the s(b_i) equals the Gram matrix of the b_i. Its determinant is nonzero over Q. Invert its numerator and denominators as part of D. Then the s(b_i) form a k-basis. Define the k-linear bijection T:M₂(k)→M₂(k) taking b_i to s(b_i). Trace pairings with all basis elements show both

    T(b_i b_j) = s(b_i)s(b_j),     T(f) = s(f).

The first equality follows from the triple traces and the second from the traces f b_i. So T is a bijective multiplicative k-linear map (hence unital). Skolem–Noether gives an inner automorphism; this proves the trace test over any permitted field. This step requires no reductivity assumptions about positive-characteristic representations.

A bad representation must have some nonzero matrix-entry discrepancy e=(X_f−I)_{ij} and some nonzero trace discrepancy t=tr(X_w)−tr(w) with w∈W. For each of the finitely many pairs (e,t), adjoin z et−1=0 to the group relations. The resulting polynomial system has no complex solution by the preceding dichotomy for H.

The ideal of this system in Q[all matrix variables,z] is the unit ideal. Otherwise a maximal ideal gives a countable characteristic-zero residue field, which embeds in C after choosing a transcendence basis, producing a solution. Thus 1 is a polynomial combination of finitely many equations with rational coefficients. For each (e,t), choose such a certificate. There are only finitely many certificates, involving only finitely many group elements and rational denominators. Let K contain F and all those elements, and enlarge D to invert every denominator appearing in the certificates, the trace constants and Gram basis. Under any homomorphism K→SL₂(k), the finite relations in the certificates hold. If both e and t were nonzero, substitute z=1/(et); the certificate evaluates to 1=0. Hence either every e vanishes or every t vanishes. The Gram test completes the proof. ∎

## Corollary: all exotic modular witnesses must escape a finite obstruction

For each fixed finite Zariski-dense core F and any exhaustion H=⋃ K_n by finitely generated subgroups, for sufficiently large n all representations K_n→SL₂(k) in characteristic zero and all but finitely many positive characteristics have either the trivial restriction to F or the same restriction up to conjugacy as the rational inclusion.

Consequently, an affirmative resolution of 19.79 would follow from the following statement about a prospective unipotent-free H:

There is a finite F such that for every finitely generated K containing F and every nonzero integer D there is some field of characteristic zero or a prime p∤D and a homomorphism K→SL₂(k) whose restriction to F is neither trivial nor conjugate to the inclusion.

The proposition rules out exactly this pattern under Springer's hypothesis. It is not established for general unipotent-free subgroups. In particular, merely reducing K at primes outside its denominators supplies the inclusion alternative, not the required exotic witness. Fixed-characteristic witnesses alone may lie at exceptional primes. This distinction prevents an incorrect argument from finite residual quotients.

The finite certificate also gives a direct proof of the finite-stage character contraction discussed earlier, without needing to assume that an inverse system of character varieties admits compatible representatives in advance.
