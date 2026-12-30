# Exact cross-prime obstruction for opposite torus powers in the rational odd-relator core

Dec 30 2026. A uniform, all-exponent trace integrality theorem in the actual K0, and a product bound allowing arbitrarily many independent powers. This does not classify general words of K0 or K, prove K's NIU status, or solve the full Springer conjecture.

Put x=216, a=(x−x⁻¹)⁻¹=216/46655, b=1+a². Use t=diag(x⁻¹,x)=d³ and R=AB=[[1,a],[a,b]]. Both belong to the actual cocompact NIU rational core K0. Their traces are T=x+x⁻¹ and S=2+a².

For a determinant-one matrix with trace c, use the integer-polynomial Lucas functions P_k(c) defined by P_0=0,P_1=1,P_{k+1}=cP_k−P_{k−1}, and P_{−k}=−P_k. For distinct eigenvalues λ,λ⁻¹ this equals (λ^k−λ^−k)/(λ−λ⁻¹). Cayley–Hamilton gives the off-diagonal entries of the kth power as P_k(c) times those of the matrix. None of the P_k(T), P_k(S) with k≠0 vanish since t,R are real hyperbolic.

## 1. Exact reciprocal valuation regimes

For p=2,3 we have v_p(x)=v_p(a)=3. Since T has p-valuation −3, the expanding eigenvalue x⁻¹ dominates each numerator, yielding

  v_p(P_n(T))=−3(|n|−1), n≠0.

The eigenvalues of R are μ,μ⁻¹ with μ=1+a²/2+a sqrt(1+a²/4), choosing the square root in Q_p congruent to 1 near 1. It exists: at 2 the radicand is 1 mod16 and has a square root in Z₂ (any 2-adic unit 1 mod8 is square), and at 3 it is 1 mod3 and Hensel applies. The a²/2 term has valuation strictly larger than 3, while a sqrt(1+a²/4) has valuation 3. Thus v_p(μ−1)=3, μ is a unit. The elementary lifting exponent equality gives

  v_p(P_m(S))=v_p(μ^(2m)−1)−v_p(μ²−1)=v_p(m), m≠0.

For odd p this follows by binomial expansion on 1+pZ_p, and for p=2 on 1+4Z₂, both hypotheses met. The inversion symmetry covers negative m.

Now q=31,43. Since x²−1=46655 has both primes exactly to first power, x is a q-unit and v_q(x²−1)=1. Hence

  v_q(P_n(T))=v_q(n), n≠0

by the same odd-prime lifting exponent equality. Also v_q(a)=−1 so v_q(S)=−2. In general if c has negative valuation and k≥1, P_k(c) has valuation (k−1)v(c): the monic highest degree term of P_k has strictly smaller valuation than all lower terms, because its coefficients are integers. Thus

  v_q(P_m(S))=−2(|m|−1), m≠0.

These are reciprocal hyperbolic/compact regimes with exact valuations, valid for all powers, without any bounded-word or approximation hypothesis.

## 2. Every cross commutator with integral trace is one of the known torsion cases

For any n,m nonzero integers, direct multiplication of a diagonal conjugate of Y=R^m by Y⁻¹ gives

  tr([t^n,R^m])=2−(x^n−x⁻n)² Y12 Y21
               =2−(P_n(T)P_m(S))²,

since Y12=Y21=a P_m(S) and a(x−x⁻¹)=1.

If this rational trace is integral, then the rational product P_n(T)P_m(S) itself is integer (its square is integer). At both p=2,3 the exact valuation yields v_p(m)≥3(|n|−1), hence

  |m|≥6^(3(|n|−1)).

At both q=31,43 one has v_q(n)≥2(|m|−1), hence

  |n|≥1333^(2(|m|−1)).

If either absolute index equals 1, the other must equal 1 by the opposite condition. For both indices ≥2 the first inequality implies |m|>|n|, the second implies |n|>|m|. Contradiction. Thus integral trace occurs exactly at |n|=|m|=1, and its value is 1, so determinant-one lift has finite order 6 and projective order 3. Every other cross commutator has a trace pole at at least one of {2,3,31,43}. This proves those commutators cannot belong to any subgroup whose projection is relatively compact simultaneously at all four of these places. They also cannot be unipotent or scalar (in fact from the nonzero Lucas product and trace formula alone trace 2 is excluded; trace −2 would have integral trace, already classified).

## 3. Arbitrarily many factors: bounded *total excess*, independent of factor count

Let r∈Q* be fixed, and take any finite lists of nonzero integers n_i,m_j, of arbitrary cardinalities. Define

  N=Σ_i(|n_i|−1), M=Σ_j(|m_j|−1).

If r·∏_i P_{n_i}(T)∏_j P_{m_j}(S) is integral, the valuation formulas imply for p=2,3 and q=31,43
  3N ≤ v_p(r)+Σ_j v_p(m_j) ≤ v_p(r)+M,
  2M ≤ v_q(r)+Σ_i v_q(n_i) ≤ v_q(r)+N,
since v_ell(k)≤|k|−1 for each nonzero integer k and any prime ell. Combining the two linear inequalities yields exact bounds

  5N ≤ 2v_p(r)+v_q(r),
  5M ≤ v_p(r)+3v_q(r).

One can take the tightest among the four choices of (p,q). In particular when r=1, every index in both lists has absolute value 1, regardless of the total number of factors. Even for a fixed arbitrary multiplier r, the sum of all nontrivial exponent excesses in an integral product is uniformly bounded, not only individual exponent bounds for a fixed list length. If the displayed upper bounds are negative, no such integral product exists. The same applies to a rational expression 2−(r·product)² required to be integral.

This only constrains products of the indicated opposite-torus Lucas coefficients, not arbitrary sums of them, nor general noncommuting mixed words. In particular no argument here shows all infinite-order words of K0 have trace poles, or that its purely finite-place joint projection is discrete. K's all-word NIU and the actual global H cusp/Greenberg–Shalom gap remain unresolved.
