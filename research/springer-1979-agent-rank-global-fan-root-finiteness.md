# Finiteness of rational roots on a fixed primitive Farey fan

## Main theorem

Let A,B in SL2(Q) generate a Zariski-dense group; assume A is semisimple of infinite order and every A^k B has infinite order and nonzero trace discriminant (the latter hypotheses hold for a free NIU subgroup). Then **only finitely many integers k can have A^k B a proper power in SL2(Q); moreover all possible root exponents m≥2 for these k form a finite set.**

This holds even with rational denominators and whether A is real elliptic or hyperbolic. It is not a finiteness theorem for all primitive words at once: a fixed Farey fan consists of A^k B in one fixed ordered basis. Primitive words spread through infinitely many such fans.

## 1. Exact rational trace/root equivalence

Write T_0=2,T_1=t,T_{m+1}=tT_m−T_{m−1}, and U_0=1,U_{−1}=0,U_j=tU_{j−1}−U_{j−2}. For g∈SL2(Q) with tr(g)^2≠4, the existence of X∈SL2(Q) satisfying X^m=g is equivalent to existence of rational t with T_m(t)=tr g.

Necessity follows from Cayley-Hamilton. Conversely the discriminant identity tr(g)^2−4=(t²−4)U_{m−1}(t)^2 ensures U_{m−1}(t)≠0. Set

    X=(g+U_{m−2}(t)I)/U_{m−1}(t).

The identities T_m=tU_{m−1}−2U_{m−2} and U_{m−1}²+U_{m−2}²−tU_{m−1}U_{m−2}=1 give tr X=t and det X=1. Cayley-Hamilton then gives X^m=g. Equivalently the eigenvalue of g must have an mth root in its global quadratic norm-one torus. This is exact rational solvability, not merely local solvability.

## 2. Reduction to one power sum, fixed root exponent

Diagonalize A over its quadratic splitting field K (possibly Q), with eigenvalues lambda,lambda^-1, and write B in that basis with diagonal entries alpha,beta. Then

    f_k=tr(A^k B)=alpha lambda^k+beta lambda^(-k).
    alpha beta=1−Delta/(tr(A)^2−4), Delta=tr[A,B]−2.

The second identity follows by expanding the commutator: Delta=−(lambda−lambda^-1)^2 times the product of the offdiagonal entries of B. In particular alpha beta !=1 by Zariski density. The eigenvalue lambda is not a root of unity. Choose a finite set S of places of K containing all archimedean places and enough nonarchimedean places that alpha,beta and lambda,lambda^-1 are S-integral, along with inverses of the nonzero coefficients if needed.

For every fixed m≥2, if t∈Q satisfies T_m(t)=f_k, monicity implies t is S-integral. Suppose alpha beta !=0. The S-integral pair

    t, Y=alpha lambda^k−beta lambda^(-k)

satisfies

    Y²=T_m(t)²−4 alpha beta.

