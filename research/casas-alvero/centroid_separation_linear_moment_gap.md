# Centroid separation forces long exact moment gaps (07:57 UTC)

**Proved all-degree structural constraints, not unrestricted CA.** Center hypothetical CA polynomial at its common root with Hasse order n−1 (weighted centroid), normalize all root occurrences a_i to |a_i|<=1 with some |a_i|=1. Let rho=min nonzero |a_i|>0. Let k>=2 be the least nonzero elementary coefficient index (excluding leading coefficient); k<n because centroid0 is a root, and some coefficient nonzero for nontrivial polynomial. Then first k−1 elementary coefficients and power sums vanish exactly. Newton gives |e_k|=|sum a_i^k|/k<=n/k. Degree-k monic normalized derivative is X^k+(-1)^k e_k/binom(n,k). Its CA witness must be nonzero and modulus at least rho, so
```
rho <= [n/(k binom(n,k))]^(1/k) <= (k/n)^(1−1/k).
```
For all k>=2 the right <=max(sqrt(2/n),2k/n): put x=n/k; if x<2^k, use x^(1/k)<2, else x^(−1/2+1/k)<=2^(1−k/2) and k*2^(2−k)<=2. Therefore if rho>sqrt(2/n), k>=rho n/2. Sharper fixed rho: k/n>=rho^(k/(k−1))>=rho*(1+log(rho)/(k−1)), hence k>=rho n−rho n |log rho|/(k−1), i.e. k>=rho n−O(|log rho|) once rho n large. Newton/Vandermonde on nonzero differences gives k<=number of distinct nonzero roots (otherwise all their positive weights vanish). Thus separated-centroid candidates require almost rho n distinct nonzero roots. For fixed rho>0 this improves previous sqrt(n) bound from variance compression to linear.

## Angular missing wedge and polynomial hull
Let mu probability measure on nonzero root occurrences. Vanished moments up to K=k−1 give Cauchy transform F(z)=integral a/(z−a) dmu(a) with |F(z)|<=|z|^(−K)/( |z|−1) outside unit disk, F(0)=-1. If a path gamma from2 to0 of length L stays distance d<=1 from support in |z|<=2, disks radius d/2 centered on gamma give |F|<=2/d. Start disk d/8 around2 has |F|<=3(2/3)^(K+1); chain N=ceil(8L/d) steps, each Hadamard 3-circle radii d/8,d/4,d/2 propagates bound by geometric mean with M=3/d. Thus 1<=M(2/3)^((K+1)2^(−N)), yielding finite explicit bound K+1<=2^N log(3/d)/log(3/2). Any weak limit of separated nonzero-root normalized measures with n→∞ has all complex moments zero; such support must disconnect0 from infinity by this corridor argument (or Runge). This is a polynomial-hull restriction, not simply angular convex hull.

Sharper for missing angular wedge half-angle theta<=pi/2 around positive axis: choose 0<beta<theta, a=pi/(2beta), d=rho sin(theta−beta), M=2/d. On sector r<2, |phi|<beta, subharmonic u=log(|F|/M)<=0, outer arc r=2 bound |F|<=2^(−K). Harmonic barrier h=(r/2)^a cos(a phi) zero on sides and between0,1 on arc, maximum principle u<=−K log2 h. Subharmonic mean value at zero on circle r=rho/2 (outside sector |F|<=2/rho<=M) gives 0=log|F(0)|<=log M−K log2 (rho/4)^a/(pi a). Thus K<=pi a log M (4/rho)^a/log2. For beta=theta/2, a=pi/theta, combine with linear K to obtain rho=O((log n/n)^(1/(1+pi/theta))) if missing wedge angle fixed (or rho<=sqrt(2/n)). Hence any large candidate with fixed missing angular wedge must have a root increasingly close to centroid. Circular/harmonic-moment-zero measures are not excluded.

