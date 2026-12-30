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

If H acts transitively on Q²\{0}, then H=SL₂(Q). First we show existence of a nonidentity unipotent. Indeed, assume H contains no nonidentity unipotent. Its action on nonzero vectors is free, because fixing a nonzero vector means trace two. For each r∈Q×, choose the unique A_r∈H taking e₁ to r e₁. These are upper triangular with diagonal entries r,r⁻¹. Their commutators are upper unipotent and therefore trivial. In particular each A_r commutes with A_2, which has distinct rational eigenvalues 2,1/2. In a rational eigenbasis of A_2 with first vector e₁, all A_r are T(r). The proposition gives a contradiction.

Thus a counterexample must have more than one orbit on nonzero rational vectors. Local density, additive generation of M₂(Q), and the existing representation rigidity do not currently prove this transitivity or full split-torus inclusion. The result is an explicit sufficient condition, not the missing unconditional step.

### Upgrading the transitivity criterion and a finite-orbit variant

Assume H contains a nonidentity unipotent and has only finitely many orbits on Q² outside zero. Rational conjugation allows us to assume U(c)∈H for c≠0. Scalar multiplication by Q× commutes with the H-action on vectors and permutes its finitely many orbits. The kernel W of this permutation action has finite index, and for some m>0 contains every r^m for r∈Q×. Consequently for every nonzero r there is B_r∈H taking e₁ to r^m e₁. Each B_r is upper triangular, so B_r U(c) B_r⁻¹=U(c r^{2m}) belongs to H. Taking r=1/n for positive integers n and then the n^{2m−1}-th power produces U(c/n). Integer powers now give every U(x), x∈Q. As above, Zariski density and a conjugate lower root group imply H=SL₂(Q).

In particular, the transitivity hypothesis forces H=SL₂(Q) unconditionally, without Wang's theorem: if H were unipotent-free the preceding argument would contradict the split-torus proposition, and once a unipotent exists this finite-orbit argument applies. The weaker hypothesis of finitely many orbits still leaves the unipotent-existence step open, since in the unipotent-free case it only gives a torus subgroup containing all m-th powers of rational parameters rather than the full torus required by our explicit quartic construction.

## Polynomial-avoidance refinement and literature context

The large-t argument above can be replaced by exact finite polynomial avoidance, and only a+b≠0 is needed (besides a−b=1). Put q=t², d=q−4b−1, n=q+4a−1 and L=8(a+b). Then s=−n/d, and

    (s²−1)d² = L(q+1).
    D(s)d² = d²+(a q−b)L(q+1) = P_D(q).
    N(s)d² = d²+b(q−1)L(q+1) = P_N(q).
    (a−b s²)d² = a d²−b n² = P_H(q).
    ((a q−b)s²+(a−b q))d²
      = (a q−b)n²+(a−b q)d² = P_K(q).

All four polynomials are nonzero: at q=−1, P_D,P_N,P_H each evaluate to 4(a+b)²; at q=4b+1, P_K evaluates to 16(a+b)^4. Choose t∈Q such that q=t² avoids all their roots and also 0,1,4b+1,1−4a. This is possible because infinitely many rational squares exist and a nonzero polynomial has finitely many roots. Then s≠0 and s²≠1 (q+1 is positive), D,N,a−b s² and the last displayed factor are nonzero. The quartic formula gives u²D=N; u≠0 follows. The factorization

    N(s)−s²D(s) = (1−s²)((a q−b)s²+(a−b q))

implies u²≠s². The reciprocal possibility u²=s⁻² is impossible because the lower-left equation reduces after multiplying by s² to (s²−1)(q−1)(a−b s²)=0. This proves the nondegenerate pivot without limiting estimates.

The full diagonal overgroup conclusion is consistent with the more general classification in R. H. King, *Subgroups of the special linear group containing the diagonal subgroup*, Journal of Algebra 132 (1990), 198–204, DOI [10.1016/0021-8693(90)90263-N](https://doi.org/10.1016/0021-8693(90)90263-N). The value of the present proof is a direct explicit rational pivot suitable for Lean, not a claim of a new classification. Its finite-index-torus variant remains unproved here.
