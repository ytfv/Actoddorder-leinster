# Frobenius descent
Let n=m p^e, p prime, p not dividing m. Use the normalized integral polynomial and unit-root scaling from valuation-obstruction.md. Its reduction F has support only on digit subindices of n, hence every exponent is divisible by q=p^e. Over the algebraically closed residue field write F=G^q, with G monic of degree m, G(0)=0 and at least one nonzero root. In characteristic p the identity F(x+t)=G(x+t)^q implies D^[qk]F=(D^[k]G)^q. The original shared-root equations reduce to shared-root equations for F, so for 1<=k<m the polynomial G shares a root with D^[k]G. Thus G is a nontrivial degree-m CA polynomial in characteristic p.

Corollary: if degree m is good in characteristic p, degree m p^e is good in characteristic zero. This recovers the known prime-power and twice-prime-power cases. For m=2 and odd p, a monic quadratic sharing a root with its derivative has a double root. For m=1 triviality is immediate.

## Obstruction
In characteristic p, G=x^p(x-1) is nontrivial CA: for 1<=k<p, D^[k]G is either x^p (k=1) or zero; for k=p it is x-1. Thus the reduction test cannot exclude all degrees for every prime. This does not establish a characteristic-zero counterexample. A lift must satisfy the original equations, not merely their reductions.

## Next target
Analyze higher valuation terms of the resultant ideal at nontrivial modular solutions; seek a uniform obstruction to lifting at at least one prime for each degree. The existing literature already uses degree descent, so novelty is not claimed.
Reference: https://arxiv.org/abs/math/0605090
No Lean compilation performed.
