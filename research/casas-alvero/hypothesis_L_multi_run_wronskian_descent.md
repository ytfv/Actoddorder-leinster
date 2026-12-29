# General multi-run lower-word lacunary elimination and descent

**Verified restricted theorem, not unrestricted Hypothesis L.** Fix d=n-m>=3, m=LQ with Q=p^a exact p-part, d<p. Normalize an arbitrary binary higher-derivative word with initial orders n-1,...,m+1 at0, next block m,...,k+1 at1, first subsequent order k at0, and arbitrary binary choices k-1,...,2. Assume 2<=k<m. Write f(1-t)=A(t)+t^(m+1)B(t), deg A<=k, deg B<=d-1. The high coefficients and B are identical to full two-switch baseline; lower choices only affect A. Use epsilon=(-1)^m, Atilde=epsilon A, Btilde=-epsilon tB and C=1-(1-t)^d. Then F=epsilon f(1-t)=Atilde-t^m Btilde. Atilde(0)=Btilde(0)=C(0)=0; Atilde(1)=-epsilon a0^(0) is a p-unit, C(1)=1. (Here a_j^(0) are the omitted full-block coefficients of the earlier two-switch formula.) Btilde=C+mB1 modulo p^(a+1).

## Universal lower-word Wronskian reduction
Divide Atilde=C U+R in Z_p[t], deg R<d, since leading C coefficient is a unit. W=C Atilde'-C' Atilde, t derivatives. If valuation b=v_p(W)<a (minimum coefficient valuation), scale t(CF'-C'F)/p^b. Since W(Btilde) divisible m and m has valuation a, its residue is nonzero t W/p^b of degree at most D=d+k. Every repeated factor H of F must reduce to a factor of this polynomial, monic degree preserved. Thus deg H<=D (can improve by t² if Hbar avoids t).

If W divisible p^a, reduce modulo C and use C' invertible modulo C over Z_p (d<p, discriminant unit) to get R=mR1. Then C² U' divisible m, hence U' divisible m. Consequently U0=U mod p is polynomial in t^Q (each coefficient U_j with p^a not dividing j must be divisible p). Fbar=C(U0-t^m), Fbar'=C'(U0-t^m); thus Hbar divides U0-t^m. Scaled elimination t(CF'-C'F)/m reduces modulo Hbar to
```
J=t[C² (U'/m mod p)+W(R1-U0 B1)]-C² U0.
```
Its degree <=D, and if identically zero, divide by t C² to infer
```
((R1-U0 B1)/C)'= -(U'/m mod p)+ U0/t.
```
A rational derivative has zero simple-pole residue at t=0 in all characteristics, while the right residue is U0(0). Therefore if U0(0)!=0, J is nonzero; Hbar avoids t because Fbar'(0)=d U0(0)!=0. J divisible by t² (the original eliminated expression and its scaled coefficients are), so deg H<=D-2.

**In particular, throughout k<Q any arbitrary lower binary pattern has deg H<=D:** if W lower valuation the first argument applies; if W full valuation, U0 is constant (deg U<=k-d<Q) and Atilde(1) is a unit, hence U0(1)=1 mod p, so U0(0)=1. This yields the degree bound without the special two-switch coefficient pairing. For k>=Q it still holds in the low-W valuation case or when U0(0) is nonzero; additional work needed if U0(0)=0 and J identically zero. The pure two-switch formula has U0(0)=(-1)^T binom(L-1,T), T=floor((k-d)/Q), from the truncated binomial reduction, giving a sufficient explicit unit condition for k>=Q.

## Descent to smaller binary polynomial, fixed d,k
Fix d,k and a fixed lower binary word; let m grow with a repeated nonzero root v and alpha=1-v. Suppose s=deg(alpha)<=D from Wronskian above. Let full-block coefficients a_j^(0), K=d binom(n,d), a_j^(0)=(-1)^(m-j+1)K binom(m,j)/(n-j). The difference D_low(X)=actual low polynomial minus omitted low baseline satisfies A(t)=D_low(1-t). Its constant is -a0^(0), D_low(1)=0, for selected0 derivative orders 2<=j<=k its coefficient D_j=-a_j^(0), and for selected1, Hasse derivative at1 is zero. Top j=k selected0. Normalize by -a_k^(0): ratios a_j^(0)/a_k^(0) tend0 for j<k; triangular recurrence makes D_low/(-a_k^(0)) converge coefficientwise to the unique monic degree-k binary higher-word polynomial with endpoint roots0,1 and lower witnesses orders2..k-1. In particular coefficients bounded, limiting degree k, and A roots stay bounded. B roots have modulus >=(m+2)/(d-1), so for large m no common A,B roots. |a_k^(0)| is asymptotic to a positive constant times m^k B0 (B0=binom(n,d-1)); L_A/B0=O(m^k), L_B=O(B0), B0=O(m^(d-1)).