This polynomial of degree 2m is squarefree: a repeated zero would be a critical point of T_m with value ±2 sqrt(alpha beta), and every critical value of T_m is ±2 (or follows from T_m'=mU_{m−1}). Since alpha beta is neither 0 nor 1, repeated zeros are impossible. The hyperelliptic curve has genus m−1≥1. Siegel's theorem on S-integral points over a fixed number field gives only finitely many (t,Y) for this fixed m. Each determines lambda^k=(T_m(t)+Y)/(2alpha), hence a unique k.

If alpha beta=0, exactly one coefficient is nonzero under the infinite-order hypothesis (both zero would give f_k=0 identically). Then all f_k are S-units after enlarging S. Pass to the finite splitting field of T_m and enlarge S to make the distinct roots S-integral. Since T_m(t) is an S-unit and is a product of distinct S-integral linear factors, all those factors are S-units. Two of them differ by a fixed nonzero constant, so the S-unit equation theorem gives only finitely many t. Again lambda has infinite order so finitely many k.

Thus it remains to bound m uniformly as k varies.

## 3. Uniform root-exponent bound for real-hyperbolic A, nonzero alpha beta

Assume |tr A|>2; write L=|lambda|>1 at the real embedding and first let k tend to +infinity. The negative tail is identical after exchanging alpha,beta and replacing lambda by lambda^-1. Eventually

    |f_k|=a L^k+b L^(-k), a=|alpha|>0, b=sign(alpha) beta,
    ab=alpha beta !=1.

For T_m(t)=f_k, put mu>1 the larger absolute eigenvalue corresponding to |t|>2. Then mu^m+mu^(-m)=|f_k|. As k→infinity,

    mu^m=a L^k(1+O(L^(-2k))),
    Lambda=m log mu−k log L−log a=O(L^(-2k)).

Lambda is nonzero: if mu^m=a L^k exactly, equality of inverse terms gives b=a^-1, contradicting ab!=1.

Write h for absolute logarithmic height. Since h(f_k) << k and mu^m is a root of X²−|f_k|X+1, we have

    h(mu) << k/m.

This follows also directly from the archimedean estimate |mu^m|≤|f_k|+1 in embeddings where |mu^m|>1, and the ultrametric equality at the nonarchimedean places. The degree of every mu is at most 2, so the compositum Q(lambda,mu) has degree at most 4. Also log mu ~ k/m, and a uniform positive lower bound on non-torsion heights of degree≤2 follows by Northcott's theorem. Thus k/m is bounded below by a positive constant.

Use the **normalized coefficient** version of Matveev's linear-forms theorem, not the frequently quoted weaker version with B=max(k,m). Source: E. M. Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II*, Izv. Math. 64 (2000), 1217–1269, https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=314&wshow=paper , Theorem 2.2 / Corollary 2.3, with B=max(1,max_j |b_j|A_j/A_n); the theorem permits dependent logarithms with the stated positive lower bound on height parameters. At fixed degree and fixed number of terms, its bound is

    −log |Lambda| << A_1 ... A_n log(C B),
    A_j ≥ max(D h(gamma_j), |log gamma_j|, 0.16).

Choose the fixed logarithms of a and L first (omit a if it is 1), and the variable logarithm of mu last. Choose A_n proportional to k/m, with the constant covering its height and log. Then B << m since the coefficient of L is k and k/A_n << m. The exponentially small Lambda and Matveev give

    c k ≤ −log|Lambda| << (k/m) log(Cm).

Hence m << log(Cm), bounding m uniformly. This is a genuine use of the normalized bound; the weaker B=max(k,m) alone would only give m << log k.

## 4. Uniform root-exponent bound for nonarchimedean-hyperbolic A

If the infinite-order A is not real-hyperbolic, there exists a rational prime p at which |tr A|_p>1; otherwise its rational trace would be one of −2,−1,0,1,2, forcing finite order or nontrivial unipotence. The latter is excluded by the trace-discriminant hypothesis for A (here assumed semisimple; if A were nontrivial unipotent this section does not apply). In the intended NIU case A is automatically semisimple. More generally the theorem assumes A semisimple infinite-order.

At such p choose the eigenvalue lambda with |lambda|_p>1. It lies in Q_p: the polynomial X²−tr(A)X+1 has a unique root of negative valuation (by the valuation form of Hensel or the convergent square root near 1). Its other root equals lambda^-1. Likewise for sufficiently large positive k the value f_k is nonintegral, provided alpha!=0, and the negative-valuation eigenvalue mu associated with rational t lies in Q_p and satisfies mu^m+mu^-m=f_k.

Assume alpha beta!=0 (the zero case is handled below). Define integers

    a=−v_p(lambda)>0, b=−v_p(mu)>0, c=−v_p(alpha).

The dominating terms in the two power sums imply

    m b=a k+c,
    R=mu^m/(alpha lambda^k)=1+O_p(p^(-2ak+O(1))).

More explicitly, the valuation of R−1 is at least 2ak−O(1) on subtracting the two exact reciprocal terms and dividing by alpha lambda^k. Also R!=1 since equality would force alpha beta=1.

**Eliminate the large exponent k from the p-adic logarithmic form.** The two algebraic numbers

    theta=mu^a/lambda^b,   eta=alpha^a/lambda^c

are p-adic units (their valuations vanish), and satisfy

    theta^m/eta=R^a.

For sufficiently large k, R lies closer to 1 than every nontrivial a-th root of unity in Q_p, so R^a!=1. We get

    v_p(theta^m/eta−1) ≥ 2ak−O(1).
    h(theta) ≤ a h(mu)+b h(lambda) << k/m.

The last estimate uses h(mu)<<k/m as in the real case and b=(ak+c)/m. The degree of Q(lambda,mu) is at most 4 and eta is fixed. By a standard p-adic logarithmic form bound of Kunrui Yu for two units, at fixed p and bounded degree,

    v_p(theta^m eta^-1−1) << max(1,h(theta)) max(1,h(eta)) log(Cm).

For example see K. Yu, *p-adic logarithmic forms and group varieties II*, Acta Arith. 89 (1999), https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf (bound for valuations of products of powers minus 1). The elementary one-unit/LTE case eta=1 obeys the same weaker estimate; if theta is torsion, large k is impossible since a finite set of ratios cannot converge to 1 without equality.

Here m ≤ ak+c since b is a positive integer, so max(1,h(theta)) << k/m. Combining with the lower bound yields m << log(Cm), exactly as before. This argument avoids any need for a normalized-coefficient refinement of Yu: the valuation identity eliminated k from the exponents in advance. The negative-k tail exchanges alpha,beta.

## 5. Exceptional monomial power sum alpha beta=0

In this case f_k is a fixed S-unit times a power of lambda. As f_k is rational, enlarge a finite set of rational primes S0 so that all f_k are rational S0-units. If t=a/b in lowest terms, b>0, and T_m(t)=f_k, then b has support in S0: at any p dividing b the monic Chebyshev polynomial has valuation m v_p(t). Write P,Q for roots of X²−aX+b², so P+Q=a,PQ=b² are coprime nonzero integers and P/Q is not a root of unity (otherwise A^k B has finite order or repeated eigenvalues, excluded). If a=0 the trace corresponds to torsion and is excluded. This is a Lucas pair. Its standard sequence L_j=(P^j−Q^j)/(P−Q) obeys

    L_{2m}=L_m(P^m+Q^m),   P^m+Q^m=b^m T_m(a/b).

By the primitive divisor theorem of Bilu–Hanrot–Voutier, every Lucas term L_j for j>30 has a primitive prime divisor. Source: Y. Bilu, G. Hanrot, P. M. Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. Reine Angew. Math. 539 (2001), 75–122. For j=2m this divisor must divide P^m+Q^m but not L_m, and does not divide the discriminant. It also cannot divide b: if p|b then L_j≡a^(j−1) mod p. In a residue splitting field the ratio of roots has exact order 2m, hence 2m divides p−1 or p+1 (exclude p=2 for j>30). Thus p≥2m−1.

But P^m+Q^m is an integer supported on S0, because both b and f_k are S0-units. Therefore m is bounded by max(15,(1+max S0)/2). With the fixed-exponent S-unit theorem in Section 2, this proves finiteness also in this exceptional case.

## 6. Scope and further limitation

For the finitely many small k outside our asymptotic estimates, each non-torsion semisimple matrix has only finitely many rational proper roots and root exponents: either apply h(mu^m)=m h(mu) and the positive minimum of degree≤2 non-torsion heights, or use its quadratic norm-one torus and valuations/unit lattice. Combining all cases gives the stated theorem for semisimple infinite-order A and all-word NIU fan.

This is global exact rational arithmetic, unlike modular primitive trace density. It rules out an infinite supply of root targets in one fixed fan, even when that fan contains p-adically dense parabolic approximations. But an arbitrary Nielsen/root chain can move to new bases and thus new fans without restriction. The constants depend on the pair and may grow. Neither a uniform bound over the whole primitive orbit nor a proof of chain termination follows.

Literature searches found fixed-polynomial recurrence-value theorems (including Corvaja–Zannier and the older polynomial-values-in-linear-recurrences literature), but no located result giving simultaneous all-fan or all-slope Chebyshev-power finiteness for generalized rational Markoff surfaces. No global claim beyond the fixed-fan theorem is made.
