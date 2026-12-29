# Hypothesis L one-break word family (06:15 UTC)
**Proved restricted family over C, not unrestricted L.** Consider selected root centers in the homogeneous leading system, indexed by top degree h=1..q=n−2: one center a for h<ν, then center b for ν≤h≤q; a,b distinct, ν≥2, m=n−ν≥2 (first proof m>ν; universal proof below). First derivative common-root witness comes from repeated root j1 (with unused u identical coordinate). Assume nonzero leading solution, normalize a=0,b=1. Then f(0)=f(1)=0, top ν−1 centered coefficients vanish, f^(2)..f^(m)(1)=0, f has a repeated root somewhere. Taylor at1 gives
f(X)=(X−1)P(X−1), P(y)=ℓ+Σ_{k=m+1}^n C(n,k)y^(k−1), ℓ=(−1)^(m+1) C(n−1,m) (from f(0)=0).
P(−1)=0, P(0)=ℓ≠0. Let Q=y(P−ℓ). Direct coefficient identity (1+y)Q'−nQ=(m+1)C(n,m+1)y^m. Any repeated root P(y)=P'(y)=0 implies at x=−y:
n x^m=(n−1)x+1.
If |x|≥1, triangle gives n|x|^m≤(n−1)|x|+1≤n|x|, so |x|=1 and x=1. But P'(-1)=ℓ(mn/(n−1)−1)≠0: differentiate identity at y=−1, Q'=−ℓ−P', RHS derivative mnℓ. Also f'(1)=ℓ≠0. Thus repeated x satisfies |x|<1.
P(−x)=0 gives x^m R(x)=1 with
R(x)=n∫_0^1 t^m[1−(1−t)x]^(ν−1)dt
=Σ_{j=0}^{ν−1} a_j(1−x)^j, a_j=C(ν−1,j)/C(n−1,j).
Combining n x^m=(n−1)x+1 with x^m R=1 gives ((n−1)x+1)R(x)=n.
Put z=1−x, a_ν=0. Then z Σ_{j=1}^ν b_j z^(j−1)=0, b_j=(n−1)a_{j−1}−n a_j=a_{j−1}[n(m−1)+j]/(n−j)>0. x≠1 means z≠0. Ratios
b_j/b_{j+1}=(n−j−1)/(ν−j) · [n(m−1)+j]/[n(m−1)+j+1] >2 for 1≤j<ν, since m>ν and the difference numerator after subtracting2 is (m−ν+j−1)[n(m−1)+j]−2(ν−j)>0. Eneström–Kakeya forces |z|>2, but |1−x|<2. Contradiction. Hence P squarefree, no repeated root of f, no leading common nonzero zero and by Ghosh Theorem5.2 Hypothesis L holds for this one-break class. Independent coordinator checked all displayed identities and bounds. General words with multiple switches or m<ν remain open.
## Balanced m=ν≥2 (independently audited)
n=2m, min b_j/b_(j+1)=2−ε at j1, ε=1/[m(m−1)+1], as both positive factors are increasing in j. Eneström yields |1−x|≥2−ε, so r=|x|≥1−ε. By conjugacy assume x in upper half-plane, let φ=π−arg x. Then |1−x|≤2cos(φ/2) because |x|<1 and distance≥2−ε>√2. Thus φ≤2arccos(1−ε/2) and mφ<π: 1−cos(π/(2m))≥(π/(2m))²/3>ε/2 for m≥2.
If m even and φ>0, x^m imaginary part negative (phase −mφ), whereas ((2m−1)x+1) positive imaginary, contradict n x^m=(n−1)x+1. At φ=0 RHS negative, LHS positive.
If m odd≥3, let η=arg x−arg((2m−1)x+1). For φ>0, η≥0 and tan η=sin φ/[(2m−1)r−cos φ], denominator ≥(2m−1)(1−ε)−1>m−1. Thus η<φ/(m−1), while argument equality with x^m gives η=(m−1)φ (no wrapping, mφ<π). Contradiction. At φ=0, z=1−x positive and positive-coefficient polynomial has no root. This independently establishes the same no-repeated-root conclusion for balanced m=ν. Therefore one-break theorem holds m≥ν; m<ν remains unresolved in this method.

## General one-break proof, all m,ν≥2 (independently audited, 06:15 UTC)
Discard the root-location ratio restriction m≥ν entirely. Repeated-root equation n x^m−(n−1)x−1=0 factors as (x−1)R_m(x), R_m=1+n(x+...+x^{m−1}). x=1 is separately excluded as above. All roots R_m satisfy |x|<1 by the triangle argument above independent of ν. For n≥5, alternating sum yields R_m(−2/n)≤1−2+4/n<0 (also for m2), R_m(0)=1; a negative real root x0∈(−2/n,0) exists. Reciprocal S_m(Y)=Y^{m−1}+n(Y^{m−2}+...+1) is monic integer, all roots |Y|>1, one Y0=1/x0 with |Y0|>n/2. Product of all other root moduli equals n/|Y0|<2. If S_m reducible over Q, Gauss lemma gives proper monic integer factor omitting Y0; the absolute constant coefficient equals product of a nonempty subset of the other roots, strictly between1 and2, impossible integer. Thus S_m and R_m irreducible over Q. P(−x) has rational coefficients and any common root with R_m forces P(−x0)=0. But x0<0 ⇒ z=1−x0>0, and from preceding integral identity z Σ b_j z^(j−1)=0 with all b_j>0 (m≥2); contradiction. Hence P squarefree. n≤4 already known/elementary. Therefore all one-break higher-derivative words (two consecutive blocks of witness centers plus possible third root at first derivative) satisfy Hypothesis L for all degrees. This is a restricted result; arbitrary switching words remain open.