## Fejer multiplicity and cross-place consequences
For any root a=r u, |u|=1, harmonic Fejer polynomial 1+2 Re sum_{j=1}^K(1−j/(K+1))(conj(u)z)^j nonnegative on unit disk. Integral against mu equals1 by moments. Therefore m(a)/(n−m(0))<= [1+2 sum_{j<=K}(1−j/(K+1))r^j]^−1. In particular each outermost root has m <= (n−m(0))/(K+1); if rho bounded away from0 then outermost multiplicities uniformly bounded and asymptotically ≤1/rho. For fixed mass fraction and large K, root radius <=(1−fraction)/(1+fraction)+o(1) from geometric sum. This combines linear moment bound with root distribution independent of r.

At ANY finite place over p, normalize centered polynomial by unit maximal-norm nonzero root. Reduction has s distinct nonzero residue roots a_i, masses m_i. Let e=min_i v_p(m_i). Reversal polynomial at residue factors Q(t)^(p^e), Q=product(1−a_i t)^(m_i/p^e). At least one reduced weight nonzero modp, so Vandermonde on weighted power sums gives a first nonzero coefficient of Q at some index<=s (if first s coefficients zero, formal log derivative yields vanished weighted sums without division by j). Thus K<p^e s is necessary because exact first K coefficients vanish at every place. Any s<=K forces each nonzero cluster mass divisible p; s<=K/p^j forces p^(j+1) divisibility; for p>n must s>=K+1. This connects one archimedean embedding's geometry with all finite residues. No proof that a specific place violates this constraint.

A covariance sharpening from Hermitian compression: centered roots as vectors, C=(1/n) sum aa^T. Direction by direction, compression of diagonal root matrix to 1-perp has derivative roots as eigenvalues; Hermitian real part Frobenius bound via Schur gives sum squared projected derivative roots <=(n−2)/n times original sum. Iterate to degree j: sum beta beta^T <=j(j−1)/(n−1) C. A witness b hence Mahalanobis b^T C^dagger b <=j(j−1)/(n−1) (in range). Replacing circular separation by covariance separation gives an anisotropic square-root moment trigger, complementary to the stronger circular linear argument.

No uniform contradiction without controlling support/valuation geometry. 


## Refined nonzero multiplicity and fractional moment bound
Replace n by delta0=n−m(centroid) in |sum a_i^k|<=delta0. Since k<=number of nonzero distinct roots<=delta0,
```
rho <= (k/n)(delta0/k)^(1/k) <= max(sqrt(2 delta0)/n,2k/n).
```
Same split delta0/k<2^k or >=2^k. Thus linear bootstrap triggers already when rho>sqrt(2 delta0)/n, stronger for high centroid multiplicity.

Fixed missing wedge half-angle theta, choose narrower beta<theta, h=pi/(2beta). For F(z)=integral a/(z−a)dmu, in sector distance |z−a|>=|a|sin(theta−beta) forces |F|<=M=1/sin(theta−beta), independent of tiny roots. Harmonic barrier gives |F(t)|<=M exp(−K log2 (t/2)^h) for 0<t<=2. Take 0<b<min(1,pi/[2(pi−theta)]), principal branch (-z)^b off positive real axis. On support Re(-z)^b>=c|z|^b, c=cos(b(pi−theta))>0. Standard beta integral by analytic continuation from negative real z gives
```
(-z)^b = −(sin(pi b)/pi) integral_0^infty t^(b−1) z/(t−z) dt.
```
Integrate mu, use F bounds and at t>=2 moment series |F(t)|<=2 t^(−K−1). This yields
```
E_mu |z|^b <= sin(pi b)/(pi c) *
 [ M 2^b Gamma(b/h)/(h (K log2)^(b/h)) + 2^(b−K)/(K+1−b) ].
```
Thus <=constant K^(−b/h) for K>=1, minimum radius rho<=C K^(−1/h), and fraction outside fixed radius r0 <=C r0^(−b) K^(−b/h). Combine linear K>=rho n/2−1 when triggered: for fixed missing wedge, rho=O(n^(−1/(h+1))) for every narrower beta (or already below sqrt(2 delta0)/n). Unlike corridor theorem, this also shows most nonzero mass collapses toward centroid in any sequence with growing moment gap and fixed wedge. Does not exclude rotationally surrounding measures or arbitrary small centroid separation.