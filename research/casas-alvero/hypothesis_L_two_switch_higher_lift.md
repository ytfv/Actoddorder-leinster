# Two-switch lacunary repeated-factor bound for d<=k<Q
**Restricted theorem; independently derived coefficients and exact sampled checks. Not full Hypothesis L.**
Let m=LQ, Q=p^a the exact p-part of m, n=m+d, 3<=d<p, d<=k<Q and k<m. For the normalized a,b,a high-derivative word, use prior formulas f=X^n+sum_{j=k+1}^m a_j X^j+cX, a_j=(-1)^(m-j+1)K binom(m,j)/(n-j), K=d binom(n,d), c=sum_{j=0}^k a_j. If f has a repeated root v, it cannot be 0 or1 (two-label real Birkhoff regularity), and alpha=1-v has monic integral minimal polynomial H. We prove deg H<=d+k-2. Put epsilon=(-1)^m, t=1-X, C=1-X^d, U=t^m,
```
Atilde=epsilon sum_{j=0}^k a_j (X-X^j)
Btilde=-epsilon sum_{h=0}^{d-1} (-1)^(m+1+h) binom(n,d-1-h) t^(h+1)
epsilon f(1-t)=Atilde-U Btilde.
```
The prior binomial expansions yield Atilde=Btilde=C mod p. As d<p, gcd(C,C')=1 and gcd(Fbar,Fbar') divides 1-U, where F=epsilon f(1-t); Hbar divides 1-U and is coprime to t.

## Higher-lift Wronskian, all k<Q
Use a_tilde_j=epsilon a_j and W_X(A)=C A_X-C_X A. For j divisible by p with j+d<=k, pair a_tilde_j and a_tilde_(j+d). Their exact ratio is
```
R_j=(-1)^d (m+d-j) (m-j-1)_(d-1)/(j+1)_d
```
where numerator falling factorial and denominator product (j+1)...(j+d). Writing b=v_p(j)<a, reduce mod p^(b+1) (unit denominator because d<p) to get R_j=-(d-j)/(d+j). Lucas and binom(m,j)=m/j binom(m-1,j-1) give j a_tilde_j/m=1 mod p. Hence s_j=a_tilde_j+a_tilde_(j+d) divisible by p^a and s_j/m=2/d mod p. The pair contributes -a_tilde_j X^j C+s_j(X-X^(j+d)) to Atilde, so its Wronskian is divisible by m in Z_p[X]. Its W_X/m residue is
```
(2/d)[1+(d-1)X^d] - X^(j-1) - X^(j+2d-1).
```
For regular j!=0,d with p not dividing j(j-d), a_tilde_j/m=d/[j(d-j)] mod p. Endpoint expansions a_tilde_0=-1-m H_(d-1), a_tilde_d=1+m/d mod p^(a+1) (harmonic numbers in Z_p). Btilde=C+m V mod p^(a+1), where V=H_(d-1)-sum_{r=1}^{d-1} X^r/(d-r), from binomial expansion and the alternating binomial harmonic identity. All divisions are by p-units except explicitly scaled factors.

There is at most one incomplete pair, a multiple j of p in (k-d,k]. If present, let b=v_p(j), pi=p^(a-b). All complete pair and regular Wronskians are divisible by m, whereas the incomplete pair contributes, mod p after dividing by pi,
```
L/(j/p^b) * [1+(d-1)X^d-d X^(j+d-1)].
```
This polynomial is nonzero and vanishes at X=1. The scaled elimination t(C F'-C' F)/pi (prime now t derivative) is integral and, modulo Hbar, reduces to minus t times that Wronskian residue, since Btilde's Wronskian and m are divisible by p*pi. It is nonzero of degree <=d+k and divisible by t². Therefore Hbar divides its quotient by t².

If no incomplete pair, W_X(Atilde)/m is integral; the elimination t(C F'-C' F)/m reduces modulo Hbar (where U=1) to
```
J=-t[W_X(Atilde)/m-W_X(Btilde)/m]-C².
```
For k>d the leading term of degree d+k is nonzero: W_X(Atilde)/m's leading coefficient is -d/k for regular k, or -1 when k=d+j completes a pair. All Btilde and C² terms have degree <=2d. If k=d, explicit simplification gives
```
J=-t[S(1+(d-1)X^d)-d sum_{r=1}^d X^(d+r-1)/r], S=H_d.
```
This has degree2d. J divisible t² in either case since Atilde,Btilde,C vanish at t=0 and their Wronskians vanish there to at least order 2. Since H divides F,F', monic divisibility of the scaled elimination in Z_p[t] reduces with degree preserved, so Hbar divides J/t². In every case deg H<=d+k-2.