## Even shorter p-adic proof of final repeated-root exclusion (geometry specialist, independently audited)
Write s=m−1. The same f=X^n−Σ_{j=0}^{s+1}C(n,j)(X−1)^j+λ(X−1), λ integer from f(0)=0 (sign as above). A repeated root r0 distinct 0,1 has y=1−r0 satisfying E_s(y)=1+n(y+...+y^s)=0. Choose any prime p|n, a=v_p(n)>0. Newton polygon of E_s one segment slope a/s, so all its roots satisfy v_p(y)=−a/s, hence v_p(r0)=−a/s. Yet f'(r0)=n r0^(n−1)−n Σ_{j=0}^s C(n−1,j)(r0−1)^j+λ. All terms in Taylor sum have valuation≥a−j a/s≥0, and λ integral. Leading term has valuation a−(n−1)a/s<0 since s≤n−3. Unique minimum, contradiction. This proves all one-break words without irreducibility and offers a possible template for higher-switch valuations. Repeated-root endpoints previously excluded.


## Independent audit details for the p-adic closure

Here are the intermediate identities behind the final valuation argument, so that the repeated-root and Newton-polygon steps can be checked without relying on the shorter summary.

Put \(m=n-\nu\) and \(s=m-1\). From the two-block coefficient conditions, after the affine normalization \(a=0,b=1\), the polynomial has
\[
f(1+Y)=Y P(Y),\qquad
P(Y)=\ell+\sum_{k=m+1}^{n}\binom nkY^{k-1},
\]
where \(P(-1)=0\) and
\[
\ell=(-1)^{m+1}\binom{n-1}{m}\ne0.
\]
Thus \(f'(1)=\ell\ne0\). Also the already-derived identity
\[
P'(-1)=\ell\left(\frac{mn}{n-1}-1\right)\ne0
\]
shows that \(0\) is not a repeated root. If \(\rho\) is a repeated root supplied by the two equal labelled zero coordinates, then \(\rho\ne0,1\), and with \(x=1-\rho\) we have
\[
P(-x)=P'(-x)=0.
\]

For \(Q(Y)=Y(P(Y)-\ell)\), direct coefficient comparison gives
\[
(1+Y)Q'(Y)-nQ(Y)
=(m+1)\binom{n}{m+1}Y^m.
\]
At \(Y=-x\), the equalities \(P(-x)=P'(-x)=0\) imply \(Q(-x)=\ell x\) and \(Q'(-x)=-\ell\). Substitution, using
\((m+1)\binom{n}{m+1}=n\binom{n-1}{m}\) and the displayed value of \(\ell\), gives
\[
nx^m=(n-1)x+1.
\]
Since \(x\ne1\), factorization yields
\[
0=nx^m-(n-1)x-1
=(x-1)\left(1+n(x+x^2+\cdots+x^{m-1})\right).
\]
Therefore
\[
E_s(x):=1+n(x+x^2+\cdots+x^s)=0,\qquad s=m-1.
\]

Now choose any prime \(p\mid n\) and set \(a=v_p(n)>0\), with \(v_p(p)=1\), extending this valuation to the algebraic closure. The coefficient points of \(E_s\) are
\[
(0,0),(1,a),(2,a),\ldots,(s,a).
\]
The lower Newton polygon is the single segment from \((0,0)\) to \((s,a)\): every intermediate point \((j,a)\), \(0<j<s\), lies strictly above the line of slope \(a/s\). Hence every root \(x\) of \(E_s\) satisfies
\[
v_p(x)=-a/s<0.
\]
It follows that \(v_p(\rho)=v_p(1-x)=-a/s\) and
\(v_p(\rho-1)=v_p(-x)=-a/s\).

Finally, differentiating
\[
f(X)=X^n-\sum_{j=0}^{s+1}\binom nj(X-1)^j+\lambda(X-1)
\]
gives
\[
f'(\rho)=
n\rho^{n-1}
-n\sum_{j=0}^{s}\binom{n-1}{j}(\rho-1)^j+\lambda.
\]
The first term has valuation
\[
a-\frac{(n-1)a}{s}<0,
\]
because \(s=m-1\le n-3\). Each summand in the displayed finite sum has valuation at least
\[
a-\frac{ja}{s}\ge0\qquad(0\le j\le s),
\]
since the binomial coefficients are integers. Also \(\lambda\) is an integer: the condition \(f(0)=0\) gives
\[
\lambda=-\sum_{j=0}^{s+1}(-1)^j\binom nj
=(-1)^{s+2}\binom{n-1}{s+1}\in\mathbb Z.
\]
Thus the leading term \(n\rho^{n-1}\) is the unique term of strictly smallest valuation in \(f'(\rho)\), which is incompatible with \(f'(\rho)=0\). This closes the one-break exclusion.

### Audit note on the alternative irreducibility route

The preceding complex irreducibility route uses a proper factor of the reciprocal polynomial that omits the distinguished root \(Y_0=1/x_0\). To justify that selection, it is enough to note that \(x_0\in(-2/n,0)\) is a simple root of \(R_m(x)=1+n(x+\cdots+x^{m-1})\): writing \(x_0=-u\), \(0<u<2/n\le2/5\), the terms \(k u^{k-1}\) strictly decrease with \(k\), so the alternating sum
\[
R_m'(x_0)/n=1-2u+3u^2-\cdots
\]
is positive. Hence \(Y_0\) is simple and belongs to exactly one irreducible factor. The \(p\)-adic argument above avoids this extra factor-selection step and is the preferred closure.
