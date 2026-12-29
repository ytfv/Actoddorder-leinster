# Two-switch Hypothesis L restrictions (06:23 UTC)
Direct characteristic-zero leading-obstruction route, no assumption of full CA. The full two-switch/arbitrary-word case remains open.

For top degrees h=1..q=n−2, centers a,b,a with nonempty blocks. Normalize a=0,b=1. Let m=n−ν, k=n−μ with 2≤k<m≤n−2, d=n−m≥2. In derivative-order notation f^(j)(0)=0 for 2≤j≤k and m+1≤j≤n−1; f^(j)(1)=0 for k+1≤j≤m. Thus
f=X^n+Σ_{j=k+1}^m a_j X^j+c X,
a_j=−Σ_{h=j}^m C(n,h)C(h,j)(−1)^(h−j)
=(−1)^(m−j+1) K C(m,j)/(n−j),
K=(n−m)C(n,m), c=−1−Σ a_j integer.
The triangular recurrence or integral of truncated binomial gives c≠0. A repeated root v≠0 is algebraic integer and satisfies
R(v)=0, R(X)=Σ_{j=k+1}^m (−1)^(m−j) C(m,j)X^(j−1)−η,
η=(n−1)c/K,
since n f−X f'=−K X R.
R monic, all nonconstant coefficients integers. Therefore η must be rational algebraic integer, i.e. η∈Z. This excludes every two-switch word except explicit integer divisibility exceptions. E.g. p>m dividing n−j0 for j0≤k,j0≠1 gives a unique negative valuation term in η by expressing c as truncated complementary sum, excluding. Exact word enumeration shows integer exceptions exist, so do not claim universal.

## New unconditional family m=p^a, k<d<p
Here p odd, a≥1, m=p^a prime power, d=n−m with 2≤k<d<p. Then K=d C(n,m)≡d modp. For j in k+1..m, only j=d and j=m have a_j nonzero modp, both ≡−1. Proof: j=m direct; j=d, C(m,d)/m=C(m−1,d−1)/d≡(−1)^(d−1)/d and sign (−1)^(m−d+1)=(-1)^d. Otherwise v_p C(m,j)=a−v_p j; if j≡d modp,j≠d then denominator n−j has val<a, numerator val a; if p|j denominator unit; otherwise denominator unit. Thus f̄=X^(m+d)−X^m−X^d+X (c≡1).
Any repeated root v is algebraic integer; R(v)=0 and η=(n−1)c/K≡λ=(d−1)/d unit. R̄=X^(m−1)−λ, so v̄ nonzero and v̄^m=λ v̄. Substituting into f̄ and dividing by v̄ yields F(v̄)=(d−1)v̄^d−d v̄^(d−1)+1=0.
Since m=p^a, taking Frobenius repeatedly gives F(λ^j v̄)=0 for all j≥0 (λ fixed in Fp). Therefore
(d−1)v̄^d(λ^d)^j−d v̄^(d−1)(λ^(d−1))^j+1=0 for every j.
The two characters λ^d,λ^(d−1) are distinct because λ≠1. If both differ from1, Vandermonde on j=0,1,2 forces all coefficients zero, impossible. If one equals1, subtract equations at j0,1 to force the remaining nonconstant character coefficient zero, impossible. Thus no repeated root. This verifies Hypothesis L for the indicated infinite two-switch family, with no exceptional prime in p>d. All algebraic steps independently checked. General two-switch remains open.
