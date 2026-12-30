# Split-torus coset growth and twisted induction

Partial results for Springer 19.79. This is not a proof that the Springer rational image contains a nonidentity unipotent.

## 1. A scalar-torus criterion beyond finite index and cofinite units

Let `H <= SL_2(Q)` be Zariski dense, and suppose it contains `T(a)=diag(a,a^-1)` for a subgroup `A <= Q^*`. Define

    c_A(L) = # { x A : x in Q^*, h(x) <= L },

where h(a/b)=log(max(|a|,|b|)) for coprime integers a,b. Suppose

    c_A(L) = o(L^(1/4))  as L -> infinity.

Then H contains a nonidentity unipotent. In particular this applies to a proper infinite-index A with infinitely many deficient prime unit directions, not just the finite-index or cofinite-unit criteria established in springer-1979-agent-algebra.md.

Proof: choose g in H such that the endpoints g(0),g(infinity) are distinct nonzero finite rational points. Rational diagonal conjugation preserves T(A) and normalizes them to K,1, with K != 0,1. Put

    f(z) = (z-1)/(z-K).

The conjugate h(t)=g T(t^-1) g^-1 acts by multiplication by t^2 in the coordinate f. For an appropriate nonzero rational d the genus-one curve

    E_d: w^2=d(x^2-1)(x^2-K)

with origin (1,0) has an infinite-order rational point P, and the nonconstant rational function eta=w/(x^2-K) satisfies eta^2=d f(x^2). This is exactly the twist existence established in the earlier finite-index proof: for each nonexceptional rational x choose d=f(x^2) to obtain a rational point; all twists are isomorphic over C preserving the origin and x, so Mazur's uniform bound for rational torsion and the finite number of bounded-order points on a fixed complex elliptic curve give an infinite-order point on one twist.

Use nP for 1 <= n <= N. The standard elliptic canonical-height formula and rational-function height bound give

    h(x(nP)), h(eta(nP)) <= C N^2

for a constant C depending only on the fixed E_d,P and functions. More precisely, a fixed rational function on an elliptic curve has logarithmic height O(1+hat_h(Q)); hat_h(nP)=n^2 hat_h(P). Omit finitely many points at which either coordinate is zero or a pole, or x^2 is 0,1,K. Distinct points nP have bounded multiplicity under x^2 (a nonconstant rational map of fixed degree). Assign each remaining point the two cosets (x A,eta A). The number of colors is <= c_A(C N^2)^2 = o(N). Hence there are arbitrarily many distinct x^2 values of one color. In fact four distinct x^2 values suffice.

Fix one of those values X=x^2; let Y=y^2 range over three other distinct values of that same color. Then

    s=y/x in A,
    t=eta_y/eta_x in A,
    r=s^2=Y/X != 1,
    t^2=f(Y)/f(X).

Both h(t) and T(s) send X to Y, and B_Y=T(s)^-1 h(t) fixes X. It is projectively nonidentity: otherwise the projectively nonidentity T(s) fixes the four distinct points 0,infinity,1,K. If H is NIU, all of these B_Y commute, since the commutator of two upper triangular determinant-one matrices is unipotent. Each noncentral B_Y has two distinct rational eigenlines: a repeated eigenvalue would give a nonidentity unipotent directly or after squaring. Therefore all B_Y fix a common second line Z != X. As before Z cannot be 0,infinity,1,K: if 0 or infinity it gives a third fixed point of h(t), while if 1 or K it is moved by T(s) since r !=1. Thus

    f(rZ)/f(Z)=t^2=f(rX)/f(X)

for three distinct rational values r. Cross-multiplication yields

    (rZ-1)(Z-K)(rX-K)(X-1)
      = (rX-1)(X-K)(rZ-K)(Z-1).

This is an identity of degree <=2 in r because it holds for three distinct r. Evaluating r=1/X yields a contradiction: the right side is zero, whereas the left side is (Z/X-1)(Z-K)(1-K)(X-1) !=0.

Consequently H contains a nonidentity unipotent. The verified Wang arithmeticity bridge then gives H=SL_2(Q) under Springer's other hypotheses, but the criterion alone does not assert equality for arbitrary H.

Generalization: if the fixed E_d has r independent rational points, use all combinations with coefficients 1,...,N. Their number is N^r and logarithmic coordinate heights are O(N^2) by the positive-definite canonical-height quadratic form. The same proof works whenever c_A(L)=o(L^(r/4)). No uniform rank r beyond r>=1 is needed or claimed.

More quantitatively, under NIU each color has at most three distinct x^2 values, hence at most 3D points for D the degree of the rational function x^2. This yields c_A(C N^2)^2 >= (N-O(1))/(3D), and monotonicity (take N=floor(sqrt(L/C))) yields c_A(L) >= c L^(1/4) for every sufficiently large L, with c>0. The rank-r argument similarly yields the lower bound c_A(L) >= c' L^(r/4) for every sufficiently large L in that fixed twist. This is a necessary condition, not a growth upper bound from Springer uniqueness.

**Unconditional exponent improvement via Mestre:** choose g with K also avoiding the finitely many values for which the j-invariant is 0 or 1728. The invariant of the above quartic (independent of d) is the nonconstant rational function

    j(K) = 16 (K^2+14K+1)^3 / [K(K-1)^4].