## Proof audit / tests
Specialist exact modular tests: 624 tuples k<p verify A,B expansions; 2324 tuples p in {5,7,11}, a in {2,3}, L in {1,2}, full d<=k<Q, including k near Q, independently check W_X divisibility, pair sums and the residue leading terms in both complete/incomplete branches. Zero failures. Algebraic proof handles arbitrary tuples, not just tests. The pairing is necessary: when p<=k<Q, a naive first minimal-coefficient lift can cancel completely when k mod p^floor(log_p k)>=d. Wronskian pairing avoids that cancellation.

## Consequence
With D=d+k and s=deg H<=D-2, the prior lacunary root separation, noncyclotomic house and norm estimates apply for m>=20D² because k,d<=D. They give n<=21D² log n<=84k³ log k using n|lcm(1,...,k). Stronger quadratic bound under audit. This extends the earlier k<d result to the complementary regime d<=k<Q with d<p. Still not arbitrary two-switch words (d may be >=p and k may be >=Q), and not full Hypothesis L.


## Stronger bound m<1000 D s (audited 06:58 UTC)
With D=d+k, s<=D-2, the previous strengthened norm/derivative proof extends to k>=d. Suppose m>=1000 D s and put u=m/D>=1000, q0=k/(m-k+1)<1/999. The coefficient ratio |a_(j-1)/a_j|<=q0 holds; |a_k|/[binom(m,k)B0]=(m+1)/(m+d-k)<1.002, B0=binom(n,d-1). This gives L_A<=2^(k+2) binom(m,k) B0 and L_B<=2B0, and all roots of A have |alpha|<1+sqrt2 by dominant term a_k(v-v^k) when |v|>=sqrt2. The minimal coefficient ratio for B is R_B>u, so A and B have no common root. Height estimates log B0<=D(log u+1.5) and log(L_A/B0)<=D(log u+2) follow directly from binomial estimates, k,d<=D, D>=6.

If R=house(alpha)>R_B/3, the nonzero integer norm of B(alpha) yields R^(m+1)<=L_A L_B^(s-1)R^[k+(d-1)(s-1)]. Since log R>log u-log3, the logarithmic height contribution is at most 2Ds(log u+1.75)/(log u-log3)<3Ds, and the exponent k+(d-1)(s-1)-1<Ds, contradiction to m>=1000Ds. If sqrt2<=R<=R_B/3, geometric tail |B(alpha)|>=B0/2 yields m+1-k<=(2k/log2)[log(m/k)+2.75], impossible for m/k>=1000.

For R<sqrt2, the earlier repeated-root log-derivative relation applies: alpha A'/A=m+1+alpha B'/B. If |v|>=1 and (k-1)log|v|>=100q0, then |A|>=47q0 |a_k||v|^k, |A'|<2k|a_k||v|^(k-1); |alpha A'/A|<m/10 while |alpha B'/B|<=1.5, contradiction. Thus house(v)<=exp(210/m). Dimitrov's house bound (https://annals.math.princeton.edu/articles/22975) implies m<=1212s when v is noncyclotomic, again impossible. If v is cyclotomic, any order other than1,6 has a conjugate with |1-v|>=sqrt2, contrary to R<sqrt2. Order1 is the excluded endpoint. Order6 gives alpha primitive sixth; if k is not1 mod6 the leading a_k(v-v^k) dominates, and otherwise use the next a_(k-1) term (k>=7), which has |v-v^(k-1)|=1. The geometric coefficient tail gives |A|>.88|a_j|>=.44 binom(m,j)B0>dB0>=|B|, contrary to the root equation since |alpha|=1.

Therefore m<1000 D s, hence **n<1001(d+k)^2<=4004k²** in the stated family. The proof uses only the actual repeated-factor degree bound s<=D-2, so may apply to further higher-lift ranges once those are independently verified.