Suppose alpha noncyclotomic. Dimitrov house bound gives R=house(alpha)>=2^(1/(4D))>1. For R<=(m+2)/(3(d-1)), B coefficient dominance gives |B(alpha)|>=B0/2 at maximal conjugate, so R^(m+1-k)<=2L_A/B0=O(m^k), impossible as m grows. For R above this threshold, nonzero integer norm of B(alpha) gives R^(m+1-k-(d-1)(s-1))<=L_A L_B^(s-1)=O(m^(k+(d-1)s)), also impossible. Thus any unbounded counterexample sequence must have cyclotomic alpha (nonzero endpoints excluded), and since s<=D, finitely many choices; pass to fixed alpha. At that root A(alpha)=O(B0) from f=0, and A'(alpha)=O(m B0) from f'=0. Dividing by a_k^(0) ~ m^k B0 (k>=2) and passing to the limit gives a repeated root at 1-alpha of the smaller degree-k monic binary polynomial. Hence **if that smaller binary polynomial is squarefree, the fixed d,k lower-word family has only finitely many possible m** under the degree-bound branches. In particular applicable to k<=26 (earlier binary word exact census/known cases). This is asymptotic, not an explicit finite cutoff or proof for arbitrary growing k,d.


## Full-lift cancellation support refinement (07:23 UTC)
In full-scale W case, J=0 forces rational derivative Z'=−V+U0/t, Z=(R1−U0B1)/C, V=U'/m mod p. First residue at t0 forces U0(0)=0. Thus RHS is polynomial; since C squarefree, any actual pole of Z at C roots is simple and its derivative gives nonzero double pole, impossible. So Z polynomial. The derivative of a polynomial in characteristic p has zero coefficient at every exponent congruent -1 mod p. Write U0=sum u_j t^(jQ). Coefficient of t^(jQ−1) in V is (j/L)u_j because m=LQ. Thus J=0 forces (1−j/L)u_j=0 for all j, i.e. every nonzero index j equals L mod p. Since U0(1)=1 and L unit, U0 nonzero and min degree at least rQ with r=L mod p in {1,...,p−1}. Consequently if k−d<rQ, J cannot be zero regardless of U0(0), giving s<=D even for many k>=Q (where Hbar may include t). Remaining full-lift cancellation requires U0=t^(rQ) W(t^(pQ)), nonzero, and additional coefficient restrictions on V.

## Effective explicit cutoff for fixed d,k
Assume s<=D=d+k and limiting degree-k binary polynomial P_k squarefree. Let H=4 k! 2^k, q0=k/(m−k+1), normalized L(X)=D_low(X)/(−a_k^(0)). Its limiting monic P_k has coefficient length <=H, and length(L−P_k)<=H q0. Proof: descending coefficient differences δ_j divided by binom(k,j) satisfy δtilde_j=−sum_{l>j} binom(k−j,l−j) δtilde_l at center1, source bounded by q0 at center0. Induct |δtilde_j|<=q0 (k−j)!2^(k−j), using sum_{h>=1}1/(h!2^h)<1, then constant and linear endpoint constraints give total Hq0. Analogous homogeneous estimates for P_k. For m>=max(2k,d), A roots |t|<=2+2H by Cauchy, B roots >=(m+2)/(d−1), disjoint for m>(2H+3)d. |a_k|<=2m^k B0, L_A<=2^(k+2)H m^k B0, L_B<=d B0, B0<= (2m)^(d−1). Put lambda=log2/(4D), C0=log(2^(k+3)H), C1=(k+2)log2+log H+D log d+(d−1)D log2. Noncyclotomic R>=exp(lambda). If R<=B-radius/3, R^(m+1−k)<=2^(k+3)H m^k, impossible for m>max(2k,16k²/lambda²,4C0/lambda), since log m<=sqrt m. If R>B-radius/3>=m/(3d), m>=(3d)² and m>=2D² give log R>=.5 log m, norm exponent >=m/2, so (m/4)log m<=C1+D² log m, hence m<=4D²+4C1.

