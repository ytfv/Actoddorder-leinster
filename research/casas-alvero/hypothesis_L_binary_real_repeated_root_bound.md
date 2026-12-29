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


## Hostile and stronger near-prime branches
Specialist exact degree20 T={2,5,6,11,12,13,14,15,16,17}, P_T(20)=27878110260, n|B, f'(1)=34304357120 has v19=2; Taylor orders1..18 valuations [2,2,infinity,infinity,infinity,infinity,infinity,infinity,infinity,1,2,1,1,infinity,infinity,1,1,infinity], a19=20 unit. Thus r=10=(p+1)/2, invalidates any universal r<=4 assertion even under n|B. Newton segment (1,2),(10,1),(19,0), slope1/9, residual Z²+4Z+4=(Z+2)² mod19. A genuinely repeated residual, not an actual repeated root. n20 exact r histogram for 10240 n|B words: r1 9720,r2 237,r3 129,r4 57,r5 36,r6 23,r7 16,r8 14,r9 2,r10 6. n24 p23 histogram 38200,748,505,249,109,49,44,31,1 for r1..9.

If r<(p+1)/2 and all Taylor a_i at1 for 2<=i<r vanish, there are exactly two binomial Newton faces (1,v(a1)) to (r,1) to (p,0), ordered strictly, denominators prime to p, residuals separable. All nonendpoint roots simple, exclusion.

At r=5 with p>=11, hypothetical monic quadratic repeated factor consumes four central roots other than exact simple1. In Y=X-1, H=Y²+A Y+B with p|A,B, P=Y H² R, where R(0) has valuation1 (outer p-5 roots slope1/(p-5), remaining outside root0 unit). Thus v_p P'(1)=2v_p(B)+1 odd>=3; even value excludes. If v_p B=1, coefficient expansion H²R gives a1 val3,a3 val2,a5 val1, a2 val>=3,a4 val>=2 (for p odd and R_j val>=1 at j<p-5) and normalized relation (a3/p²)²=4(a1/p³)(a5/p) modp. Earlier exact r5 audit n20: 36 integral patterns,33 have derivative val2; remaining3 val3 have a3=0, all excluded independently by these conditions. More generally r=2s+1 and repeated factor degree s filling central cluster requires v_p(a1)=2v_p(H(1))+1; if v_p(H(1))=1 then center H Eisenstein, central residual square forces a_(s+1) valuation2 at odd p. These constraints do not exclude every r>=6.
