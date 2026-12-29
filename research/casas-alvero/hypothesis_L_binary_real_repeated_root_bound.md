# Arbitrary binary higher-word large real repeated-root exclusion

**Proved all degrees; sharp use of descent prefix probabilities.** Let f=X^n+sum_{j=1}^{n-2} binom(n,j)b_j X^(n-j)+B X be the normalized monic integral polynomial from an arbitrary binary higher-derivative word, roots0,1. Allow centroid0 or1 (so b1=0 or -1). Let T be support of b_j, nonzero b_j exactly signed descent counts: b_j=(-1)^(#(T intersection [1,j])) beta_j(T intersection [1,j-1]) by triangular recurrence and inclusion-exclusion. Endpoint roots simple. Claim every repeated real root v lies strictly in (-(n-2), n-1).

Indeed v!=0. Subtract vf'(v) from f(v) and divide by -(n-1)v^n:
```
sum_{j=0}^{n-2} [(n-j-1)/(n-1)] binom(n,j)b_j v^(-j)=0.
```
For v>=n-1, signs of selected nonzero b_j alternate from negative, with initial b0=1. Their absolute normalized terms are
```
M_j=[(n-j-1)/(n-1)] (n)_j / v^j * P_j,
P_j=beta_j(T intersection [1,j-1])/j!
```
where beta_j counts permutations with the exact designated descent set, and (n)_j is falling factorial. P_j is nonincreasing in j: the first j entries of a uniform permutation of a larger set have uniform relative order, and requiring the longer descent pattern implies the prefix pattern. The numerical prefactor at j=1 equals n(n-2)/((n-1)v) <= n(n-2)/(n-1)^2<1; every later successive ratio <=(n-j)/v<=1, in fact strictly decreasing due to linear prefactor. Thus along selected indices the normalized magnitudes strictly decrease starting from 1. The alternating finite sum is positive (group first two terms and subsequent pairs), contradiction. Reflect f to (-1)^n f(1-X), another binary higher word with swapped anchors, to exclude v<=-(n-2).

## n=p+1 application
Normalize centroid0 (so b1=0), p prime. Reduction fbar=X(X-1)^p, since proper intermediate binomial coefficients vanish modp and f(1)=0 fixes B=-1 modp. A repeated algebraic integer must reduce to1 since root0 simple modp. If repeated root rational it is integral and congruent1 modp, hence either1 or >=n or <=-(n-2). All impossible by endpoint simplicity and above theorem. Thus **no rational repeated root in every binary higher word of degree p+1**, irrespective of switches.

Stronger conditional Newton contraction: for p>=11, let r be the least Taylor index i in 1..p-1 with v_p H_i f(1)=1 (set r=p if none). For i>=2, H_i f(1)=binom(n,i) P_{T intersection [1,n-i-1]}(n-i), where P is signed descent count, with value0 if n-i is a prescribed center1 index. H_1=n P_T(n-1)-P_T(n), val>=1; H_p=n a unit. If r<(p+1)/2 then Newton segment (r,1) to (p,0) lies below earlier indices i>=1 (their valuation >=2, extended line <2) and all intermediate indices (val>=1). Segment contains p-r roots, all simple by slope denominator p-r and inertia count. Central cluster includes exact simple root1 and only r roots counting multiplicity. Every conjugate of any repeated factor reduces to1, so 2 deg H<=r-1. In particular r<=2 excludes repeated factors outright, and r<=4 forces degree1, excluded by rational-root bound. Cannot assert this segment when r>=(p+1)/2 without actual Newton polygon comparison. These are restricted exclusions, not uniform squarefreeness or full Hypothesis L.
