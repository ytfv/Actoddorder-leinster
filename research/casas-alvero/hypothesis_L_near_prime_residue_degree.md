# Near-prime residue degree and n=p+2 binary nonproportional exclusion

**Proved restricted all-degree theorem.** Let binary higher-witness P monic integral, centroid0 and endpoint roots0,1 simple, high normalized coefficients from integer recurrence. If prime p>n/2 and n=p+u, 0<u<p, Lucas gives Pbar=X^p A+B with A monic deg u and deg B<=u; write A,B over F_p. For u small this gives an algebraic-degree bound on any repeated irreducible factor.

If A,B not proportional let D=gcd(A,B), d0=deg D, G=Pbar/D=X^p A0+B0, A0=A/D,B0=B/D. W=A0 B0'−A0'B0 nonzero: if zero, derivative B0/A0=0 implies rational function in X^p, impossible for nonconstant coprime A0,B0 of degrees<p (or by poles/zero orders <p). Degree W<=2(u−d0)−2 by leading cancellation or unequal degrees. A0 is nonzero at every G-root, otherwise B0 also zero contrary coprimality. Identity A0 G'−A0'G=W shows at a G-root multiplicity m the W multiplicity >=m−1. Let H^t|P, H monic integral irreducible, t>=2. At any root of Hbar of multiplicity k>=1, tk<=mult D+mult G; therefore (t−1)k<=mult D+max(mult G−1,0). Summing over the algebraic closure yields
```
(t−1) deg H <= deg D+deg W <=2u−d0−2.
```
Monic reduction preserves degrees; no assumption that reductions of distinct characteristic-zero roots stay distinct. This can intersect repeated-factor degree possibilities from prime-power divisors of n; it is not universally effective when A,B proportional.

## n=p+2: all nonproportional residue patterns excluded
Normalize highest (centroid) witness0, p odd prime. Lucas and coefficient recurrence at second highest order imply A=X² or X²−1 (w2=0 or1 respectively). B=b2 X²+b1 X by exact root0, B(1)=−A(1) by root1.
- A=X². If b1!=0, Pbar=X*(X^(p+1)+b2 X+b1). The inner factor is squarefree since G−XG'=b1 and p+1=1 modp. Root0 simple modp too, hence P squarefree. If b1=0, B=−X², proportional Pbar=X²(X-1)^p.
- A=X²−1. Then B=b2 X(X-1). If b2!=0, Pbar=(X-1)*G with G=(X+1)X^p+b2 X. Since G−(X+1)G'=−b2, G squarefree. Only possible repeated residue root1 has multiplicity2; exact endpoint1 is already an actual simple root, so no repeated characteristic-zero root can reduce there (would need residue multiplicity>=3). Thus P squarefree. If b2=0, proportional Pbar=X^p(X²−1).
All nonproportional patterns of binary higher words in n=p+2 excluded, leaving two explicit proportional shapes. This uses actual endpoint roots and not just generic modular squarefreeness.

## Proportional shapes and limitations
For general p>u! and u>=2, specialist exact Lucas contraction characterizes B=c A with c=0 or -1, determined by w_p. The low high-index word inclusion conditions and w_u force A(1)=0,A(0)!=0 when c=0, or A(0)=0,A(1)!=0 when c=-1. Thus the large residue cluster at beta=0 or1 is disjoint from A. First-digit Hensel obstruction generalizes there: with monic lift A_lift and T=(P-A_lift*(X-beta)^p)/p, repeated roots in beta-cluster force Tbar(beta)=Tbar'(beta)=0 by inertia and unit A_lift, exactly as earlier Frobenius lift. Repetitions in the small A part have budget<=u. Need further proof for all proportional patterns and high valuations; no entire solution.

Hostile contraction for any odd characteristic l: X^(l^r)(X²−1) has all Hasse derivative witnesses in {0,1} and is not a pure power, because derivative orders below l^r vanish at0, H_(l^r)=X²−1 witness1, H_(l^r+1)=2X witness0. In particular shaped quotient (X³−X)K² can satisfy finite-field binary CA, so simply excluding that form in characteristic p is impossible.