For example this follows from the branch cross ratio ((sqrt(K)-1)/(sqrt(K)+1))^2 and the Legendre j formula. The ratio K=g(0)/g(infinity) is nonconstant rational in the four entries of g on its domain, so the finite exclusions are legitimate by Zariski density. Mestre, *Rang de courbes elliptiques d'invariant donné* (1992), [primary PDF](https://arxiv.org/pdf/alg-geom/9206007), Corollary 1, proves existence of a rank-at-least-two rational elliptic curve with any prescribed rational j. For j different from 0,1728 every rational curve with the same j is a quadratic twist; all twists of E_1 are represented by E_d (the sign choice may replace d by its inverse, the same square class). Therefore one may always arrange r>=2 in the above proof. It follows that the sufficient scalar-growth criterion is actually c_A(L)=o(L^(1/2)), and under NIU the necessary lower bound is c_A(L)>=c L^(1/2) for every sufficiently large L. The rank-one proof above remains elementary in comparison. The stronger high-rank statements for the two special j-invariants do not directly apply to our twists and no further rank is claimed.

For an explicit description of the subgroup property only (not a proposed Springer H), choose an infinite set of primes p_j with log p_j >= exp(j^2). Let A consist of rationals with even p_j-valuations for every j (no other restrictions). Then Q^*/A lies in an infinite direct sum of F_2; indeed it equals that direct sum by prime factorization, so A has infinite index. Its intersection with the units of EVERY cofinite localization also has infinite index, because infinitely many p_j remain. But a rational number of logarithmic height L cannot have nonzero v_p if log p>L, and therefore

    c_A(L) <= 2^(# {j: exp(j^2)<=L})
           <= exp(O(sqrt(log L))) = o(L^epsilon)

for every epsilon>0. This illustrates the strict extension of the previously proved sufficient torus criterion. Selecting a subgroup A with this property is not justified for the actual H.

## 2. Twisted line induction has a scalar-gauge obstruction

Fix a nonzero vector v in Q^2 and X=Q^* Hv, the nonzero vectors on the projective orbit H[v]. Let L=Stab_H(Qv) and lambda:L->Q^* be its eigenmultiplier on v; A=lambda(L) equals {a in Q^*: a v in Hv}. For any multiplicative character psi:Q^*->C^* define the homogeneous-function H-module

    M_psi={F:X->C : F(a x)=psi(a) F(x) for all a,x},
    (h F)(x)=F(h^-1 x).

Evaluation on Hv identifies it with coinduction from the L-character determined by psi o lambda. Explicitly a function F restricts to phi(h)=F(hv) satisfying phi(h l)=psi(lambda(l)) phi(h); conversely such a phi extends by F(a h v)=psi(a) phi(h). The latter is well-defined because a h v=b k v iff k^-1 h in L with lambda(k^-1 h)=b/a.

If psi1/psi2 is trivial on A, the two M modules are canonically H-isomorphic after fixing v, by multiplication by the nonzero H-invariant function

    c(a h v)=(psi1/psi2)(a).

It is well-defined by the same multiplier relation and has homogeneous degree psi1/psi2. Thus infinite scalar-character freedom on Q^*/A cannot create inequivalent H representations via this construction. It creates an invariant gauge.

More precisely suppose H is NIU and L has a noncentral element. Then L is abelian and in a rational eigenbasis it consists of diag(lambda,lambda^-1) for lambda in A; lambda is injective since an element fixing v is unipotent or identity. A contains some a != +-1, so the distinct torus weights remain distinct on A. Let V_n=Sym^n(C^2) with its standard restriction to H. Any H-map j:V_n-> M_psi gives a linear functional ell(w)=j(w)(v) satisfying

    ell(l w)=psi(lambda(l)^-1) ell(w).

Conversely such an ell defines j(w)(a h v)=psi(a) ell(h^-1 w), well-defined and equivariant. The weights of V_n are a^k with k=-n,-n+2,...,n, each of multiplicity one. Hence dim Hom_H(V_n,M_psi)=1 if psi|A=a->a^k for one such k, otherwise zero (the sign convention on k is immaterial because the weight list is symmetric). Under full Springer uniqueness these give the entire finite-dimensional simple socle of M_psi: a nonzero finite-dimensional submodule must contain an irreducible submodule, and these are exactly the allowed V_n.

If L is central, the same computation applies directly to the character parity and multiplicity n+1 rather than one. In particular this induction procedure by itself neither forces a finite index A nor guarantees a finite-dimensional submodule for an exotic character. Nonexistence of a finite-dimensional simple socle in an infinite-dimensional coinduced module is no contradiction. The scalar-gauge obstruction is exact, does not use a density assertion, and holds irrespective of whether the rational orbit is all rational projective points.

## Remaining gap

There is no proof from full symmetric-power uniqueness, strong approximation, or any currently established arithmetic statement that the actual orbit scalar subgroup A has the slow coset-growth property in Section 1, or that it even contains a noncentral scalar. Section 2 explains why simply coinducing from characters of such a subgroup cannot supply the missing argument. The general question remains unresolved.
