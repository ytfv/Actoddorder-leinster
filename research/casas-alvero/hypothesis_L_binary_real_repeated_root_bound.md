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


## Stronger unconditional near-prime subclass: v_p(f'(1))<=2
For n=p+1, p odd prime (centroid normalized to0), fbar=X(X-1)^p. As proved above, f'(1) valuation1 gives a primitive height-one Newton face (1,1) to (p,0), all nonendpoint cluster roots simple. Suppose valuation2. Newton polygon at1 starts (1,2), ends (p,0), every intermediate coefficient has valuation >=1 (or infinity). If any height-one point lies strictly below this chord, i<(p+1)/2, two height-one faces give only simple roots, by inertia/primitive slopes. If none, a single height-two face runs from (1,2) to (p,0), possible intermediate height-one point only at i=(p+1)/2. Even if its residual quadratic has repeated root, every root on this face has valuation 2/(p-1), so ramification index divisible by d=(p-1)/2. A repeated global monic irreducible integral factor H must have degree>=d. The simple roots 0,1 leave only p-1 other roots counting multiplicity; consequently deg H=d and **f=X(X-1)H²**. But coefficient of X^(n-1) is 2 h_(d-1)-1, odd, whereas binary centroid at0 or1 forces 0 or -n, both even. Contradiction. Thus all binary words in n=p+1 with valuation <=2 are squarefree, including the explicit hostile r10 example above. No residual discriminant hypothesis needed. More generally any even-n binary higher word has aggregate square-factor degree at most (n-4)/2 by exactly this parity argument. Valuation>=3 not universally closed.


## Complex repeated-root radius, centroid-zero binary words
**Every repeated root v of a centroid-zero binary higher word satisfies |v|<10n/9.** Use repeated-root equation above, b1=0. Its normalized nonconstant magnitudes are at most (n/|v|)^j |b_j|/j!, since (n)_j<=n^j and prefactor <=1. For a fixed descent pattern of length j positions, partition positions into disjoint consecutive blocks of 6 plus remainder s. Relative orders of independent disjoint position blocks are independent uniform permutations, and specified full descents imply all internal block descents. Thus |b_j|/j! <= c_6^floor(j/6) c_s. Here c_l=max exact descent-set count in S_l normalized by l!, l=0..6; exact values [1,1,1/2,1/3,5/24,16/120,61/720] follow by elementary inclusion-exclusion recurrence over at most32 words (script below). If |v|>=10n/9 set r=9/10. Absolute sum of terms j>=2 bounded by
```
(sum_{s=0}^5 c_s r^s)/(1-c_6 r^6) - 1 - r < 1
```
(the exact rational inequality gives approximately0.9937083). Hence the constant1 cannot be canceled, contradiction. This sharpens previous complex bound 1.3n and works independent of switches; not full squarefreeness. Exact finite block certificate:
```python
from math import comb,factorial
from fractions import Fraction as F
M=[1]
for n in range(1,7):
    vals=[]
    for mask in range(1<<(n-1)):
        b={0:1}
        for j in range(1,n):
            if mask>>(j-1)&1: b[j]=-sum(comb(j,i)*v for i,v in b.items())
        vals.append(abs(sum(comb(n,i)*v for i,v in b.items())))
    M.append(max(vals))
assert M==[1,1,1,2,5,16,61]
r=F(9,10); c=[F(v,factorial(i)) for i,v in enumerate(M)]
assert sum(c[i]*r**i for i in range(6))/(1-c[6]*r**6)-1-r<1
```
The bounds apply to all conjugates of a repeated integral factor, contracting allowable traces/norms. This improves coefficient height bounds in near-prime Hensel candidate searches, not an unconditional proof of CA.


## General Newton shape and weighted Taylor-projection tests
For n=p+1, if the lower Newton polygon of f(1+Y)/Y in its central residue cluster consists of a single edge (0,v) to (p−1,0) with gcd(v,p−1)<=2, squarefree: primitive slope denominator p−1 (or half) makes any repeated factor impossible by inertia count or full square-factor parity argument. Covers unbounded v for that shape. More generally f=X(X−1)H^t (t>=2, H monic integral) impossible whenever initial centroid0, because X^(n−1) coefficient t h−1 cannot vanish. For arbitrary later valuations, mixed repeated/simple subfaces remain.

Example hostile v=3 at n30,p29, support T={3,5,6,7,8,11,12,17,18,19,21,22,23,24,26,28}, integral P, inner Newton face (1,3) to (5,1) residual [21,16,21] has discriminant0 mod29. Full central repeated H quadratic H(Y)=Y²+p alpha Y+p beta forces normalized low Taylor coefficients (A1..A6)=[a1/p³,a2/p³,a3/p²,a4/p²,a5/p,a6/p], with A3²=4A1A5 and A2=B A4−B² A6 (B=A3/(2A5)) modp, from matching H² times outer factor with coefficient valuations>=1. This hostile passes both, A=[21,0,16,0,21,0]. A4=A6=0 forces alpha=0 modp, and repeated-root radius bounds force alpha=0 exactly (|p alpha|<2(10n/9+1)<p²). Thus H=Y²+p beta, beta unit. The hostile is nevertheless excluded by the exact weighted projection below.

For any repeated monic factor H(Y)=Y^d+p beta, beta a p-unit, write f(1+Y)=sum_{j=0}^{d−1} Y^j P_j(Y^d). Polynomial ring is free over Q[Z] (Z=Y^d) on basis 1,Y,...,Y^(d−1), so H² divisibility implies (Z+p beta)² divides every P_j. Rescale Z=p U and divide each nonzero P_j(pU) by its own p-adic content. Since (U+beta)² monic integral, monic division gives an integral quotient; reduced normalized projection divisible by (U+beta_bar)². Therefore unique minimum of weighted valuations v_p(a_{j+kd})+k in ANY nonzero projection excludes H (a lone monomial cannot vanish at nonzero beta). Two minimum terms whose exponent gap prime to p also give squarefree residual at nonzero beta. Applies arbitrary d and all degrees/words when such sparse repeated factor is forced. Hostile n30 even projection unique minimum6 at a10 (residue17), odd projection min3 at a1,a3,a5 with residual [21,16,21]. Thus no H despite original double Newton residual.

If quadratic H=Y²+p alpha Y+p beta, p odd, center Y by p alpha/2; it becomes Z²+p(beta−p alpha²/4), unit factor. Shifted Taylor coefficients p-integral and same projection criterion applies. For real symmetric H, also each parity polynomial E(U)=sum a_(2j)U^j, O(U)=sum a_(2j+1)U^j is divisible by (U+B)² (B constant of H). Their Wronskian E'O−EO' nonzero (E(0)=0,O(0)=a1!=0) and divisible by (U+B)^4. Descartes sign changes of E,O or their Wronskian (with U→−U if needed) provide additional exclusion criteria.

These results are exact conditional factor-shape obstructions, not proof of all binary squarefreeness. Large repeated factors in general shapes remain.