## n=p+2 proportional height at most two (audited restricted branch)
Let v_p(P'(beta))<=2 at the large cluster endpoint beta (1 in X²(X-1)^p, 0 in X^p(X²-1)). The cluster contains p roots counting multiplicity including exact simple beta. Other clusters have no possible repeated root: at root0 mass2 in first shape one is simple endpoint0, or remaining endpoints mass1 in second shape. Newton height1 or two primitive height1 edges yields simple roots, exactly as n=p+1. The only residual-repeat possibility is single height2 edge of width p−1: a repeated monic integral irreducible H has degree>=d=(p−1)/2 and consumes the p−1 nonendpoint cluster roots (all its conjugates reduce beta by same multiplicity budget). Hence P=X(X-1)(X-r0)H², remaining simple root r0 an integer other than0,1. Centroid0 gives 2 h_(d−1)=1+r0, so r0 odd.

Real-root bound for binary P: all roots strictly between 1−n and n if real. For x>=n the full alternating descent sum normalized by x^n has decreasing magnitudes, since j<=n−2 terms (n)_j/x^j times prefix descent probability, and final B term beta_n(T)/x^(n−1) has ratio at most 2/x relative to j=n−2 (or smaller after skipped indices). Centroid0 starts j>=2 so initial decrease strict. Reflection centroid1 can have first term magnitude1 at x=n then those first two cancel, but remaining alternating tail begins positive and is nonempty (nonzero final B), strict decrease thereafter. Reflection therefore excludes x<=1−n.

First shape X²(X−1)^p: r0 congruent0 mod p, hence r0=±p. At x=p=n−2 original centroid0 and w2=0 imply first selected j>=3 and its normalized magnitude <=(n)_j/[j! (n−2)^j]<1 (first selected has probability1/j!, and for j>=3 successive factors <=1); all later decrease, including final linear B. So P(p)!=0. At x=−p reflect to y=p+1=n−1. Reflected support includes indices1,2, with b1=-1,b2=1. First three normalized terms sum 1−n/(n−1)+n/(2(n−1)). Later terms begin negative, have descent prefix probability <=1/6 (specified descents at positions1,2), versus P2=1/2, and falling-factor ratio <=1, so first tail magnitude <= one third of third term. Subsequent alternating magnitudes decrease, including linear B. Therefore net >=−1/(n−1)+n/[3(n−1)]>0. This excludes −p, so first proportional shape entirely excluded for height<=2.

Second shape X^p(X²−1): r0 congruent−1 modp and range (−p−1,p+2), plus odd parity, gives r0=−1. Then P=(X³−X)H², h_(d−1)=0, coefficient X^(n−2)=2 h_(d−2)−1 odd. But w2=1 means it equals −binom(p+2,2), even when p≡3 mod4. Contradiction. **Residual height2 branch p≡1 mod4 only**. This is a restricted result, not a general all-degree proof.

In that residual branch H,H-derived cofactor L=P'/nH are integral monic and Eisenstein at p: Hbar=X^d, v_p H(0)=1 from Newton slope, Lbar=X^(d+2), L(0)=−H(0)/n val1. nL=2(X³−X)H'+(3X²−1)H; at 0,±1 gives n divides H at all three since n odd. Therefore P endpoint derivatives have n² divisibility, with B0=−H(0)^2 and B1=2H(1)^2. At each odd prime ell^a exactly dividing n, q=ell^a, Frobenius pure q-power residue forces Hbar=(X³−X)^((q−1)/2) K^q, and contracted F=(X³−X)K². Hasse conditions descend to all quotient orders with binary witnesses0,1; quotient derivative1 forces K root0 or1. Hence n/q>=5 (n/q=3 would K constant). If n/q=5, K linear and centroid0 forces K=X, then F=X⁵−X³ and Hasse order3=10X²−1 gives ell=3. Hostile finite-field shape X^(ell^r)(X²−1) shows not all such contractions can be ruled out by residue conditions alone. Higher valuations and residual p≡1 mod4 remain open.


## Hostile high-characteristic example, and further residual arithmetic
Even characteristic ell>m does NOT exclude the contracted binary square shape. Exact F over F_71 of degree21:
```
K=X^9+2X^7,
F=(X³−X)K² = X^15(X²−1)(X²+2)² = X^21+3X^19−4X^15.
```
For each Hasse order j=1,...,20 except 15,19, the constant coefficient derivative at0 is zero. At1, H_15=binom(21,15)+3binom(19,15)-4=0 mod71, and H_19=binom(21,19)+3=213=0 mod71. Thus a genuine finite-field binary CA with this square shape and p>degree. This is NOT characteristic-zero counterexample and refutes a proposed residue-only strategy.

In the height2 shape P=(X³−X)H², Q=P'/n=HL, nL=2S H'+S'H, S=X³−X. At odd ell^a|n, near b in {0,±1}, S=(X-b)U, U(b) unit. Define J=H sqrt(U/U(b)) in ell-adic integral formal series (odd ell). Then nL=U(b)sqrt(U/U(b)) [2(X-b)J'+J], giving v_ell(J_j)>=max(0,a-v_ell(2j+1)). Therefore modulo ell^c for 1<=c<=a, H divisible by (X³−X)^((ell^(a-c+1)-1)/2): each local Taylor order less than that power forced divisible ell^c; the three monic factors coprime modulo ell and over ell^c since ell odd. This is exact higher-digit strengthening; the hostile ell71 example shows still need characteristic-zero constraints.

Specialist exhaustive parity observation: every odd n<=27 binary word tested satisfied P(-1)=0 iff all selected normalized coefficient indices even. Additional arbitrary-degree exact integer-root isolation for largest odd selected index<=21 and >=3 odd cuts (680616 patterns), and two odd cuts through maximal index35, also found no counterexample. Not a proved identity in all degrees; naive alternating magnitude or last-sign argument fails, so do not invoke without proof.


Sparse hostile family can be classified exactly: odd m>=7, F=X^m+3X^(m−2)−4X^(m−6), over prime ell>5. Binary Hasse condition (orders m−2,m−6 at1, others0) iff A=m(m−1)+6=0, B=(m)_6+90(m−2)_4−2880=0. Mod the polynomial A in m, B has remainder −288(7m+66). ell=7 impossible; otherwise m=−66/7 mod ell, substitute in A gives 5112/49=72*71/49, so ell=71, m≡21 mod71. Thus exact sparse family has one exceptional prime; not enough to rule out arbitrary contracted shape.
