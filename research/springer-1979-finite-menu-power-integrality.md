# Effective finite-menu power integrality obstruction

30 December 2026. This concerns actual symmetric matrices available in the order-four swap branch, and extends to fixed multilinear coefficients of any finite list of rational real-hyperbolic matrices. It does not cover arbitrary alternating products/sums where multiple terms cancel p-adically. It gives a self-contained elementary finite bound, rather than an existence of the desired integral level.

Define s_0(t)=0, s_1(t)=1, s_(n+1)(t)=t s_n(t)−s_(n−1)(t). If t>2 then s_n(t)>0 for n≥1. More generally |t|>2 ensures s_n(t)≠0. Two valuation facts hold for any rational |t|>2.

1. If v_p(t)<0, then v_p(s_n(t))=(n−1)v_p(t) for all n≥1. Induct from the recurrence: the t s_n term has strictly smaller valuation than s_(n−1) because v_p(t)<0.

2. If v_p(t)≥0, there is an effectively computable constant C_(t,p)≥0 such that

       v_p(s_n(t)) ≤ C_(t,p)+v_p(n),  n≥1.

Proof of (2). In the at most quadratic local extension containing a root α of X²−tX+1, normalize valuation by v_p(p)=1. Both roots α,α⁻¹ are integral units (they are algebraic integers locally, product 1). Since |t|>2 over R, α is not a root of unity, independent of the local embedding. Then

       s_n(t)=α^(1−n)(α^(2n)−1)/(α²−1).

There exists a positive integer D with v_p(α^(2D)−1)>1/(p−1), since the finite quotients of the local unit group modulo sufficiently deep powers of its maximal ideal have finite order. E.g. choose D the order of α² in such a quotient. For z with v_p(z−1)>1/(p−1), the binomial theorem gives
       v_p(z^n−1)=v_p(z−1)+v_p(n).
Indeed for p-power exponent the first term p(z−1) has uniquely minimum valuation: for 2≤j<p the binomial coefficient is p-divisible and the j=p term has valuation p v_p(z−1)>1+v_p(z−1). Iterating preserves the strict depth; exponent prime to p uses first term unit coefficient uniquely of minimum valuation. Finally α^(2Dn)−1 is divisible by α^(2n)−1 in the local valuation ring, by the geometric-series factor, so
       v_p(α^(2n)−1) ≤ v_p(α^(2D)−1)+v_p(n).
Subtract the fixed denominator valuation to obtain the required C_(t,p). All constants can be computed using the finite quadratic local extension and explicit D; no infinite search or limit assertion is needed.

## Finite-menu theorem

Fix k≥1 rational real-hyperbolic traces t_1,...,t_k (|t_i|>2), ALL nonintegral, and fix r∈Q* nonzero. Then only finitely many positive integer tuples (n_1,...,n_k) satisfy

       r ∏_{i=1}^k s_(n_i)(t_i) ∈ Z.

Moreover there is an effective bound depending only on the fixed traces and r.

For each j choose a bad prime p_j with v_(p_j)(t_j)<0. Let N=max n_i and take j with n_j=N. Integrality at p_j gives by (1) and (2)

    0 ≤ v_(p_j)(r) − (N−1)|v_(p_j)(t_j)|
        + ∑_{i≠j : v_(p_j)(t_i)≥0} [C_(t_i,p_j)+v_(p_j)(n_i)].

All other nonintegral trace factors contribute nonpositive valuations and have been discarded to give an upper bound. Since |v_(p_j)(t_j)|≥1, and v_p(n_i)≤log₂ N, we conclude

    N ≤ 1+C+(k−1) log₂ N,

where C is the maximum over j of 0 and v_(p_j)(r)+∑_{i≠j integral at p_j} C_(t_i,p_j), a fixed nonnegative real constant. Hence finite. An explicit loose bound is

    N ≤ max(16,(k−1+sqrt(1+C))²),

since log₂ N≤sqrt(N) for N≥16 and the inequality N≤1+C+(k−1)sqrt(N) implies sqrt(N)≤k−1+sqrt(1+C).

The same conclusion holds for integral/nonzero half-integral levels by replacing r with 2r. Negative powers |n_i|≥1 merely introduce signs; zero powers make the corresponding tracefree term zero and are outside the nonzero claim.

## Consequence for the actual order-four branch

Suppose standard rational order-four J belongs to H; transpose closure then gives actual symmetric positive definite matrices h h^T in H. Set A_i= u_i I+X_i with tracefree X_i, t_i=tr(A_i)=2u_i, and A_i ≠I. They have t_i>2. Cayley–Hamilton gives

       (A_i^n)_0 = s_n(t_i) X_i,

where subscript zero denotes the tracefree part. In particular for two distinct noncommuting symmetric directions X_1,X_2, represent them as vectors (d,w) via [[d,w],[w,−d]]; their cross determinant r is nonzero. The cross determinant of the powered directions is r s_(n_1)(t_1) s_(n_2)(t_2). In the difficult branch where H contains NO infinite-order element of integral trace, both t_i are nonintegral. The finite-menu theorem proves that only finitely many independent power pairs can yield the half-integer cross determinant target, and gives explicit finite search bounds. The same applies to any fixed nonzero multilinear functional of finitely many independently powered tracefree directions.

This doesn't imply that there are zero such pairs; if one exists and meets the previously established cross determinant criterion, it supplies the relevant integral trace or unipotent. Nor does it bound moving menus of new directions, varying traces, or polynomial sums where valuations of different monomials cancel. The point is to rule out the idea that arbitrarily large powers of a fixed finite collection alone necessarily create enough positive valuations to overcome their denominator primes. In fact the linear bad-prime losses cannot be uniformly balanced by logarithmic good-prime gains.

No full solution of Springer 19.79 is obtained. 