If alpha is cyclotomic put z=1-alpha, |z|<=2. For m>=max(2k,3d), B length<=2B0, |B'(alpha)|<=B0, f=f'=0 gives |A(alpha)|<=2B0, |A'(alpha)|<=4m B0. Lower |a_k|>=m^k B0/(2^(k+1)k!), so |L(z)|<=2^(k+2)k!/m^k and |L'(z)|<=2^(k+3)k!/m^(k−1). Error in P_k controlled by H q0 <=2kH/m gives max(|P_k(z)|,|P_k'(z)|)<=C2/m with C2=2^(k+3)k!+k²2^k H. Squarefree monic integer P_k has nonzero integer resultant, and Sylvester adjugate gives Bezout U P_k+V P_k'=Res with deg U<=k−2,deg V<=k−1 and coefficients bounded by (2k−2)!(kH)^(2k−2). At |z|<=2, |U|+|V|<=C3=(2k−1)2^(k−1)(2k−2)!(kH)^(2k−2). Since |Res|>=1, m<=C2 C3. Therefore the explicit cutoff
```
ceil(max(2k,3d,(2H+3)d,(3d)^2,2D²,16k²/lambda²,4C0/lambda,4D²+4C1,C2 C3))
```
bounds all m for every such lower-word pattern with squarefree P_k and repeated factor degree<=D. Very large but effective, no reliance on qualitative compactness. Still not uniform in d,k, and does not prove full Hypothesis L.


## Major simplification: characteristic-zero exact Wronskian removes ALL prime restrictions (07:25)
The earlier modular degree-bound hypotheses can be discarded for s<=d+k-2. This is not a modular argument. For any f(1-t)=F=A+t^(m+1)B with A(0)=0, A and B nonzero, deg A<=k<m, deg B<=d-1, repeated root alpha!=0 of F satisfies
```
E=t(B A'-B'A)-(m+1)A B = B t F' - (t B'+(m+1)B)F = 0 at alpha.
```
This identity requires no division by A or B, so holds even at common zeros. Write A=t A1. Then E=t J with
```
J=t(B A1'-B'A1)-m A1 B,
deg J <= (k-1)+(d-1)=d+k-2.
```
J is NOT the zero polynomial: if it were, derivative of the rational function A1/(t^m B) would vanish, hence this function is constant in characteristic zero. But deg A1<m<=deg(t^m B), impossible for nonzero A1,B. Since alpha!=0, its monic irreducible minimal polynomial divides J, giving **s<=d+k-2 for EVERY such lacunary word, every prime regime or no prime chosen**. A nonzero verified degree follows even when the modular Wronskian cancels. Our lower-word construction has A!=0 (A(1)=-a0^(0)!=0) and B!=0 (its leading coefficient), so exact proof applies. Consequently the effective fixed d,k theorem above is unconditional for all n=m+d and arbitrary lower binary word whose limiting degree-k polynomial is squarefree; no p,d<p,k<Q assumption at all. The earlier modular result s<=d-2 in k<d specialized branches remains stronger, but complicated modular work is unnecessary for this general bound. For pure two-switch k>=d, earlier audited height/derivative argument similarly gives m<1000(d+k)s and n<1001(d+k)^2 without prime restrictions. Growing d,k and arbitrary words still open.


## General Taylor gap versus distinct root count
For any characteristic-zero polynomial f of degree n with r distinct roots, take a root b of multiplicity mu. If its Taylor coefficients vanish at orders k+1,...,m with mu<=k<m<=n−1 (a consecutive zero run beyond initial multiplicity), write f(b+t)=t^mu [A+t^(m+1−mu)B], A(0)!=0, deg A<=k−mu, deg B<=n−m−1. For F=f(b+t)/t^mu, G=gcd(F,F') has degree n−mu−(r−1) (all repetitions away from b). Exact identity t B F'−(t B'+(m+1−mu)B) F gives polynomial t(B A'−B' A)−(m+1−mu)AB, nonzero by same rational logarithmic argument, degree <=n−(m−k)−mu−1, divisible by G. Therefore n−mu−r+1<=n−(m−k)−mu−1, i.e. **m−k<=r−2**. This recovers the general maximal zero-run obstruction by elementary gcd and degree, and explains why long derivative runs require many distinct roots. Does not bound r uniformly.
