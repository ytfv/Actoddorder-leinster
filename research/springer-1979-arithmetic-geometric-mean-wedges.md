# Scale-invariant arithmetic Vandermonde lower bound

30 Dec 2026. This strengthens the prime-power determinant diversity note 85c2b046 from a single-prime collision to a global geometric-mean obstruction. It gives a sufficient condition for a split semisimple element or a nonidentity unipotent in the actual H, without already assuming a split element. It does not show that the needed families exist.

## 1. Intrinsic pair denominator-free size

Let x_1,...,x_m be pairwise distinct elements of P¹(Q), represented by nonzero rational vectors v_i. At a prime q write c_q(v)=min(v_q(v_1),v_q(v_2)), with v_q(0)=+∞. For i≠j define

    e_q(i,j)=v_q(det(v_i,v_j))−c_q(v_i)−c_q(v_j).

It is a nonnegative integer, unchanged by ANY nonzero rational individual rescaling of v_i and v_j. Only finitely many e_q are nonzero. For any finite prime set S define N_S(i,j)=∏_{q∉S} q^{e_q(i,j)}. Equivalently choose primitive integer coordinate representatives w_i of each rational line; N_S(i,j) is the positive prime-to-S part of |det(w_i,w_j)|. This is an intrinsic measure of the pair, not the numerator after an arbitrary scaling that could conceal common coordinate factors. If using an SL₂(Z[1/S])-orbit of a vector primitive at every q∉S then it is precisely the prime-to-S numerator of its actual wedge.

**Theorem.** For each fixed finite S there exists c_S>0 such that every family of m≥2 distinct rational projective lines obeys

    (∏_{i<j} N_S(i,j))^(1/binom(m,2)) ≥ c_S m.

The linear order is sharp: take primitive vectors (1,i), i=1,...,m; all N_S(i,j)≤j−i≤m−1. In fact for S empty the geometric mean in this example is asymptotic to e^(−3/2)m by a Riemann sum.

## 2. Proof

At prime q, primitive representatives are congruent in P¹(F_q) iff q divides their determinant. There are M=q+1 fiber classes. If the fiber sizes are n_1,...,n_M, then

    ∑_{i<j} e_q(i,j) ≥ ∑_{a=1}^M binom(n_a,2)
      = (∑_a n_a²−m)/2 ≥ (m²/(q+1)−m)/2.

Use only q≤m−1 outside S so the bound is nonnegative. Taking logarithms of the product of N_S and dividing by binom(m,2) gives

    average_{i<j} log N_S(i,j)
    ≥ (m/(m−1)) ∑_{q≤m−1,q∉S} log(q)/(q+1)
       − (1/(m−1)) ∑_{q≤m−1,q∉S} log(q).

For completeness, the elementary prime-sum bounds used here are θ(X)=∑_{q≤X}log q=O(X) and ∑_{q≤X} log(q)/q=log X+O(1). The first follows from the fact that each prime in (n,2n] divides binom(2n,n)≤4^n, summing dyadically. For integer n≥2, the exponent formula for n! gives
    log n! = ∑_{q≤n} log q · ∑_{r≥1} floor(n/q^r)
            = n∑_{q≤n} log(q)/q + O(n).
Indeed the first-floor error is bounded by θ(n)=O(n); all higher powers contribute at most n∑_{q} log(q)/(q(q−1))=O(n). Integral comparison for ∑ log j gives log n!=n log n+O(n). Divide by n. Replacing denominators q by q+1 changes a convergent sum O(∑ log q/q²)=O(1). Omitting S subtracts at most the fixed constant ∑_{q∈S} log(q)/(q+1). Thus the displayed average is at least log m−O_S(1); exponentiate. Small m are absorbed by reducing c_S.

One could sharpen the finite-m bound by adding projective classes modulo q^r (exact formula from 85c2b046), but the first levels suffice for the stated sharp order.

## 3. Actual H witness criteria, without external shears

Take any rational nonzero v and pairwise projectively different actual h_i∈H, with m≥2. If for some fixed S the intrinsic N_S(i,j) of rays h_i v fail the geometric-mean bound when all determinants are nonzero, then some two rays coincide. For example a sequence of families m→∞ with all nonzero wedges and average log N_S(i,j)=o(log m), or ≤(1−ε)log m for fixed ε>0, is impossible. Here the average is only evaluated on a candidate family with every wedge nonzero; zero wedges are already the desired collisions.

If h_i v and h_j v lie on the same line, g=h_j⁻¹h_i is nonscalar and has a rational invariant line. Its eigenvalues are rational λ,λ⁻¹. If λ=±1 then g or g² is a nonidentity trace-two element (g²≠I for a nonscalar repeated-eigenvalue matrix in characteristic zero). Otherwise g is a noncentral rational split regular semisimple element. Thus the geometric-mean condition first forces either the whole trace-two target or the preliminary split element, which earlier collision tests had assumed.

Once a split regular d∈H exists let P be its unordered eigenline pair, and choose h_i with pairwise distinct h_i P. A collision at a chosen endpoint v of P then puts two conjugates of d in a common rational triangular subgroup, but their second lines differ. Their commutator is a nonidentity unipotent. So a sequence with sublinear prime-to-S geometric mean for these genuine orbit pairs would directly close the final U gap.

Finite-stage character pinning does not currently bound the pair geometric mean; density permits arbitrarily large prime numerators even for very small real determinants. Consequently this condition is not proved for actual H. It is a rigorous arithmetic strengthening, invariant under arbitrary rational vector scaling, not a proof or counterexample to Problem 19.79.
