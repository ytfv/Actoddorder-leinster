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
