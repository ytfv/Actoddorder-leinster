# Exact split-torus criterion for a nonidentity unipotent

Partial progress on Springer 19.79; no unconditional solution is claimed.

Let H ≤ SL₂(Q) be Zariski dense. Write T(t)=diag(t,t⁻¹) for t∈Q×.

**Proposition.** If T(Q×)⊂H, then H=SL₂(Q). The proof is purely rational algebra, with no arithmeticity or commensurator assumption.

Choose A=(Aij)∈H with all four entries nonzero, and put
a=A11 A22, b=A12 A21. Then a−b=1. By Zariski density choose A with a not in {0,1,1/4,1/2,3/4}; these are finitely many proper algebraic exclusions. Define S(s)=A T(s) A⁻¹. Its entries are

    α(s) = a s − b/s
    β(s) = A11 A12(1/s−s)
    γ(s) = A21 A22(s−1/s)
    δ(s) = a/s − b s.

We construct an upper triangular, nondiagonal product S(s)T(t)S(u) with rational nonzero s,t,u. Its lower-left entry equals γ(s)tα(u)+δ(s)γ(u)/t. Thus it vanishes precisely when

    (s²−1)t²(a u²−b)+(a−b s²)(u²−1)=0.

Put q=t², N(X)=1+b(q−1)(X²−1), D(X)=1+(a q−b)(X²−1). We need u²=N(s)/D(s).

Here is an explicit rational point on this quartic. Set

    k=(a+b)(q−1)/2,
    s=−(q+4a−1)/(q−4b−1),
    u=(s+k(s²−1))/D(s).

Indeed the polynomial P(X)=(X+k(X²−1))²−N(X)D(X) vanishes at 1 and −1. At 1 its derivative is zero. Its leading coefficient is
L=(q−1)(q−1−4b)/4, and its cubic coefficient is 2k. As long as L≠0, the fourth root is −1−2k/L=s. This proves P(s)=0, so u²=N(s)/D(s).

Choose t a sufficiently large positive integer. Then

    s→−1,  q(s²−1)→8(a+b),
    D(s)→(4a−1)²,  N(s)→(4a−3)².

Hence s,t,u are nonzero and defined. Also s²≠1 for all sufficiently large t, since a+b≠0 and the expression for s is not identically ±1. We have u²≠s²: otherwise the equation N(s)−s²D(s)=0 and s²≠1 give
s²=(bq−a)/(a q−b). As q→∞, the right side tends to b/a≠1 while the left side tends to 1. In particular u²≠1 as well, because the defining lower-left equation would then force s²=1.

Now suppose the upper-right entry of S(s)T(t)S(u) also vanishes. Since β(v)/γ(v)=−A11 A12/(A21 A22) is constant when v²≠1, the two zero entries imply

    α(s)δ(s)γ(u)²=γ(s)²α(u)δ(u).

Using α(v)δ(v)=1+β(v)γ(v) and the constant ratio, this reduces to γ(u)²=γ(s)². Thus (u−1/u)²=(s−1/s)², whence u²=s² or u²=s⁻². The first possibility was excluded. In the latter, substitution into the lower-left equation factors it as (q−1)(s²−1)(a−b s²)/s²=0. For large q the factors are nonzero because q≠1, s²≠1, and a−b s²→1. So the upper-right entry is nonzero.

The product B=S(s)T(t)S(u) lies in H by hypothesis and is upper triangular but not diagonal. Its commutator with T(2) is a nonidentity upper unipotent: conjugation by T(2) multiplies the nonzero upper-right entry by four. Denote its additive parameter by c≠0.

For every r∈Q×, conjugation by T(r) gives U(c r²). Since every rational is a difference of two rational squares (x=((x+1)/2)²−((x−1)/2)²), and U(0) is the identity, H contains U(Q). By Zariski density take A'∈H with nonzero lower-left entry. The groups U(Q) and A' U(Q)(A')⁻¹ then generate SL₂(Q): conjugate the second root subgroup by a suitable element of U(Q) to move its fixed line to the second coordinate line, and use elementary matrix generation. This proves the proposition.

## Consequence for a prospective unipotent-free counterexample

If H acts transitively on Q²\{0}, then the proposition already forces H=SL₂(Q). Indeed, assume H contains no nonidentity unipotent. Its action on nonzero vectors is free, because fixing a nonzero vector means trace two. For each r∈Q×, choose the unique A_r∈H taking e₁ to r e₁. These are upper triangular with diagonal entries r,r⁻¹. Their commutators are upper unipotent and therefore trivial. In particular each A_r commutes with A_2, which has distinct rational eigenvalues 2,1/2. In a rational eigenbasis of A_2 with first vector e₁, all A_r are T(r). The proposition gives a contradiction.

Thus a counterexample must have more than one orbit on nonzero rational vectors. Local density, additive generation of M₂(Q), and the existing representation rigidity do not currently prove this transitivity or full split-torus inclusion. The result is an explicit sufficient condition, not the missing unconditional step.
